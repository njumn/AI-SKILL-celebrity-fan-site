# celebrity-fan-site

明星安利站制作 Skill：单文件 HTML 粉丝站 + 微信朋友圈「好友视角」模拟 + GitHub Pages 发布。
案例：《穆祉丞 · 局部宇宙》→ https://njumn.github.io/

## 怎么用

把本仓库整个文件夹放进 skills 目录（本机已装在 `.user_skills/celebrity-fan-site`），之后直接说：

- 「给 XX 做一个安利站 / 个人网页」
- 「给 XX 的网页加一个朋友圈（像我是他微信好友一样）」
- 「更新一下 XX 的安利站并发布到 GitHub」

## 结构

| 文件 | 用途 |
| --- | --- |
| `SKILL.md` | 主流程：资料采集 → 搭建 → 朋友圈模块 → 自检 → 发布 |
| `references/content-research.md` | 资料搜集、真实图片、微博原图文采集 |
| `references/site-blueprint.md` | 11 个区块蓝图、设计 tokens、交互与自检 |
| `references/wechat-moments.md` | 朋友圈模块、人设设定、点赞评论名单规则 |
| `references/github-pages-deploy.md` | GitHub Pages 发布、更新、改用户名的坑 |
| `scripts/pack_site.py` | 把 `html + assets/` 打成 zip |
| `scripts/upload_quax.py` | 上传 zip 到 qu.ax 并打印直链 |
