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
├── adapters/
│   ├── minimax-lobster.md    # 龙虾 + MiniMax 适配层
│   └── 龙虾接入说明.md       # 安装与使用说明
├── assets/
│   ├── character-sheet.png   # 啊唐三视图定妆照（一致性锚）
│   └── expressions.png       # 五表情参考页
└── scripts/
    ├── verify_assets.py      # 校验啊唐角色资产是否完整、未被改动
    └── add_caption.py        # 字幕后期添加：python3 add_caption.py 输入.png "字幕" 输出.png
```

## 快速上手

安装或克隆到新电脑后，先确认角色资产没有被安装器漏掉：

```bash
python3 scripts/verify_assets.py
```

校验通过后，把 `assets/character-sheet.png` 上传给当前生图工具作为参考图，再把整篇口播稿发给 agent，
说“按 orange-line-koubo 给这篇稿子配图”。每个新任务都要重新上传定妆照；任务内所有图片使用同一个参考图 URL。

流程会自动走：S1 分段（100-150 字/段）→ S2 隐喻设计（✋1 大纲给你确认）→
S3 并行抽卡 → S4 程序加字 → S5 验收交付（✋2 摆带字幕候选，你一次完成挑+验+提修改）。

如果校验失败，说明安装包不完整或资产被改动。先重新从 GitHub 安装/克隆完整仓库，不要只用 Character Block
裸跑，否则啊唐会被重新绘制，角色一致性无法保证。

使用龙虾中的 MiniMax 时，先阅读 [`adapters/龙虾接入说明.md`](adapters/龙虾接入说明.md)；
MiniMax 专属提示词、参数映射、重抽与选图记录规则见 [`adapters/minimax-lobster.md`](adapters/minimax-lobster.md)。
