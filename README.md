# 🚀 edgetunnel 2.1
![后台页面](./img.png)

[![Stars](https://img.shields.io/github/stars/cmliu/edgetunnel?style=flat-square&logo=github)](https://github.com/cmliu/edgetunnel/stargazers)
[![Forks](https://img.shields.io/github/forks/cmliu/edgetunnel?style=flat-square&logo=github)](https://github.com/cmliu/edgetunnel/network/members)
[![License](https://img.shields.io/github/license/cmliu/edgetunnel?style=flat-square)](https://github.com/cmliu/edgetunnel/blob/main/LICENSE)
[![Telegram](https://img.shields.io/badge/Telegram-Group-blue?style=flat-square&logo=telegram)](https://t.me/CMLiussss)
[![YouTube](https://img.shields.io/badge/YouTube-Channel-red?style=flat-square&logo=youtube)](https://www.youtube.com/watch?v=LeT4jQUh8ok)
[![zread](https://img.shields.io/badge/Ask_Zread-_.svg?style=flat-square&color=00b0aa&labelColor=000000&logo=data%3Aimage%2Fsvg%2Bxml%3Bbase64%2CPHN2ZyB3aWR0aD0iMTYiIGhlaWdodD0iMTYiIHZpZXdCb3g9IjAgMCAxNiAxNiIgZmlsbD0ibm9uZSIgeG1sbnM9Imh0dHA6Ly93d3cudzMub3JnLzIwMDAvc3ZnIj4KPHBhdGggZD0iTTQuOTYxNTYgMS42MDAxSDIuMjQxNTZDMS44ODgxIDEuNjAwMSAxLjYwMTU2IDEuODg2NjQgMS42MDE1NiAyLjI0MDFWNC45NjAxQzEuNjAxNTYgNS4zMTM1NiAxLjg4ODEgNS42MDAxIDIuMjQxNTYgNS42MDAxSDQuOTYxNTZDNS4zMTUwMiA1LjYwMDEgNS42MDE1NiA1LjMxMzU2IDUuNjAxNTYgNC45NjAxVjIuMjQwMUM1LjYwMTU2IDEuODg2NjQgNS4zMTUwMiAxLjYwMDEgNC45NjE1NiAxLjYwMDFaIiBmaWxsPSIjZmZmIi8%2BCjxwYXRoIGQ9Ik00Ljk2MTU2IDEwLjM5OTlIMi4yNDE1NkMxLjg4ODEgMTAuMzk5OSAxLjYwMTU2IDEwLjY4NjQgMS42MDE1NiAxMS4wMzk5VjEzLjc1OTlDMS42MDE1NiAxNC4xMTM0IDEuODg4MSAxNC4zOTk5IDIuMjQxNTYgMTQuMzk5OUg0Ljk2MTU2QzUuMzE1MDIgMTQuMzk5OSA1LjYwMTU2IDE0LjExMzQgNS42MDE1NiAxMy43NTk5VjExLjAzOTlDNS42MDE1NiAxMC42ODY0IDUuMzE1MDIgMTAuMzk5OSA0Ljk2MTU2IDEwLjM5OTlaIiBmaWxsPSIjZmZmIi8%2BCjxwYXRoIGQ9Ik0xMy43NTg0IDEuNjAwMUgxMS4wMzg0QzEwLjY4NSAxLjYwMDEgMTAuMzk4NCAxLjg4NjY0IDEwLjM5ODQgMi4yNDAxVjQuOTYwMUMxMC4zOTg0IDUuMzEzNTYgMTAuNjg1IDUuNjAwMSAxMS4wMzg0IDUuNjAwMUgxMy43NTg0QzE0LjExMTkgNS42MDAxIDE0LjM5ODQgNS4zMTM1NiAxNC4zOTg0IDQuOTYwMVYyLjI0MDFDMTQuMzk4NCAxLjg4NjY0IDE0LjExMTkgMS42MDAxIDEzLjc1ODQgMS42MDAxWiIgZmlsbD0iI2ZmZiIvPgo8cGF0aCBkPSJNNCAxMkwxMiA0TDQgMTJaIiBmaWxsPSIjZmZmIi8%2BCjxwYXRoIGQ9Ik00IDEyTDEyIDQiIHN0cm9rZT0iI2ZmZiIgc3Ryb2tlLXdpZHRoPSIxLjUiIHN0cm9rZS1saW5lY2FwPSJyb3VuZCIvPgo8L3N2Zz4K&logoColor=ffffff)](https://zread.ai/cmliu/edgetunnel)
[![Ask DeepWiki](https://deepwiki.com/badge.svg)](https://deepwiki.com/cmliu/edgetunnel)

---

## 🔀 This fork vs upstream

A fork of [cmliu/edgetunnel](https://github.com/cmliu/edgetunnel) that adds choosing **where traffic exits**, per node. Everything else follows upstream (synced daily).

| | Upstream | This fork |
| :--- | :--- | :--- |
| Exit choice | One global `PROXYIP` / SOCKS5 per path | Named regions via [`REGIONS`](#-exit-regions), selected per node with `/region=jp` |
| Exit pools | Single proxy | Several exits per region, sticky per site (or random per connection with `EXIT_ROTATE=1`), 5 s failover, 60 s cooldown on a failed exit |
| Cloudflare exits by location | ❌ | `do=<hint>` runs the tunnel in a Durable Object placed in that area |
| Cloudflare exits by country | ❌ | `/sub?...&per_exit=1&country=sg` finds and remembers exits in that country, no config needed |
| One IP per node | ❌ | `&unique=1` keeps only exits with distinct IPs, and node names show each exit's IP |
| Stable per-exit nodes | ❌ | `per_exit=1` gives fixed node names (`JP-1`, `SG-2`, ...) that survive refreshes |
| Update check in the admin page | Compares with upstream | Compares with and downloads from this fork |
| Releases | Download the repo zip | [GitHub releases](https://github.com/liveinaus/edgetunnel/releases/latest) with `_worker.js`, a Pages zip and `wrangler.toml` |
| Deploy | Workers / Pages | Wrangler `--no-bundle` for full features (adds the `EXIT` Durable Object); Workers / Pages still work without `do=` and `country=` |

Without `REGIONS` or the new subscription parameters, the worker behaves the same as upstream.

---

本分支在 liveinaus/edgetunnel 基础上加了三件事：

| 改动 | 说明 |
| :--- | :--- |
| ProxyIP 池运行时拉取 | Worker 启动时自动拉取 ProxyIP 出口池注入 `REGIONS` |
| CF 优选IP 运行时拉取 | 自动拉取 CF 优选入口池作为优选IP |
| sticky 固定出口 + 中文名 | `sticky=1&count=2` 每地区生成固定出口节点；节点名为「国旗 + 中文名-序号」，订阅转换后自动补回国旗 |

### 前置条件

- 一个 Cloudflare 账号；要用自定义域名的话，域名需已托管在该账号下（只用 `*.workers.dev` 也能跑，但部分网络/客户端对 workers.dev 域名不友好，建议绑自己的域名）。
- 本机装好 Node.js（用 `npx wrangler` 部署），并已 `npx wrangler login` 登录 Cloudflare。
- 免费档即可：Workers + KV + Durable Objects（SQLite 后端）都在免费额度内，日常自用一般够用；流量大时注意 Workers 每日请求数与 KV 读写额度。

> ⚠️ **先分清分支**：本仓库 `main` 分支与 liveinaus 同步，**没有**双池拉取和 `sticky`；`custom` 分支才有本文这些功能。Fork 后默认停在 `main`，部署前务必切到 `custom`。同理，下文 Deploy 章节里 liveinaus 的 Release 文件（`_worker.js` / Pages zip）也不含 custom 功能，不要拿来部署本分支。

### 部署步骤（custom 分支）

1. Fork 本仓库，在 GitHub 上切换到 `custom` 分支确认文件；或直接下载该分支的 `_worker.js` 与 `wrangler.toml` 到同一目录。
2. Cloudflare 建 Worker：推荐 Wrangler 部署（带 `EXIT` Durable Object，`do=`/`country=` 功能完整）；也可以在 Workers 后台粘贴 `_worker.js` 部署（无 DO 时地区池/sticky 照常可用，但 `do=`/`country=` 不可用）。Pages 同理：需把 custom 分支的 `_worker.js` 自行打包上传，liveinaus 的 Pages zip 没有 custom 功能。
   ```sh
   git clone -b custom https://github.com/<你的账号>/edgetunnel.git
   cd edgetunnel
   npx wrangler login              # 首次部署先登录
   # 编辑 wrangler.toml：name 改成你的 Worker 名（不要用默认名，也避免 edt/proxy 字样）
   npx wrangler kv namespace create KV
   # 把输出的 id 填回 wrangler.toml，并取消注释 [[kv_namespaces]] 三行（binding 必须是 KV）
   npx wrangler secret put ADMIN   # 面板登录密码，必填；用 secret 不要写进 wrangler.toml
   npx wrangler deploy --no-bundle # 必须 --no-bundle，否则 1101
   ```
3. 绑定（缺了会少功能，见下表）：KV 绑定名必须是 `KV`；`EXIT` Durable Object 绑定与 migration 已在 `wrangler.toml` 写好，不要删、不要改 class 名。
4. 变量（Settings → Variables，或 `wrangler secret put`；`wrangler.toml` 里 `keep_vars = true`，重新部署不会清掉后台设的变量）：
   - `ADMIN` 必填，面板登录密码。**这是唯一必填变量**，其余都有默认值。
   - `UUID` 可选，固定节点 UUID（必须 UUIDv4 格式）；不设则由 `ADMIN`+`KEY` 派生，改 `ADMIN` 或 `KEY` 会连带改 UUID 和订阅 token，旧订阅链接随之失效，需重新复制。
   - `HOST` 可选，节点里写的主机名（多个用逗号/换行分隔，第一个为主）；不设用访问域名。多域名指向同一 Worker、或想让订阅里的域名与面板域名不同时用。
   - `PATH` 可选，节点路径前缀（不带斜杠也行）；不设为 `/`。改了之后旧节点路径失效，需刷新订阅。
   - `EXIT_ROTATE=1` 可选，出口每连接随机轮换（默认关，同一站点固定出口；`sticky` 固定出口节点与 `country=` 节点不受影响）。
   - `PROXYIP_URL` / `BESTIP_URL` 可选，见下文池子来源。
   - 其余上游变量（`KEY`、`PROXYIP`、`REGIONS`、`GO2SOCKS5` 等）见下文「环境变量说明」全表。
5. 绑自定义域名（Settings → Domains & Routes → Add → Custom domain），打开 `https://你的域名/admin` 用 `ADMIN` 登录面板，在订阅页复制订阅链接，再按「订阅参数」一节追加参数导入客户端。
6. 验证：面板能登录、订阅链接能拉到节点、客户端导入后节点能连通且出口地区符合预期，三步都过才算部署完成。

| 绑定 | 绑定名 | 缺失时的影响 |
| :--- | :--- | :--- |
| KV namespace | `KV`（名字写错等于没绑） | 面板配置/日志/手动优选（ADD.txt）无法持久化，`country=` 找到的出口无法缓存；代理与默认双池仍可运行 |
| Durable Object | `EXIT`（class 同名，含 migration） | `do=` 地区与 `country=` 国家出口不可用；ProxyIP 地区池、`sticky`、普通节点不受影响 |

> ⚠️ 部署报 Error 1101 时：确认用了 `--no-bundle`，并换一个 Worker 名重新部署（同名重部署可能仍报 1101）；域名里避免 edt/proxy 字样。更多问题见文末 custom 故障排查。

### 更新 custom 分支

拉取 `custom` 分支最新代码后重新 `npx wrangler deploy --no-bundle` 即可，变量与 KV 数据保留。**不要用面板里的「检查更新/一键更新」**：面板更新源是 liveinaus 上游，更新后双池拉取与 `sticky` 会被覆盖掉；已经误更新的，重新按上面步骤部署 custom 分支即可恢复（配置在 KV 里，不会丢）。

### 池子来源与自定义

> ⚠️ **信任提示**：默认池子是第三方公开仓库（EDT-ONE）的内容，Worker 会定期拉取并用它决定出口（ProxyIP 池）和入口（优选IP 池）。部署即信任该仓库维护者及其账号安全；池内容被更改会直接影响你的节点。出口运营者能看到你连接的目标站与未加密内容（TLS 加密内容本身看不到，但目标域名/IP 可见），所以默认池只适合一般用途；介意的话把 `PROXYIP_URL` / `BESTIP_URL` 设为 `off`，或换成你自己维护的池子地址。订阅链接里的 token 等同于节点凭据，不要公开分享。

默认池子来自 EDT-ONE 公开仓库，fork 部署后开箱即用，无需任何配置：

- ProxyIP 出口池：`https://raw.githubusercontent.com/grass3389/EDT-ONE/main/proxyip/proxyip.txt`（格式每行 `地区代码|IP:端口`）
- CF 优选入口池：`https://raw.githubusercontent.com/grass3389/EDT-ONE/main/Cloudflare/bestip.txt`（格式每行 `IP:端口#备注`）

池文件格式（每行一条，空行和不合规行会被自动丢弃；**有效行至少 50 行**整池才生效，不足或拉取失败时回退到 env `REGIONS`/面板优选，有旧池时先用旧池）：

```text
# ProxyIP 出口池：地区代码|IP:端口，IPv6 需方括号；也可写代理出口
jp|203.0.113.10:443
sg|[2001:db8::1]:443
# CF 优选入口池：IP:端口#备注（备注可带空格）
203.0.113.30:443#备注示例
```

> ⚠️ **优先级**：ProxyIP 池拉取成功时会**整体覆盖** env `REGIONS`（只在生成订阅和解析 `/region=` 路径时注入，普通代理流量不拉池）。想完全用自己写的 `REGIONS`，必须同时把 `PROXYIP_URL` 设为 `off`，否则会发现改了 `REGIONS` 不生效。优选池则相反：面板手动保存的优选（ADD.txt）优先于 `BESTIP_URL` 池。

想用自己的池子，设置环境变量覆盖（格式同上）：

| 变量 | 说明 |
| :--- | :--- |
| `PROXYIP_URL` | 自定义 ProxyIP 池地址；设为 `off` 关闭自动拉取，改用 env `REGIONS` |
| `BESTIP_URL` | 自定义 CF 优选IP 池地址，默认接入 EDT-ONE 公开池；设为 `off` 关闭自动拉取。不想用默认优选时，可自行在面板手动替换优选（ADD.txt），手动保存的优选优先于此池 |

池子在内存缓存 1 小时、边缘缓存 30 分钟，池子仓库更新后最多 1 小时自动生效。拉取失败退避 2 分钟再试，期间有旧池用旧池、无旧池回退 env 配置兜底，不影响代理流量。面板里看到的优选（ADD.txt）永远是你手动保存的值；没手动保存时订阅自动用默认优选池，在面板点保存不会把默认池冻结成手动值；手动优选存空即恢复使用默认池。面板保存后其他节点最多 10 秒内同步生效。

### 订阅参数（custom 新增/常用）

在面板复制的订阅链接后追加参数（`token` 由访问域名 + UUID 自动派生，不要手改，更换域名或 UUID 后需重新复制订阅；参数值 `1` 也可写 `true`）：

| 参数 | 说明 |
| :--- | :--- |
| （无） | 普通订阅：优选入口节点 + 每地区一份带地区路径的节点 |
| `region=jp,sg` | 只输出指定地区（逗号分隔、大小写不敏感），普通节点不再输出。地区排序固定为香港、新加坡、日本、韩国、台湾、美国优先，其余按地区代码字母序。写了不存在的地区代码会被忽略；全部写错时等同没写，返回普通订阅 |
| `per_exit=1` | 固定节点名版：ProxyIP 池地区每地区 1 个节点（路径 `/region=xx`，出口在池内按站点固定、或开 `EXIT_ROTATE` 时每连接轮换）；`REGIONS` 里配了多个代理出口的地区则每出口 1 个节点（`/region=xx.N`）。节点名固定，刷新不变，适合按名固定节点的客户端；此模式不带优选入口节点，入口用 Worker 域名 |
| `per_exit=1&sticky=1&count=2` | 每地区 `count` 个固定出口节点（count 1-5，默认 2，超出自动截断到 5，地区出口不足时按实际出口数出节点），出口写死在节点路径里。`sticky` 必须和 `per_exit=1` 一起用，单独用无效；只对 ProxyIP 出口有效，纯代理/`do=` 地区回退为每地区 1 个节点。出口按哈希固定：池子增删 IP 时绝大多数节点出口不变，被删的出口必然换新，少数节点可能连带调整 |
| `per_exit=1&country=sg` | CF 国家出口（上游功能，需同时 `per_exit=1` 与 `EXIT` 绑定；无可用出口时返回 503）。可多国 `country=sg,jp`，`count` 为每国节点数（1-10，默认 3），`ips=2` 为每节点背后的出口数（1-5，故障自动切换），`unique=1` 只保留不同 IP 的出口。此模式优先于 `sticky`/`region`，两者同写时以 `country` 为准 |

示例：`https://你的域名/sub?token=<token>&per_exit=1&sticky=1&count=2`
只想要日新两地固定出口：`https://你的域名/sub?token=<token>&region=jp,sg&per_exit=1&sticky=1&count=2`

注意 `count` 在两种模式下含义不同：`sticky` 时是每地区固定出口数（默认 2、上限 5），`country` 时是每国节点数（默认 3、上限 10）。订阅转换（Clash/sing-box 等）会透传 `region`/`per_exit`/`sticky`/`count`/`country`/`ips`/`unique` 参数，转换后节点名自动补回国旗。

### 故障排查（custom）

| 现象 | 先查什么 |
| :--- | :--- |
| Error 1101 | 是否用了 `wrangler deploy --no-bundle`；是的话换一个 Worker 名重新部署（同名可能仍 1101）。后台粘贴部署时确认 `_worker.js` 完整复制、没被编辑器截断 |
| 面板打不开 / 登录密码不对 | `ADMIN`（或别名 `admin`/`PASSWORD`/`password`/`pswd`/`TOKEN`）是否已设置（都没有时密码会回退到 `KEY`/`UUID` 等变量的值，容易对不上）；未设固定 `UUID` 时改过 `ADMIN`/`KEY` 后旧密码与旧订阅 token 同时失效，用新密码登录并重新复制订阅 |
| 订阅里没有地区节点 | 池是否拉到：池文件有效行不足 50 行、格式不对、或 `PROXYIP_URL=off` 且没配 `REGIONS` 时就没有地区；`region=` 代码是否写对（写错会被忽略）；刚部署/刚改池时等缓存过期（内存缓存约 1 小时、边缘缓存约 30 分钟；拉取失败后约 2 分钟退避重试）再刷新 |
| 改了 `REGIONS` 不生效 | 默认 ProxyIP 池拉取成功会整体覆盖 `REGIONS`；要用自己的 `REGIONS` 先把 `PROXYIP_URL` 设为 `off` |
| 改了优选池不生效 | 面板手动保存过优选（ADD.txt）时手动值优先；在面板把优选存空即恢复用池。池更新后按缓存过期生效（内存约 1 小时、边缘约 30 分钟） |
| `sticky` 节点出口还会变 | 是否漏了 `per_exit=1`（单独 `sticky` 无效）；该出口是否已被池子删除（被删必然换新）；客户端是否按名固定了节点。池子正常增删时绝大多数节点不变，少数连带调整属预期 |
| `country=` 返回 503 | 确认部署方式带 DO（Wrangler 部署；后台粘贴/Pages 无 DO）、或该国没有可用 CF 出口；冷门国家首次搜索较慢，重复请求订阅会继续找 |
| 面板配置保存后重启就没了 | KV 没绑或绑定名不是 `KV`；Wrangler 部署时确认 `wrangler.toml` 里 KV 三行已取消注释且 id 填对 |
| custom 功能突然没了（双池/sticky 失效） | 是否用了面板一键更新、或部署了 liveinaus 的 Release 文件/`main` 分支；重新部署 `custom` 分支即可，KV 配置不丢 |
| 出口地区对不上（查 IP 不是节点地区） | ProxyIP 只改变访问 Cloudflare 托管站点时的出口，非 CF 站点仍从 CF 本身出口；用 CF 托管的 IP 查询站验证，或改用代理出口/`country=` 模式 |
| 节点能连但很慢 | 换 `sticky` 的其他序号节点、或关 `EXIT_ROTATE` 让同站点固定出口；优选入口不佳时在面板手动换优选，或把 `BESTIP_URL` 换成自己的池 |

### 与上游的差异

- 上游 [cmliu/edgetunnel](https://github.com/cmliu/edgetunnel)：原版，无地区出口池。
- [liveinaus/edgetunnel](https://github.com/liveinaus/edgetunnel)：加了 `REGIONS` 地区出口、`do=`/`country=` CF 出口、`per_exit` 固定节点名、`EXIT_ROTATE` 轮换。本分支的 main 与之同步。
- 本分支 `custom`：在 liveinaus 基础上加 ProxyIP/CF优选IP 双池运行时拉取（默认 EDT-ONE 公开池，env 可换）、`sticky` 固定出口、节点中文名+国旗、订阅转换参数透传与补旗。面板代码未改动。

---

## 📖 项目简介

**edgetunnel** 是一个基于 CF Workers/Pages 平台的边缘计算隧道解密方案。它能够高效地处理网络流量，并提供强大的管理面板和灵活的节点配置能力。

- 🖥️ **Demo 演示站点**：[https://EDT-Pages.github.io/admin](https://EDT-Pages.github.io/admin)

### ✨ 核心特性

- 🛡️ **协议支持**：支持 VLESS、Trojan、Shadowsocks 等主流协议，深度集成加密传输。
- 📊 **管理面板**：内置可视化后台，支持实时配置修改、日志查看及流量统计。
- 🛠️ **部署灵活**：完整适配 CF Workers 及 CF Pages (GitHub / 上传)。
- 🔄 **订阅系统**：内置自动订阅生成及混淆转换，适配主流客户端（Clash, Sing-box, Surge 等）。
- ⚡ **性能加速**：支持自定义 ProxyIP、SOCKS5/HTTP 链式代理及优选 API，优化网络延迟。
- 🌐 **多台适配**：完美适配 Windows, Android, iOS, MacOS 及各种软路由固件。

---

## 💡 Deploy

Every push to `main` that changes the worker publishes a [release](https://github.com/liveinaus/edgetunnel/releases/latest) with three files:

| File | Use |
| :--- | :--- |
| [`_worker.js`](https://github.com/liveinaus/edgetunnel/releases/latest/download/_worker.js) | Workers dashboard paste, or wrangler |
| [`edgetunnel-pages.zip`](https://github.com/liveinaus/edgetunnel/releases/latest/download/edgetunnel-pages.zip) | Pages direct upload |
| [`wrangler.toml`](https://github.com/liveinaus/edgetunnel/releases/latest/download/wrangler.toml) | wrangler config with the `EXIT` Durable Object |

Pick a method by the features you need:

| Method | Proxy `REGIONS` | `do=` regions / `country=` exits |
| :--- | :---: | :---: |
| Wrangler (recommended) | ✅ | ✅ |
| Workers dashboard | ✅ | ❌ |
| Pages upload | ✅ | ❌ |

>[!WARNING]
> ⚠️ **custom 分支用户注意**：本节的 Release 文件与 Pages zip 来自 liveinaus，不含双池拉取与 `sticky`。部署 custom 请用 `custom` 分支的 `_worker.js` + `wrangler.toml`，步骤见上文「部署步骤（custom 分支）」；面板一键更新同样会覆盖掉 custom 功能。

>[!WARNING]
> ⚠️ **Error 1101**: always deploy with `wrangler deploy --no-bundle`. Bundling strips the trailing comment block in `_worker.js`, and a worker uploaded without it answers every request with 1101 (it stayed broken after a later `--no-bundle` deploy under the same name, so use a new name if this happens).

### ⚙️ Wrangler (full features)

<details>
<summary><code><strong>「 Wrangler deploy 」</strong></code></summary>

1. Get the files, either `git clone https://github.com/liveinaus/edgetunnel.git` or download `_worker.js` and `wrangler.toml` from the latest release into one folder.

2. Edit `wrangler.toml`:
   - Set `name` to your worker's name.
   - Create a KV namespace and uncomment the KV block with its id:
     ```sh
     npx wrangler kv namespace create KV
     ```
     ```toml
     [[kv_namespaces]]
     binding = "KV"
     id = "<id from the command above>"
     ```
   - Leave the `EXIT` Durable Object binding and migration as they are.

3. Set the admin password and deploy:
   ```sh
   npx wrangler secret put ADMIN
   npx wrangler deploy --no-bundle
   ```
   Other variables (`REGIONS`, `PROXYIP`, ...) can be added in the dashboard under `Settings` > `Variables`; `keep_vars = true` keeps them across deploys.

4. Bind a custom domain: in the dashboard, `Settings` > `Domains & Routes` > `Add` > `Custom domain`, for example `vless.example.com`.

5. Open `https://vless.example.com/admin` and log in with the admin password.

To update, download the new release files (or `git pull`) and run `npx wrangler deploy --no-bundle` again.

**Updating a worker without its wrangler.toml** (for example one of several accounts): `scripts/deploy.mjs` builds the config for you, reads the KV namespaces the live worker has bound and keeps them, then deploys with `--no-bundle`. Secrets and variables are kept.
```sh
npx wrangler login                      # or set CLOUDFLARE_API_TOKEN
node scripts/deploy.mjs --name edt      # --account <id> if the login sees several, --kv <id> to bind one, --dry-run to check
```
For several accounts, give each its own login with `XDG_CONFIG_HOME=<dir>` on both commands.

</details>

### ⚙️ Workers dashboard

<details>
<summary><code><strong>「 Workers dashboard deploy 」</strong></code></summary>

1. Create a Worker, open `Edit code`, replace the contents with the release [`_worker.js`](https://github.com/liveinaus/edgetunnel/releases/latest/download/_worker.js) and click `Deploy`.
2. `Settings` > `Variables`: add **ADMIN** with your admin password.
3. `Bindings` > `Add binding` > `KV namespace`: variable name **KV**, pick or create a namespace.
4. `Settings` > `Domains & Routes`: add a custom domain, then open `https://<domain>/admin`.

The editor has no Durable Object migration, so `do=` regions and `country=` exits are unavailable here. Proxy `REGIONS` work.

</details>

### 🛠 Pages upload

<details>
<summary><code><strong>「 Pages upload deploy 」</strong></code></summary>

1. Download [`edgetunnel-pages.zip`](https://github.com/liveinaus/edgetunnel/releases/latest/download/edgetunnel-pages.zip).
2. In Pages, choose `Upload assets`, name the project, `Create project`, upload the zip and `Deploy site`.
3. `Settings` > `Environment variables` > Production: add **ADMIN** with your admin password.
4. `Settings` > `Bindings` > `Add` > `KV namespace`: variable name **KV**.
5. `Deployments` > `Create new deployment`: upload the zip again so the variables and binding take effect.
6. `Custom domains` > `Set up a custom domain`: use a subdomain (for example `lizi.example.com`) and add the CNAME to `<project>.pages.dev` it asks for. Then open `https://lizi.example.com/admin`.

Pages cannot define Durable Objects, so `do=` regions and `country=` exits are unavailable here. Proxy `REGIONS` work.

</details>

---

## 🔑 环境变量说明

| 变量名 | 必填 | 示例 | 详细备注 |
| :--- | :---: | :--- | :--- |
| **ADMIN** | ✅ | `123456` | 后台管理面板登录密码（唯一必填变量；别名 `admin`/`PASSWORD`/`password`/`pswd`/`TOKEN` 也可，但只建议用 `ADMIN`，多个别名同时设置时取值优先级以代码实现为准） |
| **KEY** | ❌ | `CMLiussss` | 加密密钥，参与派生 UUID 与订阅 token，改它会连带改派生 UUID/token（设了固定 `UUID` 时 UUID 与订阅 token 均不变）；设了它还可访问 `/<KEY的值>` 快速跳转订阅（需绑 KV）。没设 `ADMIN` 时它还会充当面板密码，不建议这样用 |
| **HOST** | ❌ | `vless.example.com` | 节点里写的主机名，多个用逗号/换行分隔、第一个为主；不设用访问域名 |
| **PATH** | ❌ | `/mypath` | 节点路径前缀；不设为 `/`，改后旧节点路径失效需刷新订阅 |
| **UUID** | ❌ | `90cd4a77-141a-43c9-991b-08263cfe9c10` | 强制固定UUID，只支持**UUIDv4**标准格式 |
| **PROXYIP** | ❌ | `proxyip.cmliussss.net:443` | 全局自定义反代 IP  |
| **URL** | ❌ | `https://cloudflare-error-page-3th.pages.dev` | 默认主页伪装地址（可填写网页 URL） |
| **GO2SOCKS5** | ❌ | `blog.cmliussss.com`,`*.ip111.cn`,`*google.com` | 强制走 SOCKS5 的名单 (`*` 为全局，域名用逗号分隔) |
| **DEBUG** | ❌ | `1`或`true` | **开发者模式**，默认**关闭**调试日志功能（console.log），设置`1`或`true`则**开启**调试日志功能 |
| **OFF_LOG** | ❌ | `1`或`true` | 默认**开启**KV日志记录功能，设置`1`或`true`则**关闭**日志记录功能 |
| **BEST_SUB** | ❌ | `1`或`true` | 默认**关闭**作为**优选订阅生成器**的功能，设置`1`或`true`则**开启**该功能 |
| **PRELOAD_RACE_DIAL** | ❌ | `1`或`true` | 默认**关闭**作为**预加载竞速拨号**的功能，设置`1`或`true`则**开启**该功能 |
| **TCP_CONCURRENT_DIAL**   | ❌ | `2` | **TCP 并发拨号数**，默认值为`2`；设置后不再根据中国移动网络自动降为单路 |
| **PROXY_CONCURRENT_DIAL** | ❌ | `1` | **反代并发拨号数**，默认值为`1`；数值越高连接速度越快，但 IP 切换也越频繁 |
| **REGIONS** | ❌ | `JP\|socks5://user:pass@1.2.3.4:1080` | Exit regions, one `label\|exit` per line. See [Exit regions](#-exit-regions). custom 分支：默认 ProxyIP 池拉取成功时会整体覆盖它，要用自己的先设 `PROXYIP_URL=off` |
| **EXIT_SHARDS** | ❌ | `4` | EXIT objects per location hint for `do=` regions, default `4` |
| **EXIT_ROTATE** | ❌ | `1` or `true` | Pick a random exit for every new connection instead of one per site, default off. See [Exit rotation](#exit-rotation) |
| **PROXYIP_URL** | ❌ | `https://example.com/proxyip.txt` | custom 分支：ProxyIP 出口池地址，默认 EDT-ONE 公开池；`off` 关闭自动拉取 |
| **BESTIP_URL** | ❌ | `https://example.com/bestip.txt` | custom 分支：CF 优选入口池地址，默认 EDT-ONE 公开池；`off` 关闭自动拉取，面板手动优选优先 |

### 🌏 Exit regions

Choose where each node's traffic leaves the internet from. There are three ways to do it, and you can mix them:

| Mode | Config needed | Exit IPs come from | Covers |
| :--- | :--- | :--- | :--- |
| Country exits (`country=`) | `EXIT` binding, KV recommended | Cloudflare, in the chosen country | Sites not hosted on Cloudflare |
| Proxy regions (`REGIONS` + SOCKS5/HTTP/...) | `REGIONS` | Your own proxies | All sites |
| Cloudflare location regions (`REGIONS` + `do=`) | `REGIONS`, `EXIT` binding | Cloudflare, near a location hint | Sites not hosted on Cloudflare (add a ProxyIP for the rest) |

#### Setup

- **Deploy as a Worker, not Pages.** The `do=` and `country=` modes run the tunnel inside the `EXIT` Durable Object, which only a Worker can define. `wrangler.toml` already declares the binding and migration:
  ```toml
  [[durable_objects.bindings]]
  name = "EXIT"
  class_name = "EXIT"

  [[migrations]]
  tag = "v1"
  new_sqlite_classes = ["EXIT"]
  ```
- **Deploy with `wrangler deploy --no-bundle`**, see [Deploy](#-deploy).
- **Bind KV** (`KV`) for country exits, so found exits survive cold starts and stay the same across isolates.
- Proxy-only `REGIONS` need neither the binding nor KV and also work on Pages.

#### 1. Country exits (no REGIONS needed)

Add `per_exit=1&country=<code>` to your subscription URL:

```
https://your.domain/sub?token=<token>&per_exit=1&country=sg
https://your.domain/sub?token=<token>&per_exit=1&country=sg,jp,hk&count=5&ips=2
```

It returns nodes named `SG-1`, `SG-2`, ... that exit from Cloudflare's IPs in that country.

| Parameter | Default | Range | Meaning |
| :--- | :---: | :---: | :--- |
| `country` | | ISO 3166 two-letter codes, comma separated | Countries to build nodes for |
| `count` | `3` | 1-10 | Nodes per country |
| `ips` | `1` | 1-5 | Exits behind each node; if one does not answer, the next takes over |
| `unique` | | `1` | Only exits with distinct IPs, so no two nodes share one. Small countries give fewer nodes |

How it works: the worker creates EXIT objects under the location hints that reach the country, asks each one where its connections appear from, keeps the ones that land in the country, and saves them in KV under `cf-exit:<country>`. The first request for a country takes a few seconds; later ones are instant.

- Countries found so far: US, GB, FR, NL, ES, PT, DE, AT, CZ, IT, PL, RO, SE, SG, HK, JP, KR, AU. Other codes try every hint.
- A country with no Cloudflare exit (TW, for instance) answers `503`. A rarer country can come back short of `count`; requesting the subscription again carries the search on.
- Each node's path is `/country=<code>.<n>` (or `.<n>x<ips>`), for example `/country=sg.2x3` is node 2 of Singapore backed by 3 exits. A plain `/country=sg` picks a random known exit. With `unique=1` the path ends in `u` (`/country=sg.2u`).
- An exit keeps the same IP for as long as it exists, and with `ips=1` the node name shows it (`SG-2 104.28.163.230`). Several exits in one country can share an IP, since a country has only a few Cloudflare locations; `unique=1` skips the repeats and keeps searching. Exits found before this version get their IP the first time `unique=1` is requested.
- Cloudflare's exit IPs in a country are shared by every account, so separate workers find overlapping IPs. Remove duplicates across workers on the client side if that matters.
- Failover between `ips` exits only happens when the WebSocket upgrade fails; a POST-based transport stays on the first exit.

#### 2. Proxy regions (REGIONS)

Set `REGIONS` to one `label|exit` per line. Repeat a label to pool several exits in that region:

```
JP|socks5://user:pass@203.0.113.10:1080
JP|socks5://user:pass@203.0.113.11:1080
US|http=user:pass@198.51.100.20:8080
SG|proxyip.sg.example.net:443
```

- Labels are case-insensitive and may contain `a-z`, `0-9`, `_` and `-`.
- An exit is any proxy segment the worker already understands (`socks5://`, `socks5=`, `s5=`, `gs5=`, `http=`, `https=`, `turn=`, `sstp=`). Anything else is treated as a ProxyIP host (an optional `proxyip=` prefix and comma-separated hosts are accepted).
- A proxy exit carries **all** traffic for that node. A ProxyIP-only region merges its hosts into one ProxyIP list, which only changes the exit for sites hosted on Cloudflare.
- Node paths:
  - `/region=jp`: use the whole JP pool. Each site sticks to one exit (rendezvous hashing on the site's root domain plus UUID), so adding or removing an exit only moves the sites that were on it. If the exit does not connect within 5 s the next one takes over, and a failed exit goes to the back of the queue for 60 s.
  - `/region=jp.2`: prefer JP exit 2 and fall back to the others only when it fails, so different nodes keep different, stable IPs.
  - An unknown label falls back to the normal exit.

#### 3. Cloudflare location regions (`do=`)

```
SG|do=apac-se
SG|proxyip.sg.example.net:443
EU|do=weur
EU|do=eeur
```

- `do=<hint>` (or `cf=<hint>`) hands the connection to an EXIT object created with that location hint, so it exits from Cloudflare's IPs near there. Hints: `wnam`, `enam`, `weur`, `eeur`, `apac`, `apac-ne` (JP/KR), `apac-se` (SG/HK), `oc`, `afr`, `me`.
- Placement is best effort: a hint picks a broad area, not a country. Use country exits when the exact country matters.
- A Cloudflare-hosted site cannot be reached from a Cloudflare IP directly, so add a `label|proxyip` line to the region if those sites matter; it is used as the fallback.
- With several `do=` lines, `/region=eu.1` picks the first hint and `/region=eu` picks one at random.
- `EXIT_SHARDS` (default `4`) spreads concurrent tunnels over that many objects per hint.

#### Exit rotation

By default a node keeps the same exit for the same site, which suits logins. Set `EXIT_ROTATE` to `1` to draw a random exit for every new connection, for both proxy pools and ProxyIPs:

- One connection keeps its IP. A page that opens several connections may show several IPs.
- The draw stays inside the region's pool, so `region=jp` still exits in JP. A pool with one exit has nothing to rotate to.
- Failover still applies. A pinned node (`/region=jp.2`, or any `per_exit=1` node) of a proxy region keeps its own exit.
- `do=` and `country=` exits are not affected.

#### Subscription parameters

| Parameter | Effect |
| :--- | :--- |
| (none) | Normal nodes, plus a `[JP] ...` copy of each preferred IP for every region in `REGIONS` |
| `region=jp,us` | Only the regions listed (normal nodes are left out) |
| `per_exit=1` | One node per exit (`JP-1`, `JP-2`, `US-1`, ...) using the worker's own domain as entry, so nodes stay identical between refreshes. Use this form when a client pins nodes by name |
| `per_exit=1&country=sg` | Country exits, see above. Takes priority over `REGIONS` |

`region=` is passed through to the subscription converter (Clash, sing-box, ...). `per_exit` and `country` only apply to the raw subscription, so import those as a v2rayN / mixed subscription.


---

## 🔧 高级实用技巧
如需修改 **订阅地址里的TOKEN** 和 **用于节点验证的UUID** ，可通过修改变量
1. 修改`ADMIN`或`KEY`变量的值，可以随机修改 **订阅地址里的TOKEN** 和 **用于节点验证的UUID**
2. 设置`UUID`变量可以强制固定 **订阅地址里的TOKEN** 和 **用于节点验证的UUID**，注意必须是**UUIDv4**标准格式，否则会导致节点无法使用。

本工具支持通过 **PATH路径** 动态切换底层代理方案：

- 指定 `PROXYIP` 案例
   ```url
   /proxyip=proxyip.cmliussss.net
   /?proxyip=proxyip.cmliussss.net
   ```

- 指定 `SOCKS5` 案例
   ```url
   /socks5=user:password@127.0.0.1:1080
   /?socks5=user:password@127.0.0.1:1080
   /socks://dXNlcjpwYXNzd29yZA==@127.0.0.1:1080 (默认激活全局SOCKS5)
   /socks5://user:password@127.0.0.1:1080 (默认激活全局SOCKS5)
   ```

- 指定 `HTTP代理` 案例
   ```url
   /http=user:password@127.0.0.1:1080
   /http://user:password@127.0.0.1:8080 (默认激活全局SOCKS5)
   ```

- 指定 `Trojan fallback` 案例（由于使用场景为自建对接, 仅 Trojan 入站，fallback 服务需为同密码、非 WebSocket、非 TLS. 此时 UDP 透传给 fallback, 性能优秀, 功能完整）
   ```url
   /trojan=1.1.1.1:1234
   ```

---

## 💻 客户端适配情况

| 平台 | 推荐客户端 |
| :--- | :--- |
| **Windows** | [v2rayN](https://github.com/2dust/v2rayN/releases)、[Hiddify](https://github.com/hiddify/hiddify-app/releases)、[FlClash](https://github.com/chen08209/FlClash/releases)、[mihomo-party](https://github.com/mihomo-party-org/clash-party/releases)、[Clash Verge Rev](https://github.com/clash-verge-rev/clash-verge-rev/releases)、[Clashmi](https://github.com/KaringX/clashmi/releases)、[FlyClash](https://github.com/GtxFury/FlyClash/releases)、[Karing](https://github.com/KaringX/karing/releases)、[Bettbox](https://github.com/appshubcc/Bettbox/releases) |
| **Android** | [v2rayNG](https://github.com/2dust/v2rayNG/releases)、[ClashMetaForAndroid](https://github.com/MetaCubeX/ClashMetaForAndroid/releases/)、[FlClash](https://github.com/chen08209/FlClash/releases)、[Clashmi](https://github.com/KaringX/clashmi/releases)、[Hiddify](https://github.com/hiddify/hiddify-app/releases)、[NekoBox](https://github.com/MatsuriDayo/NekoBoxForAndroid/releases)、[FlyClash](https://github.com/GtxFury/FlyClash/releases)、[Karing](https://github.com/KaringX/karing/releases)、[Bettbox](https://github.com/appshubcc/Bettbox/releases) |
| **iOS** | Surge、Shadowrocket、Stash、[Hiddify](https://github.com/hiddify/hiddify-app/releases)、Loon、Egern、[Clashmi](https://clashmi.app/download)、[Karing](https://karing.app/)、Quantumult X |
| **macOS** | [FlClash](https://github.com/chen08209/FlClash/releases)、[mihomo-party](https://github.com/mihomo-party-org/clash-party/releases)、[Clash Verge Rev](https://github.com/clash-verge-rev/clash-verge-rev/releases)、Surge、[Clashmi](https://clashmi.app/download)、[Karing](https://karing.app/)、[FlyClash](https://github.com/GtxFury/FlyClash/releases) |
| **鸿蒙** | [ClashBox](https://github.com/xiaobaigroup/ClashBox/releases) |
---

## ⭐ 项目热度

![Stargazers over time](https://github.com/cmliu/cmliu/blob/main/star/edgetunnel.svg)

---

## 🙏 特别鸣谢
### 💖 赞助支持 - 提供云服务器维持[订阅转换服务](https://sub.cmliussss.net/)
- [Yuusei Network](https://yuusei.io/)
- [VMRack](https://www.vmrack.net?ref_code=5Zk7eNhbgL7)

### 🛠 开源代码引用
- [zizifn/edgetunnel](https://github.com/zizifn/edgetunnel)
- [3Kmfi6HP/EDtunnel](https://github.com/6Kmfi6HP/EDtunnel)
- [SHIJS1999/cloudflare-worker-vless-ip](https://github.com/SHIJS1999/cloudflare-worker-vless-ip)
- [Stanley-baby](https://github.com/Stanley-baby)
- [ACL4SSR](https://github.com/ACL4SSR/ACL4SSR/tree/master/Clash/config)
- [股神](https://t.me/CF_NAT/38889)
- [Workers/Pages Metrics](https://t.me/zhetengsha/3382)
- [白嫖哥](https://t.me/bestcfipas)
- [Mingyu](https://github.com/ymyuuu/workers-vless)
- [ToiCF/CF-Workers-HTTPS](https://github.com/ToiCF/CF-Workers-HTTPS)
- [ToiCF/CF-Workers-TURN](https://github.com/ToiCF/CF-Workers-TURN)
- [ToiCF/CF-Workers-SoftEther](https://github.com/ToiCF/CF-Workers-SoftEther)
- [eooce](https://github.com/eooce/Cloudflare-proxy)
- [Sukka](https://ip.skk.moe/)
- [zhangtaile](https://github.com/cmliu/edgetunnel/pull/999)
- [1345695](https://github.com/1345695/edcloudwasm)
- [ToiCF/GrainTCP](https://github.com/ToiCF/GrainTCP)
- [xream](https://github.com/cmliu/edgetunnel/pull/1359)
- [ToiCF/CF-Workers-TGProxy](https://github.com/ToiCF/CF-Workers-TGProxy)

---

## ⚠️ 免责声明

1. 本项目（"edgetunnel"）仅供**教育、科学研究及个人安全测试**之目的。
2. 使用者在下载或使用本项目代码时，必须严格遵守所在地区的法律法规。
3. 作者 **cmliu** 对任何滥用本项目代码导致的行为或后果均不承担任何责任。
4. 本项目不对因使用代码引起的任何直接或间接损害负责。
5. 建议在测试完成后 24 小时内删除本项目相关部署。

---

**如果您觉得项目对您有帮助，请给一个 Star 🌟，这是对我最大的鼓励！**
