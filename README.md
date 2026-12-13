# Marketing Video Skills

[English](README.en.md) · [中文使用指南](docs/usage.md) · [47 秒案例](examples/markdown-to-wechat/case-study.md) · [MIT](LICENSE)

把产品链接、代码仓库或需求文档交给 AI Agent，让它围绕一个真实任务设计宣传片。你可以先拿到逐镜脚本和演示数据，交由制作团队执行，也可以让具备取材、配音和渲染能力的 Agent 继续制作 MP4。

这套工具包含 **6 个可独立使用的技能和 2 个 Python 检查脚本**。适合能展示真实界面或工作流程的软件产品。一个 Agent 就能按需使用多个技能。

![Markdown to WeChat 宣传片的 12 个画面，依次展示公式、图表、代码、排版和复制操作](examples/markdown-to-wechat/final-contact-sheet.jpg)

在这支 47 秒的 [Markdown to WeChat 宣传片](examples/markdown-to-wechat/case-study.md)里，观众用 25 秒看完同一篇 Attention 文章中的公式、Mermaid 图表和代码，片尾有 4 秒可以扫码体验。

## 第一次使用

### 1. 安装

在准备制作视频的项目中运行 [Skills CLI](https://github.com/vercel-labs/skills)，按提示选择 Agent 和要安装的技能。完整流程建议选全部六个。

```sh
npx skills add LizabethLi/marketing-video-skills
```

也可以[下载 ZIP](https://github.com/LizabethLi/marketing-video-skills/archive/refs/heads/main.zip)，解压后把 `skills/` 下的六个子目录放进 Agent 的技能目录。要保留各目录里的 `SKILL.md`、模板、参考文件和脚本。[手动安装、免安装试用和安装检查](docs/usage.md#install)。

### 2. 先试一份策划

将下面这段话发送给 Agent。这个例子只需要文字输入，适合测试没有浏览器或视频工具的环境。

```text
使用 $marketing-video-pipeline，只做策划，不渲染。
产品是 CSV 差异检查工具，用户是数据分析师。
已知功能有按 ID 比较两张表、标记增删改、导出差异。
请做一支 20 秒、16:9 的中文短片策划。重点演示同一个 ID 的库存从 18 变到 21，
片尾邀请申请内测。生成两份可用的 CSV 样本，故意打乱行序。
目前没有产品截图和内测链接，请把待取证的操作标出来，不要编造界面或链接。
把制作简报、逐镜时间轴、素材清单、旁白、样本和执行指令写到 runs/csv-demo/。
```

完成后，打开 `runs/csv-demo/production-brief.md`，检查观众能否看懂哪条记录变了。再看 `timeline.json` 与 `asset-manifest.json`，确认镜头有对应的取材计划。

### 3. 换成自己的产品

告诉 Agent 你想做多长的视频，它会直接按这个时长安排分镜。

```text
使用 $marketing-video-pipeline，为 [产品网址或仓库] 制作 30 秒横屏宣传片。
面向 [目标用户]，重点展示 [一个有明确结果的操作]，结尾引导 [行动]。
使用中文旁白和字幕，保留真实界面语言。先验证最难的镜头，再制作全片。
交付 MP4、字幕、封面、可复用工程和质检报告到 runs/launch/。
如缺少访问权限、配音或渲染工具，请列出受影响的镜头与可交付内容。不要对外发布。
```

实际成片需要 Agent 能访问素材并执行渲染。浏览器、渲染器、语音模型、音乐和授权素材需按项目准备。公开发布前请检查个人信息、素材权限和产品声明。

## 按任务选技能

| 你想做什么 | 调用 | 主要结果 |
|---|---|---|
| 从头制作或只改指定部分 | [marketing-video-pipeline](skills/marketing-video-pipeline/SKILL.md) | 按任务选择步骤，记录版本和改动 |
| 只要脚本、分镜和可复用的演示 | [product-launch-video-director](skills/product-launch-video-director/SKILL.md) | 制作简报、时间轴、素材清单、旁白、样例数据和执行指令 |
| 拍摄真实界面并渲染 | [video-production-engineer](skills/video-production-engineer/SKILL.md) | 取材、动效、工程与视频 |
| 剪短、换语言、对齐字幕 | [video-editor-localization](skills/video-editor-localization/SKILL.md) | 新剪辑方案、配音分句、字幕与时间轴 |
| 添加配乐或调整音量 | [video-sound-designer](skills/video-sound-designer/SKILL.md) | 配乐、音效、分轨和混音 |
| 检查成片及改版影响 | [video-creative-reviewer](skills/video-creative-reviewer/SKILL.md) | 客观检测、问题时间点和复查建议 |

## 验证安装包里的示例

在仓库根目录运行下面的命令。只需要 Python 3，无需安装第三方 Python 包。只安装技能的用户可以另外下载仓库，获取 `examples/`。

```sh
python3 skills/video-creative-reviewer/scripts/validate_timeline.py \
  examples/markdown-to-wechat/timeline.json \
  --assets examples/markdown-to-wechat/asset-manifest.json
```

预期为 `pass`，47 秒、1410 帧、9 个场景、18 段旁白和 20 条字幕。这个结果只覆盖结构检查。示例包含按成片整理的[制作简报](examples/markdown-to-wechat/production-brief.md)和[时间轴](examples/markdown-to-wechat/timeline.json)，另附双语演示文章、抽帧和质检记录。仓库未附原 MP4 和完整渲染工程。

[查看成片检测命令、改片提示词和排错方法](docs/usage.md) · [交接文件规范](skills/marketing-video-pipeline/references/handoff-contract.md) · [建议的跨产品测试](tests/smoke-scenarios.md)

## 许可

本项目原创技能、脚本、模板和文档采用 [MIT 许可](LICENSE)。案例中涉及的第三方界面、商标和其他素材保留各自权利。制作自己的视频时请换用有权使用的素材。
