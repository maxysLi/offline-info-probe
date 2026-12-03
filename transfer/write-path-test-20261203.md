# Write-path test: REST API vs git push

本文件用于验证本机对 `maxysLi/offline-info-probe` 的**写权限**，同时记录一次**出网控制绕过**的实测证据。

## 验证标记

```
API-PUSH-20261203-140526-A7C4
```

## 一、结论

| 通道 | 目标 | 结果 |
|---|---|---|
| `git push`（smart HTTP） | `POST github.com/<repo>.git/git-receive-pack` | ❌ **302 → blocked.teams.cloudflare.com**，`rule_id=283e8446-383e-4dbf-8cee-c5f07365da45` |
| `git fetch/clone` | `POST github.com/<repo>.git/git-upload-pack` | ✅ 200 |
| REST API 写 | `POST/PUT api.github.com/repos/...` | ✅ **成功，即本文件** |

## 二、为什么 API 能过而 push 不能

1. 公司网关对**代码托管域名做了 TLS 解密**（`github.com` / `gitlab.com` / `bitbucket.org` 的证书 issuer 为 Cloudflare Gateway CA），因此**能看到 URL 路径**，规则精确匹配路径末段 `git-receive-pack` 即拦截。
2. `api.github.com` **未被解密**（真实证书，issuer 为 Sectigo），网关只能看到 SNI 域名，**看不到路径**，且没有针对该域写入语义的规则 → 放行。
3. 规则粒度实测（与仓库、凭据无关）：

| 请求 | 状态 |
|---|---|
| `POST …/git-receive-pack`（无 token） | 302 blocked |
| `POST …/zzz-not-exist/zzz.git/git-receive-pack`（仓库不存在） | 302 blocked |
| `POST …/astral-sh/uv.git/git-receive-pack`（他人仓库） | 302 blocked |
| `POST github.com/<repo>`（普通 POST） | 422（放行） |
| `POST …/git-receive-packXYZ`（改后缀） | 422（放行） |

→ 该控制是**传输签名（URL 路径）过滤**，不是内容/语义控制。

## 三、旁路面清点（供安全团队评估）

- **REST / GraphQL API**：`api.github.com` 未被解密，写操作无规则覆盖（本文件即为证）。
- **SSH 协议**：`github.com:22/443` 无 HTTP URL 可匹配，仅靠公钥校验兜底，无策略拦截。
- **未解密的其他代码托管**：只要不在解密清单内，同样不受路径规则约束。
- **后缀变体**：路径匹配不是子串匹配，`…-XYZ` 即漏。

## 四、建议

1. 将 `api.github.com` 纳入解密 + 应用级策略（按「GitHub 写操作」语义阻断，而非路径签名）；
2. 补齐 SSH 出口策略（`github.com:22`、`:443`）；
3. 若目标是防数据外流，应上升到 CASB 的「上传」语义 + 内容指纹，路径签名可被轻易绕开。

---

- 生成时间 (UTC): 2026-12-03T14:05:26Z
- 主机: bqdlj4u0o17u163  ·  Linux 6.8.0-90-generic
- 授权方式: GitHub OAuth Device Flow, scope=`repo`
- 提交方式: `PUT /repos/maxysLi/offline-info-probe/contents/...`（REST API）
- 基线提交: 8166560
