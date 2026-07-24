# 橙线口播配图 · Orange Line Koubo

为口播稿/视频脚本批量生产配图的 skill：纯白底、细黑墨线、唯一橙色点缀（#F97316），
原创角色"啊唐（圆框眼镜卷发 Q 版青年）"出镜。每 100-150 字配一张 16:9 横版图，图内零文字，
字幕由脚本后期精准添加。

衍生自 [orange-line-illustration](https://github.com/orange2ai/orange-line-illustration)
（橘子 Orange & Cola），保留其风格灵魂，针对口播稿场景改造：
人物从"极小"改为"中等大小、表情可见"；画幅固定 16:9；新增口播稿五步工作流。

## 目录

```
orange-line-koubo/
├── SKILL.md                  # 风格规范 + 角色设定 + 五步工作流 + Prompt 模板
├── LICENSE.md                # 原项目许可（衍生遵循）
├── assets/
│   ├── character-sheet.png   # 啊唐三视图定妆照（一致性锚）
│   └── expressions.png       # 五表情参考页
└── scripts/
    └── add_caption.py        # 字幕后期添加：python3 add_caption.py 输入.png "字幕" 输出.png
```

## 快速上手

把整篇口播稿发给 agent，说"按 orange-line-koubo 给这篇稿子配图"。
流程会自动走：S1 分段（100-150 字/段）→ S2 隐喻设计（✋1 大纲给你确认）→
S3 并行抽卡 → S4 程序加字 → S5 验收交付（✋2 摆带字幕候选，你一次完成挑+验+提修改）。
