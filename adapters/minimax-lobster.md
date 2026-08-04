# MiniMax Adapter for 龙虾

本文件是 `orange-line-koubo` 在龙虾中调用 MiniMax 生图模型的适配层。

- 主 skill 定义“要什么”和“怎样验收”。
- 本 adapter 定义“龙虾 / MiniMax 怎样执行”。
- 不得把龙虾的模型限制伪装成主 skill 的达标结果。

## 0. 开始前硬检查

在发起任何生成前，逐项检查。任一项失败，停止生成并说明原因。

- [ ] `assets/character-sheet.png` 存在，且是啊唐的可用角色定妆图。
- [ ] 龙虾支持将该文件作为**参考图**随本次 MiniMax 请求一同提交。
- [ ] 已确认本次模型能输出的实际尺寸；不能输出 2048×1152 时，记录为 `1280×720（720p）`，绝不写“2K”。
- [ ] 已有经 ✋1 确认的配图大纲。
- [ ] 已指定一个段号、一个场景和一句不超过 12 字的后期字幕；字幕不进入生图 prompt。

没有角色参考图时，禁止仅凭文字生成并声称“啊唐一致”。

## 1. 龙虾请求字段映射

在龙虾的 MiniMax 生图界面或工作流中，按以下含义设置。字段名称因龙虾版本可能不同，以实际界面为准。

| 主 skill 需要 | 龙虾 / MiniMax 中应设置 | 规则 |
|---|---|---|
| 模型 | MiniMax 当前可用的 image 模型 | 在生成清单记录模型全名与版本 |
| 画幅 | `16:9` | 不接受接近但非 16:9 的画布 |
| 分辨率 | 优先 `2048×1152`；没有则选可用最高 16:9 | 实际保存后复核像素，不信 UI 标签 |
| 角色一致性 | `character-sheet.png` 作为 reference image / image reference | 每个段图都重复传；有参考权重则优先 0.8~1.0 |
| 批量 | 一次只生成一个场景的一张候选 | 先过 S3 硬验收，再决定是否继续重抽 |
| 随机种子 | 可锁则记录 seed；不能锁则标注“不支持” | 同段重抽时不要把 seed 当作一致性替代品 |
| 负面提示 | 有独立字段则放入第 3 节的 NEGATIVE；没有则附到正向 prompt 末尾 | 负面提示不替代逐图验收 |

## 2. MiniMax Prompt 组装模板

MiniMax 对“一个明确动作 + 清晰空间方位 + 少量硬约束”的执行通常比长篇修辞稳定。保持下方五段结构，`[变量]` 由已确认的大纲填写。

```text
[STYLE LOCK]
Minimalist editorial illustration, pure white #FFFFFF background, thin clean black ink lines, no paper texture, no beige background, no watercolor, no gray shading, no gradients. Only one accent color: warm orange #F97316. The orange color appears only on [唯一橙色元素], representing [唯一含义].

[CHARACTER LOCK]
Use the attached character reference image for Ah Tang. a chibi young man with a huge round head taking up about two thirds of his total body height and a tiny bean-shaped body; round thin-framed glasses; fluffy wavy short black hair drawn as a solid ink block with a few loose curls on top; wearing a simple crew-neck sweater over a collared shirt with small collar tips visible at the neckline; simple stubby arms with no finger detail and very short legs. [表情英文描述].

[ONE ACTION SCENE]
[谁] is [明确动作] toward [核心物 / 配角] in [位置关系]. [核心物 / 配角] is [回应动作]. The visual cause and effect is: [一句英文因果]. Ah Tang must be actively doing the action, not standing nearby. [配角外观；明确 NOT round glasses].

[COMPOSITION]
16:9 horizontal wide shot. Ah Tang is about one fifth to one sixth of frame height, facial expression readable. The environment or core object carries the metaphor. Keep about 50 to 60 percent empty white negative space. Keep the lower-left quadrant completely empty: no character, object, line, or decoration. Put all scene elements above or to the right of that area.

[NEGATIVE]
No text, letters, Chinese characters, numbers, punctuation, question marks, labels, captions, speech bubbles, arrows, logos, watermarks. No second Ah Tang. No orange hair, orange clothes, orange skin, or unrelated orange decoration. No large black filled objects except Ah Tang's hair. No gray fill, cast shadows, painterly texture, 3D render, flat vector icon style.
```

### 填写示例：情绪像水管泄露

```text
[ONE ACTION SCENE]
Ah Tang is pressing both hands against a small cracked pipe at the upper-right. A thin stream leaks from the crack and curls toward him; he looks shocked with raised eyebrows. The leak is the only orange element. The visual cause and effect is: pressure escapes through a crack even when it is not spoken aloud.
```

这个例子里，橙色只属于“泄漏”，不能同时给舌头、脸红、衣服或字幕装饰。

## 3. MiniMax 专属重抽规则

每张候选先按主 skill 的 S3 硬验收表登记。只有以下情况才重抽：

1. 啊唐角色锚点缺失，或未携带参考图。
2. 出现米白底、灰阴影、水彩、渐变、大面积灰/黑填色。
3. 橙色出现第二种意义，或被染到人物身上。
4. 不看字幕无法判断人物动作与因果。
5. 人物过大、左下字幕区被占用、画幅或尺寸不符。
6. 出现任意图内文字、符号、伪文字。

同一隐喻最多重抽 3 次。三次失败后改隐喻，不继续消耗积分。

## 4. 生成记录模板

每一张图同目录保存一份清单（Markdown 或表格均可）：

| 段号 | 文件 | MiniMax 模型 | 参考图已传 | 实际像素 | seed | 角色锚点 | 风格纯度 | 橙色单义 | 秒懂 | 左下安全区 | 结论 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 3 | `seg3_a.png` | `[model]` | 是 | `1280×720` | `[seed/不支持]` | 通过 | 通过 | 通过 | 通过 | 通过 | 候选 |

不得把 `1280×720` 写成 2K。若龙虾没有参数或日志可记录，就在清单明确填“平台未提供”。

## 5. 最终选择模板

将通过硬验收的候选并排后，按这个顺序做决定：

1. 不看字幕，谁最先让人读懂“人物动作 + 因果”？
2. 谁的橙色只代表一个核心意义？
3. 谁的啊唐最像角色定妆图，且配角没有变成第二个啊唐？
4. 谁的左下安全区最干净、环境最能承担隐喻？
5. 上述都通过，才比较画面是否更有趣、更克制。

“更漂亮但读不懂”不是可选项。两张都读不懂，返回 S2 重设计。

## 6. 不得伪造的能力声明

- 未传入角色参考图：不得称“角色一致性已验证”。
- 最终文件非 2048×1152：不得称“2K”。
- 龙虾不支持负面提示、seed、2K 或参考图权重：记录“平台不支持”，不要臆造参数名。
- 图片没有通过硬验收：不得因用户尚未看到而放进 `final/`。
