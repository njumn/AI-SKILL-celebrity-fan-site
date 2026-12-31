# GitHub Pages 发布与维护

## 现状（2026-12-31）

- 用户 GitHub：**njumn**（id 192755065，原 loveminnie888，已改名）
- 站点仓库：**`njumn/njumn.github.io`**（public，用户站仓库，Pages 自动开通）
- 线上地址：**https://njumn.github.io/**
- 旧仓库 `njumn/loveminnie888.github.io` 已弃用（仍可访问：https://njumn.github.io/loveminnie888.github.io/），可留可删
- 页面源码里的 `index.html` 由 workflow 从 zip 里复制自 `muzhicheng-universe.html`

## 为什么用 GitHub Pages

- 豆包 HTML 发布链接是 `*.doubao.link/app/app_xxx`，有平台壳和「豆包AI生成」字样，用户明确拒绝；用户接受 GitHub Pages 的 `https://<username>.github.io/`。
- 必须用「用户站仓库」`<username>.github.io`：会自动开通 Pages 并自动构建。普通仓库用 GITHUB_TOKEN 跑 `actions/configure-pages@v5 enablement:true` 会失败 —— 不要走那条路。

## 发布 / 更新流水线

1. **打包**：`python scripts/pack_site.py <site.html>` → zip 根目录是 html 文件 + `assets/`（案例输出 `C:\Users\21696\Desktop\mzc\穆祉丞局部宇宙-网页打包.zip`，52 entries ≈ 12.09MB）。
2. **上传**：`python scripts/upload_quax.py <zip>` → 打印 `https://qu.ax/<id>`（页面）与直链 `https://qu.ax/x/<id>.zip`、`size`、`expires`。
3. **更新 workflow** `.github/workflows/publish.yml`：把 `curl ... -e "https://qu.ax/<id>" ... "https://qu.ax/x/<id>.zip"` 两处换新。
   - 工具：`execute_defer_tool` 调 `mcp__github_oauth__create_or_update_file`（先用 `tool_search` 拿 schema）。
   - 必填 `owner, repo, path, branch:"main", content, message` + 现有文件 blob **sha**。sha 可读 `GET https://api.github.com/repos/<owner>/<repo>/contents/.github/workflows/publish.yml` → `.sha`（base64 解码 `.content`）。
   - `raw.githubusercontent.com` 在 PowerShell 里可能 SSL 失败，用 api.github.com 更稳。
4. **触发**：push 该文件即触发（`on.push.paths` 只监听 publish.yml），不需要手动 dispatch。
5. **等构建**：轮询 `GET https://api.github.com/repos/<owner>/<repo>/actions/runs?per_page=5`（无需鉴权），直到最新一条 `pages build and deployment` 为 `completed / success`（通常 1–2 分钟；期间可能出现 cancelled 的旧 run，忽略）。`Publish site from package` 先 success，后面才跑 pages build。
6. **验证**：`Invoke-WebRequest "https://<owner>.github.io/?v=<时间戳>"` 检查 `StatusCode 200`、`<title>`、关键新增文案存在 / 旧文案已消失；再抽一个 `assets/xxx.jpg` 看 200。通过后 `present_files` 交付链接。

## workflow 模板（当前线上版本）

```yaml
name: Publish site from package

on:
  push:
    branches: [main]
    paths:
      - '.github/workflows/publish.yml'
  workflow_dispatch:

permissions:
  contents: write

jobs:
  publish:
    runs-on: ubuntu-latest
    steps:
      - name: Checkout
        uses: actions/checkout@v4
      - name: Download and unpack
        run: |
          set -e
          curl -fL --retry 3 -A "Mozilla/5.0" -e "https://qu.ax/<id>" -o site.zip "https://qu.ax/x/<id>.zip"
          rm -rf site_pkg
          mkdir site_pkg
          unzip -q site.zip -d site_pkg
          rm -rf assets
          cp -r site_pkg/assets ./assets
          cp site_pkg/muzhicheng-universe.html ./index.html
          ls -la | head -20
      - name: Commit site
        run: |
          git config user.name "github-actions[bot]"
          git config user.email "41898282+github-actions[bot]@users.noreply.github.com"
          git add index.html assets
          git diff --cached --quiet || git commit -m "Publish 穆祉丞 · 局部宇宙"
          git push
```

## 从零新建站点仓库（换账号 / 新站时）

1. `mcp__github_oauth__create_repository`：`{"name":"<username>.github.io","private":false,"autoInit":true,"description":"…"}`
2. `mcp__github_oauth__create_or_update_file`：`owner=<username>, repo=<username>.github.io, path=.github/workflows/publish.yml, branch=main, content=<上面模板>`（autoInit 后 main 分支已存在）
3. 等 `Publish site from package` 成功、`pages build and deployment` 成功 → 验证 `https://<username>.github.io/`。

## 改 GitHub 用户名之后（这次踩过的坑）

- 改用户名只能**用户本人**在网页操作：右上角头像 → Settings → **Account（账户）** → **Change username**，或直达 `github.com/settings/admin`，输入新名字后按提示输密码确认。头像下拉菜单里没有改名入口。
- GitHub 连接器（`mcp__github_oauth__*`）没有改用户名、改仓库名的工具；内置浏览器 `bib` 没有 GitHub 登录态（打开会跳 /login）。
- 改名后旧用户站仓库**不会自动改名**：`https://<新名>.github.io/` 会 404，旧仓库变成项目站：`https://<新名>.github.io/<旧仓库名>/` 仍 200。
- 两种修复，任选其一：
  - **A（让用户改）**：仓库 Settings → General → Repository name 改成 `<新名>.github.io` → Rename（直达 `https://github.com/<新名>/<旧仓库名>/settings`）。改完 Pages 仍生效。
  - **B（自己动手，本次采用）**：新建仓库 `<新名>.github.io`（create_repository public + autoInit）→ 用 create_or_update_file 写同样内容的 `publish.yml` → 等两个 run 完成 → `https://<新名>.github.io/` 验证。旧仓库不用管。
- 仓库改名/新建后，把本文档「现状」段的 owner/repo/URL 更新。

## 其他坑

- qu.ax：上传接口 `POST https://qu.ax/upload.php`，字段名 `files[]`；返回 `files[0].url = https://qu.ax/<id>`，**直链是 `https://qu.ax/x/<id>.zip`**（不是页面地址），下载带 Referer + 浏览器 UA 更稳。`expires` 是 unix 时间戳（约半年后）；过期了就重新上传换链接。
- 曾试过但不可用/不适合：is.gd / v.gd / tinyurl（网络或 SSL 失败）、catbox、0x0.st（停用）、envs.sh（≤2MB）、Netlify 匿名（401）、surge；lark-cli 不带 `--app-id` 重复发布会新建重复页面。
- github connector 的 `create_or_update_file` 写含中文的 content 没问题；commit author 显示用户邮箱。
- 状态查询命令（PowerShell）：
  `$h=@{ "User-Agent"="ps" }; Invoke-RestMethod "https://api.github.com/repos/njumn/njumn.github.io/actions/runs?per_page=6" -Headers $h`
- 交付：`present_files` 传 `https://njumn.github.io/`（name：穆祉丞 · 局部宇宙｜个人安利站）。
