# Markdown to WeChat · 制作简报

本示例按 47 秒成片整理。分镜见[案例](case-study.md)，帧号对应[时间轴](timeline.json)。

## 观众与目标

写论文解读和工程笔记的研究者、工程师经常需要在同一篇文章里排公式、画流程图、贴代码。用一篇 Attention 教程展示 [Markdown to WeChat](https://lizabethli.github.io/markdown-to-wechat-converter/) 如何处理这三类内容，邀请观众扫码打开工具试用。

## 画面和声音

- 横屏 16:9，1920 × 1080，30 fps，共 1410 帧。采用 H.264 视频与 AAC 立体声音频。
- 用深紫色背景衬托浅色文章卡片。先让观众看到排版结果，再把源码和预览放在一起。保持产品自身的字体、颜色和界面语言。
- 使用[英文旁白](narration.md)和[英文字幕](captions.en.srt)。开场三个词跟随结果特写依次出现。朗读产品名时降低音乐音量，确保名称听得清。

## 演示输入与取材

1. 在[产品](https://github.com/LizabethLi/markdown-to-wechat-converter)中载入[中文样稿](demo/demo.zh.md)。案例使用的产品版本是 `ac2393a`，完整提交号见[素材清单](asset-manifest.json)。
2. 核对 Attention 公式中的转置和分母、Mermaid 图中的箭头方向，以及 Python 函数的缩进。等公式、图表和高亮全部渲染完成后取材。
3. 切换模板和颜色，载入[英文样稿](demo/demo.en.md)。两种语言使用相同的公式、图表和代码。
4. 预览文章并点击复制。核对复制成功提示和剪贴板内容。其他渠道只展示产品内的预览。

## 逐镜验收

帧区间包含起始帧，不含结束帧。素材编号可在[素材清单](asset-manifest.json)中查找。

| 镜头 | 帧区间 | 主要素材 | 检查重点 |
|---|---|---|---|
| hook | [0, 90) | `formula`、`diagram`、`code` | 三个画面分别与三个英文单词同步。 |
| reveal | [90, 210) | `ui-full` | 编辑区和预览区可辨，产品名完整。 |
| math | [210, 540) | `formula`、`article` | 分式上下标、对齐等式与矩阵边界清晰。 |
| diagrams | [540, 780) | `diagram`、`article` | 计算图和工作流的节点、连线与源码一致。 |
| code | [780, 960) | `code` | 函数缩进和语法高亮可辨。 |
| style | [960, 1110) | `templates`、`english` | 颜色变化清楚，英文样稿中的技术内容保持一致。 |
| copy | [1110, 1200) | `copied` | 能看清产品内的复制成功提示。 |
| channels | [1200, 1290) | `channel-previews` | 三个预览对应各自的平台。 |
| end | [1290, 1410) | `cta` | 网址和二维码静止显示 4 秒，扫码指向产品页面。 |
