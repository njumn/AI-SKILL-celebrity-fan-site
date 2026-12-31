# 微信朋友圈「好友视角」模块（假装是他微信好友）

案例位置：`#moments`（08 区块）——左边一台 iPhone 外形手机壳，右边三张卡（好友名片 / 好友熟悉度 / 玩法）。
目标：让访客像刷自己微信好友的朋友圈一样，给他点赞、评论、拍一拍、换封面。

## 1. 手机壳结构（`.wx-phone`）

```
.wx-phone > .wx-screen
  ├ .wx-island（灵动岛） / .wx-status（时间 23:16 + 信号 + 电量）
  ├ .wx-navbar（‹  朋友圈  📷）
  ├ .wx-scroll
  │   ├ .wx-cover（196px 高，.wx-cover-imgs 多张叠放、.active 显示）
  │   │   ├ #wxCoverBtn「⟳ 换封面」 / #wxCoverTip「封面 1 / 5 · 企鹅」
  │   ├ .wx-me（.wx-ava-lg 70px 头像 / .wx-nick 昵称 / .wx-sign 签名）
  │   ├ .wx-feed > article.wx-post[data-post=p0..p6]
  │   └ .wx-end「— 已经看到这里啦 —」
  ├ #wxScrollHint「↕ 上滑，还有 6 条朋友圈」
  └ .wx-homebar
```

单条朋友圈 `article.wx-post`（置顶的 p0 加 `.wx-pinned` 类）：

```html
<article class="wx-post wx-pinned" data-post="p0">
  <img class="wx-ava" src="assets/wx_avatar.jpg" alt="穆祉丞微信头像">
  <div class="wx-body">
    <div class="wx-name">kkkimi<span class="wx-pin">置顶</span></div>
    <p class="wx-text">正文</p>
    <div class="wx-imgs n2"><img loading="lazy" src="assets/wx_pin_1.jpg" alt="…">…</div>
    <div class="wx-meta">
      <span class="wx-when">2026年11月16日 22:51</span>
      <button class="wx-more" aria-label="给这条朋友圈点赞或评论" aria-expanded="false">··</button>
      <div class="wx-pop" hidden>
        <button class="wx-pop-like" type="button">♡ 赞</button>
        <button class="wx-pop-cmt" type="button">💬 评论</button>
      </div>
    </div>
    <div class="wx-social" hidden></div>
    <form class="wx-cmt-form" hidden>
      <input type="text" maxlength="60" placeholder="说点什么…" aria-label="评论内容">
      <button type="submit">发送</button>
    </form>
  </div>
</article>
```

图片网格 `.wx-imgs`：`n1` 单图 4/3.2、`n2` 两列、`n3` 三列、`n4` 2×2 最大 184px；全部 `aspect-ratio:1/1; object-fit:cover; border-radius:4px; cursor:zoom-in`（进 lightbox，选择器必须包含 `.wx-imgs img`）。

## 2. 数据与种子（`seed`）

```js
const KEY = 'mzc_moments_v1';   // localStorage
const ME  = '唐文阳';           // 我的名字：点赞和评论里替代「我」显示
const seed = {
  p0: { likes: ['张峻豪', '余宇涵', '邓佳鑫', '童禹坤'],
        comments: [['张峻豪', '生日快乐丞哥🎂 新的一岁继续一起冲。'], ['童禹坤', '19 岁生日快乐恩仔！天天开心。']] },
  // p1–p6 同结构……
};
```

- `state = { likes:{}, comments:{}, pat:0, cover:0, pin:true, mute:false }`，存 `localStorage[KEY]`（只存用户自己的动作，不存 seed）。
- 点赞行：`names = (myLike ? [ME] : []).concat(s.likes)`，用「，」连接；评论：seed 评论 + 用户评论（作者显示 `ME`）。
- 改 seed 不用清 localStorage；**改 `ME` 只要改这一个常量**。

### 最终版 seed（穆祉丞站）

| 帖 | 点赞（固定） | 评论 |
| --- | --- | --- |
| p0 置顶 | 张峻豪、余宇涵、邓佳鑫、童禹坤 | 张峻豪：生日快乐丞哥🎂 新的一岁继续一起冲。／童禹坤：19 岁生日快乐恩仔！天天开心。 |
| p1 | 余宇涵、童禹坤、张峻豪 | 童禹坤：冬至快乐！饺子给我留两个🥟／余宇涵：好家伙，看饿了。 |
| p2 | 张峻豪、邓佳鑫、余宇涵、童禹坤 | 邓佳鑫：这身黑西装可以啊，大场面。／张峻豪：和大前辈们的合照，排面！ |
| p3 | 邓佳鑫、张峻豪、童禹坤 | 邓佳鑫：「每一次表达都是一次重新思考」，这话说得真好。／余宇涵：青年推广大使，未来可期！ |
| p4 | 童禹坤、余宇涵、邓佳鑫、张峻豪 | 余宇涵：19 岁生日快乐！这房间布置得也太可爱了。／童禹坤：生日快乐恩仔🎂 |
| p5 | 张峻豪、邓佳鑫、余宇涵 | 张峻豪：这组森林照，电影感拉满。／邓佳鑫：「一回头就会想要留下」，写得真好。 |
| p6 | 余宇涵、童禹坤、邓佳鑫 | 童禹坤：比利时游记追更成功！白衬衫很适合你。／余宇涵：下一站游记什么时候发？蹲！ |

**名单规则（客户明确要求）**：点赞/评论里只能有「我」（显示为 ME）+ 他的真实同事张峻豪、余宇涵、邓佳鑫、童禹坤；**不能出现其他「小纸团」粉丝账号（旧版 `小纸团_橙子汽水` 等已删）、也不放猫「面团」等非真人账号**。

## 3. 交互

- `··` 按钮：开/关 `.wx-pop`（`closePops` 先全关；`document` 点击关闭；pop 内 `stopPropagation`）。
- 点赞：切 `state.likes[id]` → `save()` → `renderPost(post, true)`（`.flash` + 心形 `.pop` 动画）→ `updateStats()` → toast「♥ 已给这条朋友圈点赞 / 已取消点赞」。
- 评论：点 `💬 评论` → 显示表单并 focus；提交后 push 进 `state.comments[id]`（上限 20 条）→ 隐藏表单 → 重渲染；toast「💬 评论已发送，就排在恩仔的朋友圈下面」。
- 拍一拍：`#wxPatBtn` → `state.pat++`，6 句轮播文案（`pats`），手机 `.shake` + 文字 `.pop`。
- 换封面：`#wxCoverBtn` 循环 5 张（第 1 张为用户给的企鹅 `wx_cover.jpg`，其余 4 张舞台照）；保存 `state.cover`。
- 置顶聊天 / 消息免打扰：`#wxPin` / `#wxMute` 两个 toggle，保存状态并 toast。
- 重置：`#wxResetBtn` 清空 likes/comments/pat 并重渲染。
- 滚动提示：`#wxScroll` 下滚超 30px，`#wxScrollHint` 加 `.hide`。

### 好友熟悉度（右侧 `.bond` 卡）

- `score = 点赞数 + 评论数×3 + min(拍一拍, 5)`；`levels` 阈值：

| 分数 | 等级 | 提示 |
| --- | --- | --- |
| 0 | 刚通过好友验证 | 给恩仔的朋友圈点个赞，或留下第一条评论吧。 |
| 3 | 点赞之交 | 第一条互动已送达！再留句评论，就能升级下一档。 |
| 8 | 评论区常客 | 你已经开始在他的朋友圈里拥有姓名了。 |
| 15 | 朋友圈熟人 | 点赞、评论、拍一拍一个不落，妥妥的熟人局。 |
| 24 | 置顶级别的好友 | 满级！就算只是想象，你也是他最常出现在他朋友圈里的那个人。 |

- 统计：`#wxLikeStat`（已点赞）/ `#wxCmtStat`（我的评论）/ `#wxPatStat`（拍一拍）；进度条 `#wxBondBar` 显示距下一级百分比；`#wxBondTip` 追加「（距下一级还差 N 点互动值）」。

## 4. 好友名片（`.wx-card.friend`）与设定（穆祉丞站最终版）

- 头像：`assets/wx_avatar.jpg`（用户给的动漫少年）
- 微信名：**kkkimi**；个性签名：**Fly me to the moon**
- 备注：`穆祉丞（恩仔）· 地区：重庆 · 天蝎座`；徽章 `✓ 已互为好友`
- 来源：`局部宇宙 · 小纸团`；朋友权限：`朋友圈 · 全部可见`
- 认识恩仔：`#wxDays` 从 **2024-10-01**（TF_ING 正式出道日）起算到今天的第 N 天
- 封面：`assets/wx_cover.jpg`（用户给的企鹅，默认）+ 4 张舞台照，共 5 张
- 最近地点：用户要求写成「**北京 · 出差中**」（旧版朋友圈曾带这个地点，改版后旧帖已删；界面里若需要地点就用它）
- 拍一拍文案 6 句（含「你拍了拍穆祉丞的猫『面团』…」「橙粉色举起来！」等）
- 玩法卡 5 条 bullet：真实图文 / **点赞的都是熟人**（给恩仔点赞的只有你（唐文阳），还有他的同事张峻豪、余宇涵、邓佳鑫、童禹坤）/ 点赞评论 / 换封面 / 拍一拍 / 会记住你
- 侧栏底部 `.wx-fine`、手机下 `.wx-disclaimer` 用 `content-research.md` 里的免责声明原文
- 音乐入口：**网易云音乐** `https://music.163.com/#/artist?id=51253492`（不要 QQ 音乐）

## 5. 改这个模块时的检查点

- `shot.py --eval` 验证：7 条帖子、无 `小纸团_`、第一次点赞后 likes 文本以 `唐文阳` 开头、提交评论后最后一条评论为 `唐文阳：…`。
- 点赞/评论文本在 `renderPost` 内生成；`seed` 的 likes 不要写 `'我'`。
- 改完 `muzhicheng-universe.html` 要重新打包上传（见 `github-pages-deploy.md`）。
