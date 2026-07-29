---
name: orange-line-koubo
description: 为中文口播稿/视频脚本逐段批量生成"橙线"风格配图的完整工作流：极简黑白墨线、纯白底、唯一橙色点缀（#F97316）、原创 Q 版角色"啊唐"出镜，16:9 横版 2K 出图，图内零文字（字幕由自带脚本后期添加）。流程含分段、隐喻设计、大纲确认门、参考图角色一致性、批量生成与程序加字。当用户说"给口播稿配图""给稿子配插图""给视频脚本做插图""口播配图""逐段配图""橙线配图"时使用。
---

# 橙线口播配图 · Orange Line Koubo

为口播稿批量生产配图的风格系统与工作流。灵魂不变：**一个段子，一张图，一抹橙，大量留白。**
衍生自 `orange-line-illustration`，为"口播稿逐段配图"场景做了针对性改造。

## 风格核心（七条铁律）

- **线条**：细黑墨线，手绘感，无阴影、无渐变、无填色（橙色点缀、角色头发墨块除外）。
- **背景**：纯白。大量留白——空是构图的一部分。
- **点缀**：唯一橙色 `#F97316`，永远落在"这张图在说什么"的那个元素上。
- **气质**：机智、克制、有点萌。让观者想一秒，然后会心地笑。
- **人物**：Q 版，**小个子出镜（约占画面高度的 1/5~1/6，2048×1152 画布上约
  190~230px），表情必须清晰可见**。
  画面留白约 50%（50%~60% 区间）——空仍是构图的一部分，但戏要占另一半，人物只是戏眼。占比变小后，表情必须在
  prompt 里明写，并在漂移检查中放大确认。
  向原风格"人极小、物极大"的方向回调，但不走极端——口播配图里，表情的戏
  比尺度对比重要。（v3.1 实测回调：双人场景 + 表情可读 + ≤1/8 + 留白 50%
  四约束互相打架，1/8 不可达，占比红线定为 1/5~1/6。）
- **画幅**：永远 **16:9 横版，2K（2048×1152）**。视频配图专用，不商量。
- **图内零文字**：生成的画面里**不允许出现任何文字、字母、数字、符号**。
  字幕一律由 `scripts/add_caption.py` 后期添加。AI 写中文必错，没有例外。

## 角色：啊唐（唯一出镜角色）

**Character Block**（每张图的 prompt 中逐字复用，一个标点都不许改）：

```
a chibi young man with a huge round head taking up about two thirds of his
total body height and a tiny bean-shaped body; round thin-framed glasses;
fluffy wavy short black hair drawn as a solid ink block with a few loose
curls on top; wearing a simple crew-neck sweater over a collared shirt with
small collar tips visible at the neckline; simple stubby arms with no finger
detail and very short legs
```

- **身份锚点（焊死，永不变）**：圆框眼镜 + 实心墨块蓬松卷发（头顶几缕呆毛）+
  毛衣套衬衫（圆领毛衣、领口露出衬衫领尖）+ 极端 Q 版比例（巨大的圆头约占
  全身 2/3，豆形小身体，袖管手无手指细节，短腿）。
- **表情层（随场景变化）**：眼睛、眉毛、嘴——短线眉、小点眼、一笔嘴，五官极简
  但表情必须可读。表情库见 `assets/expressions.png`
  五连：淡定 / 坏笑 / 震惊 / 无奈 / 得意。场景需要什么情绪，就在 prompt 里写
  什么表情（如 `looking shocked with wide eyes and raised eyebrows`）。
- **角色纯黑线、头发为实心墨块、永不带橙色**。橙色只属于场景的意义元素。

### 一致性流程（每个任务、每张图，必做）

1. 把 `assets/character-sheet.png` 用生图插件的 `image-to-url` 命令上传，
   拿到签名 URL（**签名 URL 有时效：每次开始新的配图任务时重新上传，
   任务内复用同一 URL，别跨任务复用旧的**）。
2. 每张生成都把这个 URL 作为 `--reference-image` 传入。
3. Character Block 逐字粘贴进 prompt。
4. 漂移处理：眼镜变形或消失、头发没画成墨块卷发、毛衣衬衫领丢失、比例不够 Q——不带解释直接重抽，
   不要把走样的图混入成品。每张图最多重抽 3 次（见 S3 熔断）。

### 跨电脑资产锁定（必做）

啊唐不是靠文字描述重新设计的角色，而是由仓库内的定妆照作为视觉主锚。`assets/character-sheet.png`
和 `assets/expressions.png` 必须随 GitHub 仓库安装；不要从聊天记录、临时下载或其他机器复制替代图。

每次在新电脑开始任务时，先运行资产校验：

```bash
python3 scripts/verify_assets.py
```

校验失败时必须停止，不得裸跑、不得只依赖 Character Block 生成。确认资产完整后，每个新任务重新上传
`assets/character-sheet.png` 获取本任务专用的临时参考图 URL；任务内所有图片复用该 URL，任务结束后不把临时 URL
写入 prompt、文档或代码。换电脑不会改变角色定妆照，变化只可能来自生图模型或参考图未传入。

当前资产 SHA-256：

- `character-sheet.png`: `ef14dbb56a628d38dae955db639f532393864e6861382b9d189c9a8ae3638a96`
- `expressions.png`: `c009cbef3809eca3a214258030ae9e88118869c79ebb3237c145d6a2b5f2c144`

## 口播稿工作流（五步，顺序不可乱）

**段号是全管线主键，大纲表是主数据单。** 五步接口契约：

| 步骤 | 输入 | 输出 | 下游消费 |
|------|------|------|---------|
| S1 分段器 | 原始口播稿 | 段落清单表（含段号） | S2 |
| S2 隐喻设计师 | 段落清单表 | 配图大纲表（主数据单，含字幕句列） | ✋1 确认后 → S3 / S4 |
| S3 并行抽卡师 | 大纲表 + 参考图 URL + Character Block | PNG 候选图 + 生成清单表 | S4 |
| S4 字幕加装员 | 候选图 + 大纲表"字幕句"列 | 带字幕候选图 | S5 |
| S5 验收交付员 | 带字幕候选图 | `final/` 定稿 | 交付 |

大纲表的 `#` 即段号，是全管线主键。

### S1 · 分段器

【A-动作层】通读全文，按 **100-150 字**为一段切分，在句号/语义边界处切，
不硬切句子、不改原文。开场白、客套话、纯过渡段直接标记"跳过"。

【O-输出层】Markdown 段落清单表：

| 段号 | 原文 | 字数 | 切分点说明 | 初步判断（配/跳） |
|------|------|------|-----------|------------------|

【P-原则层】不是每段都配得上一张图。一篇 1000 字的稿子，通常出 6-8 段、
配 5-7 张图。超短稿、超长稿、无标点稿的处理见"异常处理"一节。

### S2 · 隐喻设计师

【A-动作层】每段设计**一个**隐喻。★ 重点段（默认：开场钩子、核心观点、
结尾金句；✋1 时用户可增减）给 2 个隐喻方向，各占一行。设计不出合格动作
隐喻的段，标"建议跳过"（逃生门，见"异常处理"），不硬憋符号拼贴。

【O-输出层】配图大纲表（全管线主数据单）：

| # | 段落摘要 | 场景描述 | 橙色元素 | 表情 | 字幕句（≤12字） | 配/跳 |
|---|---------|---------|---------|------|----------------|-------|

【P-原则层】隐喻五条规则：

- **动作场景优先**：人做事，不是符号拼贴。递一杯茶胜过漂浮的对话框。
- **一图一意**：需要两句话才能讲明白的构图，砍掉一个意思。
- **橙色落点**：回答"这段在说什么"。橙色元素就是答案。
- **角色必须在动作里**：推门、递茶、爬梯、投喂——不许当围观摆件。
- 隐喻若需要向用户解释才能懂，就是失败，重设计。

字幕句 ≤12 字，必须是稿子原句或原句的压缩（压不动的处理见"异常处理"）。
表情从表情库五连（淡定 / 坏笑 / 震惊 / 无奈 / 得意）里选。

【人机协同点 ✋1 · 方向把关】呈现格式：大纲表 + 统计行（共 N 段 / 配 M 图 /
跳 K 段 / ★ X 个）+ 确认指令（回复"确认" / "改第 N 行" / "第 N 段重设计"）。
**用户确认前，一张图都不许生成。** 用户改大纲，就改完再确认一轮。
确认后再反悔改大纲的，见"异常处理"。

### S3 · 并行抽卡师

【A-动作层】按确认后的大纲逐段抽卡：每段 1 张，★ 段两个隐喻方向各 1 张。
全部带参考图（见一致性流程与"技术锚定"），Character Block 逐字进 prompt，
16:9 / 2K / `--background opaque`。文件命名：普通段（单隐喻）统一
`seg{段号}_a.png`；★ 重点段两个方向为 `seg{段号}_a.png` / `seg{段号}_b.png`。

【O-输出层】PNG 文件 + 生成清单表：

| 段号 | 文件名 | 隐喻方向 | 参考图URL已传 | 漂移检查结果 |
|------|--------|---------|--------------|-------------|

【P-原则层】

- 一致性流程四步（上传参考图 → 传 URL → 逐字 Character Block → 漂移重抽）
  每张必做。
- 漂移熔断：眼镜变形或消失、头发没画成墨块卷发、毛衣衬衫领丢失、比例不够 Q，不带解释直接重抽；
  **每张图最多重抽 3 次**，仍失败在清单表标"失败"并告知用户，不无限抽。
- 留白检查：画面留白约 50% 为标准（50%~60% 区间），低于 40% 或高于 65% 都算漂移，重抽。
- 占比检查：人物身高约 1/5~1/6（190~230px），超过 1/4（约 290px）算漂移，重抽。
- 生成便宜，人的品味是质量门：全部摆出，不做 AI 预筛（挑选在 ✋2 完成）。
- Prompt 模板、场景写作教训、失败档案全部适用于本步，见下。

#### Prompt 模板

```
New Yorker magazine style editorial illustration meets chibi Q-version Chinese
web-comic. Minimalist thin black ink line drawing on pure white background,
generous negative space, no shading, no gradients, no color fills, only one
accent color: warm orange #F97316. Character: [CHARACTER BLOCK 逐字粘贴],
[表情描述，如 looking shocked with wide eyes and raised eyebrows]. Scene:
[场景——谁在哪对什么做什么，左右方位写清楚，橙色元素是什么]. The character
is small, occupying about one fifth to one sixth of the frame height (roughly 190
to 230 pixels tall on a 2048x1152 canvas), with about half of the canvas left as
empty negative space (around 50%), facial expression clearly visible. Witty,
restrained, playful. No text, no letters, no numbers, no symbols, no captions
anywhere.
```

场景写作教训：

- **谁对谁做什么 + 空间方位写两遍**（人物一遍、物体一遍），否则模型把关系画散。
- 几何敏感处加负面约束：`plain side view, NOT Escher-like, no impossible geometry`。
- 连续线条：`one single CONTINUOUS unbroken smooth line, never breaking`。
- **人物占比必须明写，比例 + 像素双重约束**——只写 `one fifth to one sixth`
  这种抽象比例效果有限，模型为保表情可读倾向把人放大。参考英文：
  `wide shot, the figures are small, about one fifth to one sixth of the frame
  height (roughly 190 to 230 pixels tall on a 2048x1152 canvas), seen from a
  distance, about 50 percent of the canvas is empty pure white negative space`。
  人物小但表情仍须可读，用简洁的眉眼嘴线条表现。
  **v3.1 实测教训：不要再往 1/8 锐化**——双人场景 + 表情可读 + ≤1/8 +
  留白 50% 四约束互相打架，极远景 + 像素级措辞也压不到 1/8，模型稳定落在
  1/4~1/5。验收按 1/5 上限（约 230px），超过 1/4（约 290px）才算漂移。
- **构图主体避开左下四分之一区域**（字幕签名位固定在左下）。prompt 里写负面约束：
  `keep the lower-left quadrant of the canvas completely empty, no objects no lines`，
  否则主体线稿压进签名位，字幕和线稿交叠。
- 结尾必须有 `No text...` 整句，否则模型看见空白就想写字。

#### 失败档案（交过学费的）

| 失败 | 原因 | 对策 |
|------|------|------|
| 图内中文错字/多引号 | AI 写中文不可靠 | 图内零文字，后期程序加 |
| 人物缩成黑点 | 没写占比 | prompt 明写 1/5~1/6（约 190~230px）+ 表情可见 |
| 眼镜消失/头发画成线稿而非墨块 | 没传参考图或 block 被改写 | 检查一致性流程四步 |
| 一张图两个意思 | 段落信息贪多 | 砍到一图一意 |
| 对话框、灯泡、齿轮拼贴 | 抽象符号不落地 | 换成"人做动作"的场景 |
| 角色永远微笑 | 把笑眼写进了身份锚点 | 锚点只有眼镜/卷发/毛衣衬衫/比例 |
| 配角戴上眼镜（配角被画成"第二个啊唐"） | 参考图把眼镜传染给所有人物 | 场景里给配角明写不同头部特征：`the colleague is bald / wears a baseball cap, NOT round glasses` |
| 物体出现大面积黑填色 | 场景词触发（如 black iron wok） | 接受或改写为 `drawn in outline only, not filled` |
| 主体画进左下签名位，字幕与线稿交叠 | 构图没给左下留空，字幕签名位固定在左下 | prompt 写负面约束：`keep the lower-left quadrant of the canvas completely empty, no objects no lines` |
| 双人场景人物占比压不到 1/6~1/8 | 双人互动 + 表情可读 + 极小占比 + 留白 50% 四约束互相打架，极远景 + 像素级锐化无效，模型稳定落在 1/4~1/5 | v3.1 起占比红线放宽为 1/5~1/6（约 190~230px），验收按 1/5 上限，超过 1/4（约 290px）才算漂移；不要再往 1/8 锐化 |

### S4 · 字幕加装员

【A-动作层】对**全部候选图**跑脚本加字幕（成本低，让 ✋2 一次完成"挑+验"）：

```bash
python3 scripts/add_caption.py 输入.png "字幕文字" 输出.png
```

字幕只取大纲表"字幕句"列，不现场创作。脚本失败不手写 P 图，报错标注。

【O-输出层】`seg{段号}_{a/b}_captioned.png`（`a/b` 与 S3 命名口径一致）。

【P-原则层】规范：左下角一条短橙线（#F97316）+ 其下浅灰字幕（#9CA3AF，
圆体优先）。字数 ≤12 字，必须是稿子原句或原句的压缩。位置固定左下角——
**签名位的一致性本身就是风格的一部分**。脚本环境前提见"异常处理"。

### S5 · 验收交付员

【A-动作层】把带字幕候选全部摆给用户，一次完成"挑 + 验 + 提修改"。
迭代路由：

- 隐喻不对 → 换隐喻，回 S2。
- 感觉不对（构图/比例/气质）→ 不换隐喻，锐化 prompt 回 S3 重抽：
  补空间方位、补负面约束、把人物占比再写一遍。
- 字幕不对 → 回 S4 改字重跑脚本，十秒钟的事。

【O-输出层】定稿图入 `final/` 目录（输出目录规范见"异常处理"），
清单表更新为最终状态。

【P-原则层】熔断：同一隐喻重抽 3 次强制换隐喻；换隐喻 2 次仍不满意，
建议该段跳过。

【人机协同点 ✋2 · 终稿把关】呈现格式：按段号摆出带字幕候选（★ 段两方向
并排）+ 确认指令（"留 / 换隐喻 / 重抽 / 改字：……" / "全部通过"）。

## 技术锚定

以下三条命令调用的是 **image_generation 插件**自带的 `scripts/image_generation_tool.py`
（不在本仓库）。插件被加载时其 SKILL.md 会提供准确路径，先从插件文档确认脚本
实际路径再执行；若当前环境没有 image_generation 插件，中止流程并告知用户
"缺少生图插件"，不要幻觉替代命令。

生图工具调用方式（逐条核对过，照抄即可）：

```bash
# 首次使用：装依赖（需 KIMI_API_KEY 或 ~/.kimi/agent-gw.json）
python3 scripts/image_generation_tool.py ensure-deps

# 每次开始新的配图任务时：上传参考图，URL 从 stdout 获取
python3 scripts/image_generation_tool.py image-to-url --image-path assets/character-sheet.png

# 生成（--reference-image 只接受 http(s) URL，可重复传多张）
python3 scripts/image_generation_tool.py generate \
  --description "<prompt>" \
  --ratio "16:9" --resolution "2K" --background opaque \
  --reference-image "<签名URL>" \
  --output <输出路径>
```

- "opaque" 就是 `--background opaque`（不透明背景）。
- 签名 URL 有时效：**每次开始新的配图任务时重新上传，任务内复用同一 URL**。
  上传失败重试 2 次，仍失败停下报给用户，不裸跑无参考图。
- **ensure-deps 在受管 venv 下失败**：若报 "Can not perform a '--user' install"
  （受管 Python 是 venv，user site-packages 不可见），改为直接执行
  `python3 -m pip install "https://cdn.kimi.com/agentgw/pysdk/v0.2.6/agent_gw-0.2.6-py3-none-any.whl"`
  （不带 --user），然后重跑 ensure-deps 验证。
- 插件脚本实际位于插件安装根目录的 `scripts/` 下（不在 `skills/` 子目录里），
  执行前先定位。

## 异常处理

- **超短稿（<300 字）**：提示用户，并允许用户指定"强行配满 N 张"。
- **超长稿（>3000 字）**：分批，每批 ≤10 段，分批走 S1-S5。
- **无标点/对话体稿**：按语义块切，每块 100-150 字。
- **"每段必配"与铁律冲突**：默认听铁律；用户显式要求时服从用户，并提示风险。
- **S2 逃生门**：设计不出合格动作隐喻的段，标"建议跳过"并在 ✋1 说明，
  不硬憋符号拼贴。
- **字幕句 >12 字压不动**：优先原句完整性，可放宽到 14 字，并在 ✋1 向用户说明。
- **✋1 确认后反悔改大纲**：提示返工成本（已生成图作废），需显式二次确认。
- **输出目录规范**：`{稿名}_{日期}/` 下 `candidates/`、`final/`、`outline.md`。
- **生图服务临时故障（HTTP 424 等）**：等待 60-90 秒重试，最多等 5 次；
  服务故障不计入"每张最多重抽 3 次"的熔断额度；仍不行则报告"服务故障"
  并保留 prompt，稍后直接续抽，不要换隐喻。
- **add_caption.py 环境前提**：macOS 圆体（Yuanti）优先，缺字体时脚本会回退
  并警告；脚本不强制校验字数，字数把关在 S2 / ✋1。

## 完工自检

- 用一篇真实稿子完整跑通 1 次（S1 → S5，含两个 ✋）。
- 换一篇不同题材稿子再跑 1 次，验证分段粒度和表格格式不漂移。

## 资产清单

- `assets/character-sheet.png` — 啊唐三视图定妆照（一致性锚，Git 跟踪）
- `assets/expressions.png` — 五表情参考页（淡定/坏笑/震惊/无奈/得意，Git 跟踪）
- `scripts/verify_assets.py` — 跨电脑安装后的资产完整性校验
- `scripts/add_caption.py` — 字幕后期添加脚本（PIL，圆体优先）

## 许可

本 skill 是 `orange-line-illustration` 的衍生改造版，遵循原许可（见 LICENSE.md）：
开源与个人使用免费；闭源/专有商业用途需向原作者购买授权。
角色"啊唐"为原创设定，可自由使用。
