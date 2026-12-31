#!/usr/bin/env python3
"""EDT sticky 订阅 -> 本机 sing-box socks5 入口（供 WorkBuddy 代理池导入）。

拉取 EDT 订阅的 sing-box 格式（UA: sing-box），按地区分组（每地区 -1/-2
两个出口），生成 sing-box 配置：每地区一个 127.0.0.1 socks 入口，路由到
该地区的 urltest 组。WorkBuddy 代理池逐行添加 socks5h://127.0.0.1:<端口>。

环境变量：
  EDT_SUB_URL   订阅链接（必填，含 token，只放 env 文件，不要写进仓库/日志）
  EDT_BASE_PORT 起始端口（默认 18200，地区按订阅顺序依次 +1）
  EDT_OUT       sing-box 配置输出路径（默认 /opt/edt-workbuddy/sing-box.json）

用法：
  edt-workbuddy-proxy.py [--restart-service NAME] [--print-pool]
配置有变化时原子替换；--restart-service 在变化后重启指定 systemd 服务。
"""
import argparse
import hashlib
import json
import os
import re
import subprocess
import time
import sys
import tempfile
import urllib.error
import urllib.request

MAX_BODY = 5 * 1024 * 1024
TAG_RE = re.compile(r"^(.+)-(\d+)$")
SERVICE_RE = re.compile(r"^[A-Za-z0-9_.@-]+\.service$")


class _NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args, **kwargs):
        return None


def fetch(url):
    if not url.startswith("https://"):
        raise SystemExit("EDT_SUB_URL 必须是 https:// 链接")
    # 订阅转换后端偶发 Bad Gateway / 非 JSON，重试几次再放弃；
    # 失败时保留旧配置不动（调用方不会写文件）。
    last_err = None
    for attempt in range(4):
        if attempt:
            time.sleep(5 * attempt)
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "sing-box"})
            # 不跟随重定向：订阅 URL 含 token，30x 到 http 会明文泄露
            opener = urllib.request.build_opener(_NoRedirect())
            with opener.open(req, timeout=30) as resp:
                body = resp.read(MAX_BODY + 1)
            if len(body) > MAX_BODY:
                raise SystemExit("订阅响应过大，拒绝处理")
            return json.loads(body.decode("utf-8"))
        except SystemExit:
            raise
        except urllib.error.HTTPError as err:
            if 400 <= err.code < 500 and err.code != 429:
                raise SystemExit(f"订阅拉取失败: HTTP {err.code}（token/订阅问题，不重试）")
            last_err = err
        except Exception as err:  # 网络错误 / 非 JSON 响应
            last_err = err
    detail = type(last_err).__name__
    if isinstance(last_err, urllib.error.HTTPError):
        detail += f" HTTP {last_err.code}"
    raise SystemExit(f"订阅拉取失败（重试 4 次）: {detail}")


def clean_outbound(raw):
    """只保留白名单字段，防止订阅注入 detour 等意外配置。"""
    if not isinstance(raw, dict):
        raise SystemExit("outbound 元素不是对象")
    if raw.get("type") != "vless":
        raise SystemExit(f"不支持的 outbound 类型: {raw.get('type')!r}")
    tag = raw.get("tag")
    server = raw.get("server")
    port = raw.get("server_port")
    uuid = raw.get("uuid")
    if not (isinstance(tag, str) and tag):
        raise SystemExit("outbound 缺 tag")
    if not (isinstance(server, str) and server):
        raise SystemExit(f"{tag}: 缺 server")
    if not (isinstance(port, int) and 1 <= port <= 65535):
        raise SystemExit(f"{tag}: server_port 不合法")
    if not (isinstance(uuid, str) and uuid):
        raise SystemExit(f"{tag}: 缺 uuid")
    if raw.get("flow"):
        raise SystemExit(f"{tag}: 含 flow（vision），本脚本不支持，拒绝静默丢弃")
    if (raw.get("tls") or {}).get("reality", {}).get("enabled"):
        raise SystemExit(f"{tag}: 含 reality，本脚本不支持，拒绝静默丢弃")
    out = {
        "type": "vless",
        "tag": tag,
        "server": server,
        "server_port": port,
        "uuid": uuid,
        "network": "tcp",
    }
    if raw.get("network") not in (None, "tcp"):
        raise SystemExit(f"{tag}: network={raw.get('network')!r} 不支持")
    transport = raw.get("transport") or {}
    if transport.get("type") not in (None, "ws"):
        raise SystemExit(f"{tag}: transport={transport.get('type')!r} 不支持，拒绝静默丢弃")
    if transport.get("type") == "ws":
        ws = {"type": "ws"}
        if isinstance(transport.get("path"), str):
            ws["path"] = transport["path"]
        headers = transport.get("headers") or {}
        host = headers.get("Host") or headers.get("host")
        if isinstance(host, str) and host:
            ws["headers"] = {"Host": host}
        out["transport"] = ws
    tls = raw.get("tls") or {}
    if tls.get("enabled"):
        cleaned_tls = {"enabled": True, "insecure": bool(tls.get("insecure"))}
        server_name = tls.get("server_name")
        if not (isinstance(server_name, str) and server_name):
            # sing-box 要求 tls.server_name 必填：回退 WS Host，再回退 server
            headers = (raw.get("transport") or {}).get("headers") or {}
            server_name = headers.get("Host") or headers.get("host") or server
        cleaned_tls["server_name"] = server_name
        utls = tls.get("utls") or {}
        if utls.get("enabled"):
            fingerprint = utls.get("fingerprint")
            if isinstance(fingerprint, str) and fingerprint:
                cleaned_tls["utls"] = {"enabled": True, "fingerprint": fingerprint}
        out["tls"] = cleaned_tls
    return out


def build_config(sub, base_port):
    if not isinstance(sub, dict):
        raise SystemExit("订阅顶层不是 JSON 对象")
    raw_outbounds = sub.get("outbounds")
    if not isinstance(raw_outbounds, list) or not raw_outbounds:
        raise SystemExit("订阅里没有 outbounds")
    nodes = [clean_outbound(o) for o in raw_outbounds]
    tags = [n["tag"] for n in nodes]
    if len(set(tags)) != len(tags):
        raise SystemExit("订阅节点 tag 有重复")
    for tag in tags:
        if tag == "direct" or re.match(r"^edt-(in|region)-\d+$", tag):
            raise SystemExit(f"节点 tag 与保留名冲突: {tag}")

    regions = []  # [(region_name, [tags...]), ...] 按订阅出现顺序
    by_region = {}
    for node in nodes:
        match = TAG_RE.match(node["tag"])
        region = match.group(1) if match else node["tag"]
        if region not in by_region:
            by_region[region] = []
            regions.append(region)
        by_region[region].append(node["tag"])

    if base_port + len(regions) - 1 > 65535:
        raise SystemExit("端口范围超出 65535")

    inbounds = []
    groups = []
    rules = []
    pool_lines = []
    for idx, region in enumerate(regions):
        port = base_port + idx
        in_tag = f"edt-in-{idx}"
        group_tag = f"edt-region-{idx}"
        inbounds.append({
            "type": "socks",
            "tag": in_tag,
            "listen": "127.0.0.1",
            "listen_port": port,
        })
        groups.append({
            "type": "urltest",
            "tag": group_tag,
            "outbounds": by_region[region],
            "url": "https://www.gstatic.com/generate_204",
            "interval": "3m",
            "tolerance": 50,
        })
        rules.append({"inbound": [in_tag], "outbound": group_tag})
        pool_lines.append((region, f"socks5h://127.0.0.1:{port}"))

    config = {
        "log": {"level": "warn", "timestamp": True},
        "inbounds": inbounds,
        "outbounds": groups + nodes + [{"type": "direct", "tag": "direct"}],
        "route": {"rules": rules, "final": "direct"},
    }
    return config, pool_lines


def write_if_changed(path, config):
    data = (json.dumps(config, ensure_ascii=False, indent=2) + "\n").encode("utf-8")
    digest = hashlib.sha256(data).hexdigest()
    try:
        with open(path, "rb") as fh:
            if hashlib.sha256(fh.read()).hexdigest() == digest:
                return False
    except FileNotFoundError:
        pass
    directory = os.path.dirname(path) or "."
    os.makedirs(directory, mode=0o700, exist_ok=True)
    fd, tmp = tempfile.mkstemp(dir=directory, prefix=".sing-box-", suffix=".tmp")
    try:
        with os.fdopen(fd, "wb") as fh:
            fh.write(data)
            fh.flush()
            os.fsync(fh.fileno())
        os.chmod(tmp, 0o600)
        singbox = os.environ.get("EDT_SINGBOX_BIN", "/usr/local/bin/sing-box")
        if os.path.exists(singbox):
            check = subprocess.run([singbox, "check", "-c", tmp],
                                   capture_output=True, text=True, timeout=60)
            if check.returncode != 0:
                raise SystemExit(f"sing-box check 不通过，保留旧配置: {check.stderr.strip()[:300]}")
        os.replace(tmp, path)
        dir_fd = os.open(directory, os.O_DIRECTORY)
        try:
            os.fsync(dir_fd)
        finally:
            os.close(dir_fd)
    except BaseException:
        try:
            os.unlink(tmp)
        except OSError:
            pass
        raise
    return True


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--restart-service", metavar="NAME",
                        help="配置变化后重启的 systemd 服务名")
    parser.add_argument("--print-pool", action="store_true",
                        help="打印 WorkBuddy 代理池导入行（地区 + socks5h 地址）")
    parser.add_argument("--from-config", action="store_true",
                        help="配合 --print-pool：从现有配置文件读，不拉订阅")
    args = parser.parse_args()

    if args.restart_service and not SERVICE_RE.match(args.restart_service):
        raise SystemExit("服务名不合法")

    if args.from_config:
        out_path = os.environ.get("EDT_OUT", "/opt/edt-workbuddy/sing-box.json")
        with open(out_path, encoding="utf-8") as fh:
            existing = json.load(fh)
        groups = {o["tag"]: o.get("outbounds", [])
                  for o in existing.get("outbounds", []) if o.get("type") == "urltest"}
        route = {r["inbound"][0]: r["outbound"]
                 for r in existing.get("route", {}).get("rules", []) if r.get("inbound")}
        for inbound in existing.get("inbounds", []):
            members = groups.get(route.get(inbound["tag"], ""), [])
            region = TAG_RE.match(members[0]).group(1) if members and TAG_RE.match(members[0]) else inbound["tag"]
            print(f"# {region}\nsocks5h://127.0.0.1:{inbound['listen_port']}")
        return 0

    url = os.environ.get("EDT_SUB_URL", "").strip()
    if not url:
        raise SystemExit("未设置 EDT_SUB_URL")
    try:
        base_port = int(os.environ.get("EDT_BASE_PORT", "18200"))
    except ValueError:
        raise SystemExit("EDT_BASE_PORT 不是数字")
    if not 1024 <= base_port <= 65535:
        raise SystemExit("EDT_BASE_PORT 必须在 1024-65535")
    out_path = os.environ.get("EDT_OUT", "/opt/edt-workbuddy/sing-box.json")

    config, pool_lines = build_config(fetch(url), base_port)
    if args.print_pool:
        # 只打印不写文件：避免磁盘配置已更新但服务未重启、后续刷新误判无变化
        for region, line in pool_lines:
            print(f"# {region}\n{line}")
        return 0
    changed = write_if_changed(out_path, config)
    print(f"regions={len(pool_lines)} changed={str(changed).lower()} out={out_path}")

    if changed and args.restart_service:
        subprocess.run(["systemctl", "restart", args.restart_service], check=True)
        time.sleep(3)  # Type=simple restart 只代表已 fork，等进程稳定再判
        state = subprocess.run(
            ["systemctl", "is-active", args.restart_service],
            capture_output=True, text=True, check=False,
        ).stdout.strip()
        print(f"restarted {args.restart_service}: {state}")
        if state != "active":
            return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
