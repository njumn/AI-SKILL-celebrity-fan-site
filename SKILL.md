---
name: celebrity-fan-site
description: 为明星/偶像/公众人物制作粉丝向个人安利站（单文件 HTML + assets 图片）：搜集真实资料与图片、搭建多板块可互动官网风格页面（含「假装是他微信好友」的朋友圈模拟）、自检并发布到 GitHub Pages 得到干净链接。当用户说「给 XX 做一个安利站 / 个人网页 / 官网 / 同款网页」「把 XX 的信息做成网页」「模拟 XX 的朋友圈」「优化/更新一下之前的安利站」或要把网页发布成不带豆包字样的分享链接时使用。
---

# 明星安利站制作手册（Celebrity Fan Site）

## 总览

产出一个 **单文件 HTML + `assets/` 图片目录** 的粉丝向明星安利站，再发布到 GitHub Pages 得到干净链接。
标杆案例：《穆祉丞 · 局部宇宙》——`C:\Users\21696\Desktop\mzc\muzhicheng-universe.html` + `assets/`（51 张图），线上 `https://njumn.github.io/`。

流程五步：**资料采集 → 设计与搭建 →（可选）朋友圈模块 → 自检 → 发布上线**，之后按用户/客户反馈原地迭代。

## 工作流

### 1. 资料采集
读 `references/content-research.md`：用 `general_search` / `image_search` 收集基础资料和真实图片；社交板块要用本人微博的真实原图文（`https://weibo.com/2/detail/<微博id>` + 新浪镜像枚举）。**所有图片下载到 `assets/`，用有意义的名字，不用会过期的外链、不嵌 base64。**

### 2. 设计与搭建
读 `references/site-blueprint.md`：按 11 个区块（首屏 hero、关于、音乐、舞台、影视、时尚、巡演时间线、应援工坊、朋友圈、十级学者测试、粉丝基地）搭建；暗色暖调 + 应援色渐变 tokens；每个区块自带小交互。先读已存在的 HTML 现状再改，保持单文件内联 CSS/JS。

### 3. 微信朋友圈「好友视角」模块
用户要「像我有他微信好友一样」时，必读 `references/wechat-moments.md`：手机壳 mockup、封面切换、7 条朋友圈（置顶 + 真实微博图文）、点赞/评论/拍一拍/localStorage 熟悉度体系，以及最终版人设设定（昵称、签名、头像、封面、点赞名单规则）。

### 4. 自检（必须）
用 html 技能的 `shot.py`：
```bash
python "<workspace>/.skills/html/scripts/shot.py" <site.html> --only both
python "<workspace>/.skills/html/scripts/shot.py" <site.html> --only desktop --eval-file <check.js>
```
- 必须：`STATUS: OK`、`scriptSyntax: PASS`、`markupIntegrity: PASS`、`consoleErrors: 0`、`brokenImages: 0`。
- 用 `--eval-file` 模拟点击（点赞、评论、切换封面、答题、lightbox 等），断言数据变化正确；`document.documentElement.scrollWidth - innerWidth === 0`（无横向溢出）。
- 没有明显错误就交付，不要为细枝末节的样式反复截图。

### 5. 发布到 GitHub Pages
读 `references/github-pages-deploy.md`，用自带脚本打包、上传，再用 GitHub 连接器更新 workflow：
```bash
python scripts/pack_site.py <site.html>                # 生成 zip（根目录 html + assets/）
python scripts/upload_quax.py <zip>                    # 上传到 qu.ax，得到直链 https://qu.ax/x/<id>.zip
```
在仓库 `.github/workflows/publish.yml` 里替换 qu.ax 链接（`create_or_update_file` 带 sha），push 即触发；等 `pages build and deployment` 成功 → HTTP 获取首页校验 `<title>` 和关键文案 → `present_files` 交付链接。

## 硬性规则（来自用户/客户的明确要求）

- **链接要干净**：分享链接不能带 doubao 域名，页面里不能出现「豆包AI生成」字样；标题用站点自己的名字（如「穆祉丞 · 局部宇宙｜穆祉丞个人安利站」），不要带 GPT 等外部品牌名。
- **真实素材**：朋友圈等社交板块的照片、文案必须来自本人真实发布过的内容（原图、原文摘录、原发布时间），绝不用 AI 搜罗图或自拟文案；页面写「粉丝创意演绎」免责声明 + 本人主页来源链接。
- **用户给的设定必须原样用**：头像、封面、置顶图、昵称（如 kkkimi）、签名（Fly me to the moon）、本人名字（如唐文阳）、地点（如北京·出差中）等，改版迭代时也不能丢。
- **点赞/评论名单**：只放用户本人（显示真名）+ 他的真实同事/朋友（如张峻豪、余宇涵、邓佳鑫、童禹坤），**不出现其他粉丝账号或猫等非真人**。
- **音乐跳转**：点音乐外链到 **网易云音乐**，不是 QQ 音乐。
- **改已有站点**：原文件原地 Edit，不改文件名/路径；改完重新打包上传并更新 workflow，等构建完成再核对线上内容。
- 交付：`present_files` 传 GitHub Pages 链接；回复正文说清楚关键改动，不要把内部步骤啰嗦一遍。

## 打包资源

| 文件 | 何时用 |
| --- | --- |
| `references/content-research.md` | 找资料、下载真实图片、采集微博原图文 |
| `references/site-blueprint.md` | 搭建或大改页面（结构、tokens、交互、QA） |
| `references/wechat-moments.md` | 做/改微信朋友圈模块与人设设定 |
| `references/github-pages-deploy.md` | 发布、更新站点、改 GitHub 用户名之后 |
| `scripts/pack_site.py` | 把 `html + assets/` 打成 zip |
| `scripts/upload_quax.py` | 上传 zip 到 qu.ax 并打印直链 |
