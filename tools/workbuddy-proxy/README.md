# EDT 节点导入 WorkBuddy 代理池

WorkBuddy 网关的代理池只支持 `http/https/socks5/socks5h`，EDT 订阅是
VLESS+WS 节点，不能直接粘贴导入。本目录的脚本在 WorkBuddy 所在 VPS 上
用 sing-box 做转换层：

```
EDT sticky 订阅（每地区 -1/-2 两个出口）
        ↓  edt-workbuddy-proxy.py 拉取并生成配置
sing-box：每地区一个 127.0.0.1 socks 入口，路由到该地区 urltest 组
        ↓  socks5h://127.0.0.1:<端口>
WorkBuddy 面板「代理池」逐行添加
```

一个地区端口背后是该地区两个出口自动测速选优；WorkBuddy 里每个端口算
一个代理节点，可按账号固定绑定或走默认随机。入口只监听 127.0.0.1，
不要改成公网监听（无认证 socks 暴露公网会被滥用）。

## 部署

前置：VPS 已装 sing-box（`/usr/local/bin/sing-box`）、Python 3（标准库即可）。

```bash
install -d -m 700 /opt/edt-workbuddy /etc/edt-workbuddy
install -m 700 edt-workbuddy-proxy.py /opt/edt-workbuddy/
install -m 644 edt-workbuddy-singbox.service edt-workbuddy-refresh.service \
  edt-workbuddy-refresh.timer /etc/systemd/system/

# 订阅链接只放 env 文件（600），不要写进仓库或日志。
# 用自用 sticky 订阅原样链接（per_exit/sticky/count 参数都保留，
# 去掉 per_exit 会变成全量节点）；脚本以 UA sing-box 拉取 JSON 格式。
cat > /etc/edt-workbuddy/env <<'ENV'
EDT_SUB_URL=https://<你的EDT域名>/sub?token=<token>&per_exit=1&sticky=1&count=2
EDT_BASE_PORT=18200
ENV
chmod 600 /etc/edt-workbuddy/env

systemctl daemon-reload
systemctl start edt-workbuddy-refresh.service   # 生成配置并拉起 sing-box
systemctl enable --now edt-workbuddy-singbox.service edt-workbuddy-refresh.timer
```

验证某个地区出口（端口 = 起始端口 + 地区序号，顺序同订阅）：

```bash
curl -s --socks5-hostname 127.0.0.1:18200 https://www.cloudflare.com/cdn-cgi/trace | grep -E '^(ip|loc)='
```

打印 WorkBuddy 导入行（面板「代理池 → 添加代理」粘贴 socks5h 行，
`#` 注释行可一并粘贴）：

```bash
set -a; . /etc/edt-workbuddy/env; set +a
python3 /opt/edt-workbuddy/edt-workbuddy-proxy.py --print-pool --from-config
```

## 说明

- `EDT_OUT` 如改路径，须同步改 refresh.service 的 `ReadWritePaths`。
- 刷新定时器每 6 小时拉一次订阅；配置变化才重启 sing-box。sticky 出口
  随 ProxyIP 池变化重新钉选，靠刷新跟上。
- 地区数量变化时端口映射会平移，WorkBuddy 池里已导入的端口含义随之
  变化；地区增减后重新打印导入行核对。
- sing-box 以 root 运行：配置含订阅 uuid/ws path、权限 600，非 root 读不了；
  已用 NoNewPrivileges/ProtectSystem 等收紧。
- 脚本只保留订阅 outbound 的白名单字段（vless/ws/tls），订阅被污染
  也注入不了 detour 等额外配置；生成的 sing-box.json 权限 600。
- 池里有节点但全部测活失败时 WorkBuddy 不回落直连、请求会报错；
  导入前先逐个端口 curl 验证出口可用。
