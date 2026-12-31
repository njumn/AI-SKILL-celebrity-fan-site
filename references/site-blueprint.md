# 站点结构蓝图（案例：《穆祉丞 · 局部宇宙》）

## 文件与资源

- 单个 HTML：`<项目目录>/<拼音>-universe.html`（如 `muzhicheng-universe.html`，约 210KB，CSS/JS 全部内联）；`assets/` 放 jpg（案例 51 张 ≈ 11.6MB）。
- `<head>`：`<title>姓名 · 站名｜姓名个人安利站</title>`；`meta description`、`og:title`、`og:site_name`、`og:description`、`og:type=website`、`theme-color=#0A0607`；inline data-URI SVG favicon（渐变圆 + 姓氏）；**不得出现 doubao / 豆包 / GPT 字样**。
- 字体（自托管镜像，不连 Google）：
  `https://miaoda.feishu.cn/fonts/css2?family=Noto+Serif+SC:wght@600;700;900&family=Noto+Sans+SC:wght@300;400;500;700&family=Oswald:wght@400;500;600;700&family=Cormorant+Garamond:ital,wght@1,500;1,600&family=Ma+Shan+Zheng&display=swap`
  每个 `font-family` 带系统回退：`"Noto Serif SC","Source Han Serif SC","Songti SC","SimSun",serif` / `"Noto Sans SC","PingFang SC","Microsoft YaHei",sans-serif`。

## 设计 Tokens（CSS `:root`，按应援色替换）

```css
--bg:#0A0607; --bg-2:#120A0C; --bg-3:#160C0E;
--panel:rgba(255,238,228,.055); --line:rgba(255,214,190,.14);
--ink:#FFF6EF; --muted:#D8BDB2; --dim:#A88A80;
--orange:#FF8A45; --pink:#FF6E9C; --peach:#FFB48C; --gold:#FFD27D;
--grad:linear-gradient(100deg,#FFB067 0%,#FF8A45 28%,#FF6E9C 68%,#FFA7C0 100%);
--ease:cubic-bezier(.16,1,.3,1); --radius:26px;
```

暗色暖调 + 橙粉渐变，全站统一：标题渐变字、卡片玻璃质感（`--panel` + `--line`）、按钮用 `--grad`、光晕 `.glow-a/.glow-b`。

## 页面区块（顶部固定导航 + 移动端菜单）

| 编号 | id | 名称 | 内容 / 交互要点 |
| --- | --- | --- | --- |
| — | `#home` | Hero 首屏 | 巨幅人像（`hero_*.jpg`）、站名大字、副标、CTA 按钮、生日/应援色标签、**生日倒计时**、数据数字滚动 |
| 01 | `#about` | About Him · 关于他 | 资料卡（本名、生日、籍贯、星座、血型/身高、学校、粉丝名、宠物）、引言 blockquote、标签 |
| 02 | `#music` | Music Planet · 音乐星球 | 作品/单曲卡片、听歌链接（**网易云音乐** `https://music.163.com/#/artist?id=51253492`）、歌词/介绍 |
| 03 | `#stage` | Stage Archive · 舞台星系 | 舞台照网格（`stage_*.jpg`），点击进 lightbox，hover 文案 |
| 04 | `#film` | Film & Show · 光影档案 | 影视 / 综艺卡片（`variety_*.jpg`） |
| 05 | `#fashion` | Fashion & Honor · 时尚坐标 | 红毯、代言、奖项（`fashion_*.jpg`、`portrait_*.jpg`） |
| 06 | `#tour` | Tour & Timeline · 宇宙航线 | 巡演 / 大事记 `timeline`（`.tl-*`） |
| 07 | `#workshop` | Fan Workshop · 应援工坊 | 3 个小工具：① LED 灯牌定制（输入文字→灯牌预览，`MU ZICHENG · 小纸团`）② 投喂猫「面团」（点小鱼干触发提示）③ 小纸团人格测试（4 题） |
| 08 | `#moments` | WeChat Moments · 好友视角 | 手机壳朋友圈（详见 `wechat-moments.md`）+ 右侧好友名片 / 熟悉度 / 玩法卡 |
| 09 | `#scholar` | Scholar Test · 十级学者 | 10 题单选 quiz：进度、选项反馈、分数与等级评语（满分「十级学者」）、重试 |
| 10 | `#fans` | 小纸团基地 | 应援色卡（脂橙）、点击「灯海」粒子、`localStorage` 留言板、玩法提示 |

页脚：`Made with 🧡💗 by 小纸团 · 2026.12.31` + 免责声明。另有浮动按钮（FAB）、toast、mobile menu。

每个 section 头部格式：`<span class="sec-idx">NN</span>` + `<p class="sec-kicker">EN · 中文</p>` + `<h2 class="sec-title">…<em>渐变强调词</em></h2>` + `<p class="sec-sub">…</p>` + `<span class="sec-count">… · NN / 10</span>`。

## CSS 组织（带注释的编号段落）

0 Tokens & Reset → 1 Fixed atmosphere layers（`#stars` canvas 星空、`.cursor-glow`、`.grain`、`.progress`）→ 2 Loader → 3 Topbar/nav → 4 Shared layout & section head → 5 Hero → 6 About → 7 Music → 8 Stage → 9 Film & variety → 10 Fashion & honors → 11 Tour & timeline → 12 Fans → 13 Footer/FAB/toast → Moments 专属样式（`.wx-*`）→ 14 Responsive（≈980px、≈640px 断点）。
所有 CSS 类名以组件为前缀（`.wx-*`、`.tl-*`、`.f-*`…），避免冲突。

## JS 组织（14 个自执行 IIFE，按段注释）

1. Starfield canvas（`#stars`）
2. Cursor glow
3. Loader / topbar scrolled / scroll progress / mobile menu
4. Reveal on scroll（`IntersectionObserver` + `.reveal`）+ 当前导航高亮
5. 生日倒计时
6. Toast / 纸团特效
7. 留言板（localStorage）
8. Stats count-up
9. Lightbox gallery —— 选择器要覆盖所有相册（含 `.wx-imgs img`，当前全站 48 张参与）
10. LED sign customizer
11. Feed the cat（面团）
12. Fan persona quiz（4 题）
13. Scholar quiz（10 题）
14. WeChat Moments（见 `wechat-moments.md`）

通用约定：`window.showToast(msg)`；`body.loaded` 控制 loader 淡出；`data-*` 属性挂状态；所有 `addEventListener` 前先 `if (!el) return` 防呆。

## 动画 / 体验

- `scroll-behavior: smooth`、`.reveal` 进入视口渐显（`--d` 变量做 stagger）、`transform/opacity` 过渡、`prefers-reduced-motion` 降级。
- 图片：首屏外全部 `loading="lazy"`，`display:block; max-width:100%`；`object-fit:cover` 网格裁切；`cursor:zoom-in` 的图才能点开 lightbox。
- 深色滚动条、`::selection` 用主色。
- 模块化重复「section → 多个 section 标题 → 编号 NN / 10」。

## 自检（shot.py）与验收标准

```bash
SKILL_DIR="<workspace>/.skills/html"
python "$SKILL_DIR/scripts/shot.py" site.html --only both
python "$SKILL_DIR/scripts/shot.py" site.html --only desktop --eval-file check.js
```

期望输出：`STATUS: OK` / `scriptSyntax: PASS` / `markupIntegrity: PASS` / `consoleErrors: 0` / `brokenImages: 0`。

`check.js` 示例（IIFE 返回 JSON 字符串）：

```js
(() => {
  const out = { title: document.title, posts: document.querySelectorAll('.wx-post').length,
    lightboxImgs: document.querySelectorAll('.lightbox img, [data-lightbox] img').length,
    overflowX: document.documentElement.scrollWidth - window.innerWidth };
  const p0 = document.querySelector('.wx-post[data-post="p0"]');
  p0.querySelector('.wx-more').click();
  p0.querySelector('.wx-pop-like').click();
  out.afterLike = p0.querySelector('.wx-likes').textContent.trim();
  return JSON.stringify(out);
})()
```

- 页面总高度大（`doc 1440x16000+`）是正常的单页长页。
- 改完先本地自检，再打包上线；线上用 `Invoke-WebRequest "https://njumn.github.io/?v=<时间戳>"` 检查 200、`<title>` 和关键文案。
- 不要在还没自检的情况下交付；也不要为像素级微调反复截图。

## 文案 / 命名

- 站名可自造概念（例：「局部宇宙」= 他的名字 + 宇宙），全站统一。
- 语气：粉丝向、温柔、有细节，但涉及真实信息一定要有出处。
- 链接一律 `target="_blank" rel="noopener"`。
