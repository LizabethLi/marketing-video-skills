# Markdown to WeChat — Product Launch Video

> 制作脚本 v1.0 | 2026-12-12 | 交付对象：Coding Agent / Video Agent
>
> 本文件为可直接执行的制作 brief，包含创意、时间轴、旁白、屏幕文案、真实产品取材指令、演示 Markdown 与验收标准。请按此制作视频，而非再输出一份策划案。

## 1. Creative brief

**视频目标：** 让 researchers、engineers 和技术内容创作者看完后，立即理解这个工具为什么适合自己，并愿意打开网页体验。

**主推功能：** Markdown to WeChat（Markdown 转微信公众号排版）。它是 Markdown Publishing Toolkit 的核心渠道，本片不以多渠道发布作为主线。

**目标受众：** 写论文解读、技术博客、研究笔记、算法与工程实践的 researchers / engineers，以及经常使用 Markdown 的科技内容创作者。

**核心洞察：** 数学公式、图表和代码，是技术创作者表达思想的语言。它们应该自然地出现在分享出来的文章里。

**核心信息（按优先级）：**

1. 数学公式渲染：重点展示行内公式、独立公式、复杂 LaTeX 公式。这是最大卖点，分配最长的单功能镜头。
2. Mermaid 图表渲染：展示技术流程、模型计算图、系统工作流如何由文本转为图表。
3. 代码渲染：突出语法高亮和代码块的清晰呈现。
4. 个性化：不同模板、自定义 branding 颜色、中文及英文内容输出；英文界面仅在实际产品中验证后展示。
5. 其他渠道：结尾简短展示 Substack、LinkedIn、X 的适配输出，不展开功能细节。

**主标题：** Markdown to WeChat

**核心品牌文案：** Built for Technical Writing.

**功能记忆点：** Math. Diagrams. Code. All in Markdown.

**品牌收尾：** Made for Researchers & Engineers.

**产品与代码地址：**
- 在线工具：https://lizabethli.github.io/markdown-to-wechat-converter/
- GitHub：https://github.com/LizabethLi/markdown-to-wechat-converter
- 核对产品定义：仓库 README、在线工具、各渠道发布指南。产品总名称为 Markdown Publishing Toolkit，Markdown to WeChat 为本片主推场景。

## 2. 输出规格与制作风格

| 项目 | 默认要求 |
|---|---|
| 成片长度 | 75 秒（可根据真实配音微调 ±2 秒，不删减三大卖点） |
| 主画幅 | 1920 × 1080，16:9，30 fps，共 2250 帧（按 75 秒） |
| 配音 | 中文，自然、清晰、理性、略带热情；像技术创作者介绍自己的工具，而非商业广告播音腔 |
| 屏幕文字 | 主要为简短英文 feature title，中文字幕同步完整旁白；保留真实产品界面原语言 |
| 视觉气质 | 极简、现代 SaaS / 开发者产品发布片；真实 UI + 程序化 motion graphics |
| 画面主体 | 浅色真实产品界面；深色中性背景作衬托，紫色作品牌点缀 |
| 导出 | H.264 MP4（AAC 音频）；独立 SRT；可重渲染的源工程与取材资产 |

### Design system

- 背景建议：`#11151D` / `#171B24`；品牌点缀 `#7E3AF2`（对应产品现有经典紫色）；深色底正文 `#F5F5F7`，次要文字 `#AAB2C1`。产品内原有配色不要人为覆盖。
- 字体：英文使用 Inter 或系统无衬线；中文优先 Noto Sans SC / 系统中文无衬线；代码使用等宽字体。确认本地存在及合法使用，不依赖渲染时联网下载。
- 使用干净的浏览器窗口构图、微弱阴影、轻微圆角和留白。不要堆叠玻璃拟态、粒子、3D 旋转或夸张光效。
- 常规镜头以 0.3–0.6 秒 ease-out 推近/淡入为主；数学、Mermaid、代码可用局部裁剪、对齐变换和遮罩揭示。动效属于视频层，不得冒充产品内建动画。
- 在 1080p 中，功能主标题建议 64–82 px，中文字幕 38–44 px；安全区左右至少 100 px、底部至少 85 px。实际产品小字须通过局部放大达到可读程度。
- 音乐建议轻电子、无歌词、有节奏但不压人声；在三种渲染完成时使用轻微 click / snap 音效。音乐素材须可合法用于宣传，避免使用未经授权的商用歌曲。

## 3. Timeline / Storyboard（执行主表）

时间区间左闭右开，帧号 = 秒 × 30。配音、字幕、画面统一从同一份 timeline 驱动。每一镜的文字为建议最终显示文案；品牌文案不需要额外逐句朗读。

| Scene | 时间 / 帧 | 中文旁白（逐镜） | 屏幕主文案 | 真实取材与程序化画面指令 |
|---|---|---|---|---|
| 01 — Hook | 00:00–00:05 / 0–149 | 写论文解读、技术博客，你是不是也经常要处理这些？ | Math. Diagrams. Code. | 0–1.5s：真实渲染后的 Attention 公式居中，略推近；1.5–3s：Mermaid 计算流程图；3–4.5s：高亮 Python 代码；4.5–5s：三块画面并排收拢。先展示漂亮的结果，第一秒即有视觉吸引力；不放片头 Logo。 |
| 02 — Pain & Reveal | 00:05–00:12 / 150–359 | 写在 Markdown 里很自然，发到公众号却要重新处理。现在，试试 Markdown to WeChat。 | Markdown to WeChat / Built for Technical Writing. | 5–8s：短暂出现公式 LaTeX 源码、Mermaid 文本、普通代码，构成待排版原稿，不虚构竞品或错误弹窗；8–9s：产品名淡入；9–12s：真实页面展开，选 WeChat，在左侧粘贴 demo，右侧出现文章预览。 |
| 03 — Math | 00:12–00:27 / 360–809 | 先看数学公式。行内公式、复杂的 LaTeX 表达、分式和矩阵，直接用熟悉的 Markdown 写法，就能得到清晰的渲染效果。 | 01 / Math, beautifully rendered. | 12–15s：放大左侧行内 `$d_k$` 与右侧正文；15–20s：框出 Attention LaTeX 源码，平滑移向右侧真实公式预览，公式保持正确比例；20–24s：展示 2×2 矩阵和多行公式；24–27s：展示公式嵌入完整文章的自然排版。每种公式至少有 1.5 秒清晰停留，复杂公式不少于 2 秒。 |
| 04 — Mermaid | 00:27–00:40 / 810–1199 | 用 Mermaid 写模型结构、算法流程或 Agent 工作流。几行文本，就能把复杂的技术逻辑变成直观的图表。 | 02 / Turn logic into visuals. | 27–30s：突出 `flowchart TD` 源码；30–34s：通过遮罩逐步揭示真实渲染图的节点及连线；34–38s：切换同一 demo 中 Agent 工作流的真实图；38–40s：退回文章上下文。不要重画节点导致技术逻辑与原图不一致。 |
| 05 — Code | 00:40–00:50 / 1200–1499 | 分享算法实现和工程实践时，代码也能保留清晰的结构与语法高亮。 | 03 / Code, with clarity. | 40–43s：展示 Markdown 的 Python fenced code；43–47s：转场到真实代码预览，突出关键字、函数名、缩进；47–50s：局部放大 return 行，再回到完整技术文章。使用产品实际的高亮样式，不贴外部编辑器截图冒充产品效果。 |
| 06 — Personalization | 00:50–01:00 / 1500–1799 | 选择不同的排版模板，自定义品牌色。中文、英文内容，都有自己的发布风格。 | Your content. Your style. | 50–54s：同一份原稿切换两个真实模板，停留展示明显差异；54–57s：打开真实色盘，切换紫色、墨绿等配色，展示标题和强调色联动；57–60s：展示 English 输出文章。若有真实英文 UI 也可同屏展示；否则仅展示英文内容。实际翻译需要 OpenRouter 配置，屏幕小字标注 `AI translation requires API configuration.` |
| 07 — WeChat Proof | 01:00–01:07 / 1800–2009 | 预览、复制、粘贴到公众号。把更多时间留给研究、工程和写作。 | Preview. Copy. Paste. | 60–62s：真实点击 `复制样式代码` 或当前版本对应按钮；62–65s：有授权后台时实际粘贴到公众号草稿，展示至少一个真实渲染对象；65–67s：展示真实手机预览（公式、图表和代码可用快速滚动/拼接）。没有授权后台时，改用真实产品预览并标注 `WeChat-ready preview`，不可伪造公众号或发布成功页面。 |
| 08 — Other channels | 01:07–01:11 / 2010–2129 | 此外，还支持 Substack、LinkedIn 和 X。 | And beyond WeChat. | 67–70s：用真实渠道切换或三个真实输出预览卡片一闪而过；70–71s：平台名称并列。不要展示 AI 生成流程或声称一键自动发布。 |
| 09 — End Card | 01:11–01:15 / 2130–2249 | Markdown to WeChat。为技术写作者而设计。 | Markdown to WeChat / Made for Researchers & Engineers. / Free formatting · Open source | 71–75s：稳定品牌尾板；实际产品 URL 与 GitHub 提示，若生成二维码则确认可扫、目标正确。不得出现虚构的独立品牌 Logo；可使用真实 favicon（若经检查适合大尺寸）或纯文字品牌。尾板至少 4 秒不动，保证链接可读。 |

### Signature moment

Scene 03–05 统一采用 **Source → Render → Article** 视觉语法：左边真实 Markdown 源码，右边真实渲染结果，最后拉远看到它们属于同一篇公众号文章。每次转换发生时使用相同的轻微音效、编号和节奏。三段首尾自然衔接，而不是三个独立功能教程。

公式段必须是视觉高潮：源码与数学排版之间的对比，比单纯切换不同模板更重要。

## 4. 完整配音稿（配音使用，不念场次与标签）

写论文解读、技术博客，你是不是也经常要处理这些？

写在 Markdown 里很自然，发到公众号却要重新处理。现在，试试 Markdown to WeChat。

先看数学公式。行内公式、复杂的 LaTeX 表达、分式和矩阵，直接用熟悉的 Markdown 写法，就能得到清晰的渲染效果。

用 Mermaid 写模型结构、算法流程或 Agent 工作流。几行文本，就能把复杂的技术逻辑变成直观的图表。

分享算法实现和工程实践时，代码也能保留清晰的结构与语法高亮。

选择不同的排版模板，自定义品牌色。中文、英文内容，都有自己的发布风格。

预览、复制、粘贴到公众号。把更多时间留给研究、工程和写作。

此外，还支持 Substack、LinkedIn 和 X。

Markdown to WeChat。为技术写作者而设计。

> 配音先行：合成或录制上述逐镜音频，测量实际时长，再确定每一镜的字幕分句。若某镜字数偏多，优先略缩旁白而非加速到不自然；保持公式 > Mermaid > 代码的时间优先级。专有名词正常英语发音，LaTeX 读作常见的“Lay-tek”，不朗读代码。

## 5. Demo 素材（直接复制到 Markdown 编辑区）

统一使用一篇原创演示文章贯穿全片：Attention 的数学表达、计算流程和 PyTorch 实现，并补充一个 Agent 工作流作为第二个 Mermaid 例子。内容由本 brief 提供，无需获取第三方论文图片。下面四反引号之间的内容保存为 `demo.zh.md`；不要把外层四反引号一同粘贴进工具。

````markdown
# 从数学公式到代码实现：理解 Attention

Attention 将输入序列中的 Query、Key 和 Value 映射为上下文相关的表示。设每个注意力头的 Query 和 Key 维度为 $d_k$，缩放因子为 $1/\sqrt{d_k}$。

## 01 数学表达

Scaled Dot-Product Attention 的核心公式为：

$$
\operatorname{Attention}(Q,K,V) = \operatorname{softmax}\left(\frac{QK^\top}{\sqrt{d_k}}\right)V
$$

令 $S$ 为相似度矩阵，$A$ 为注意力权重矩阵，$O$ 为输出：

$$
\begin{aligned}
S &= \frac{QK^\top}{\sqrt{d_k}} \\
A &= \operatorname{softmax}(S) \\
O &= AV
\end{aligned}
$$

一个归一化权重矩阵的示例：

$$
A = \begin{bmatrix}
0.8 & 0.2 \\
0.3 & 0.7
\end{bmatrix}
$$

## 02 模型计算流程

```mermaid
flowchart TD
    Q[Query] --> S[Scaled Dot Product]
    K[Key] --> S
    S --> A[Softmax Weights]
    A --> M[Weighted Sum]
    V[Value] --> M
    M --> O[Attention Output]
```

图 1｜Scaled Dot-Product Attention 的计算流程。

## 03 PyTorch 实现

下面展示不含 mask 与 dropout 的简化实现。

```python
import math
import torch


def attention(q, k, v):
    d_k = q.size(-1)
    scores = q @ k.transpose(-2, -1)
    scores = scores / math.sqrt(d_k)
    weights = scores.softmax(dim=-1)
    return weights @ v
```

**关键点：** Softmax 沿 Key 维度归一化，再以权重对 Value 加权求和。

## 04 从模型到工程工作流

Mermaid 还可以描述一个包含验证环节的简化 Agent 执行流程：

```mermaid
flowchart TD
    U[User Task] --> P[Plan]
    P --> T[Tool Execution]
    T --> E{Evaluation}
    E -->|Pass| R[Final Response]
    E -->|Retry| P
```

> 从公式、算法到可执行系统，技术写作的核心始终是把复杂的逻辑表达清楚。
````

English 演示：优先使用真实 English 输出功能，获得译稿后可保存为 `demo.en.md` 便于重渲染；若无法配置 API，则保持中文输出模式、用同一篇文章的人工/离线英文译稿直接输入并展示英文排版，不要演出虚假的一键翻译。公式、Mermaid、代码保持相同。英文标题为 `From Math to Code: Understanding Attention`。

## 6. Coding Agent 实现指令

### 6.1 取材先行：使用真实产品

1. 使用 Playwright 或现有浏览器自动化框架打开在线工具；若需离线复现，可 clone 官方仓库并用本地 HTTP server 打开当前版本。记录所用 commit SHA / 抓取日期。
2. 使用独立浏览器上下文、1920×1080 或更高分辨率截图（建议 deviceScaleFactor=2）；选 WeChat 渠道，粘贴第 5 节 demo。捕捉实际 UI 截图、操作前后状态和所需的渲染局部。
3. 当前源码中的候选选择器如下，正式取材前请复核最新 DOM：

| 功能 | 候选选择器 |
|---|---|
| Markdown 编辑区 | `#markdownInput` |
| 发布渠道 | `#channelSelect` |
| 模板 | `#templateSelect` |
| 主题色面板 | `#themeButton` / `#themePanel` |
| 中文/英文输出 | `#outputLanguageToggle`，`[data-output-language="en"]` |
| 预览 | `#preview` |
| 复制按钮 | `#copyPreviewBtn` |

4. 等待真实 MathJax、Mermaid 和代码样式全部渲染完成，再截图。不要仅依赖固定 sleep；检查目标节点与实际尺寸、等待字体加载，确认没有源码残留、加载提示或异常图表。根据真实 DOM 找到公式、图表、代码节点，不假设某种固定 SVG/HTML 结构。
5. 分别捕捉行内公式、Attention 公式、多行公式、矩阵、两个 Mermaid 图表、Python 代码及完整预览。再捕捉不同模板、品牌色、English 输出和其他渠道的真实状态。所有功能镜头使用同一份 demo；保持原稿不变。
6. 需要公众号真实草稿和手机预览时，只有在用户提供明确授权及可访问环境后再操作。只创建/展示未发布草稿，不自动发布。不得展示账号信息、访问令牌、API Key 或其他敏感信息。无法取材时使用已注明的真实预览替代方案。

### 6.2 动画与工程结构（可适配现有技术栈）

建议使用 Remotion + React 实现时间轴与动效，Playwright 负责实际 UI 资产，FFmpeg 或既有渲染器导出。如果环境已有成熟的视频框架，沿用即可；不要求额外安装某个特定框架。

推荐结构：

```text
video-project/
  src/
    timeline.ts         # scene ID / startFrame / duration / captions / audio
    scenes/            # 9 个可独立预览的分镜
    components/        # BrowserFrame, SourceRenderTransition, FeatureTitle, Captions
  assets/
    ui/                # 真实浏览器取材截图/录屏
    demo/              # demo.zh.md、可选 demo.en.md
    audio/             # narration、music、sfx
  scripts/
    capture-ui.*       # 可复用真实 UI 取材流程
  out/
    markdown-to-wechat-launch.mp4
    markdown-to-wechat-launch.zh.srt
    cover.png
  README.md            # 运行、渲染、资产来源和真实取材/替代说明
```

- 资产层：真实产品 UI 和真实渲染结果。不得用手写的假 UI 代替核心功能。
- 表现层：镜头裁剪、浏览器框、字幕、标注、遮罩、背景、镜头运动。可做动态视觉包装，但不修改产品内容或声称存在未提供的功能。
- 时间轴：每镜支持独立预览；转场从本镜时长内分配，避免全片时长累加失控。最终字幕以实际配音对齐，长句可拆成两条。
- 配音优先采用已有合法 TTS / 人声；如有 TTS 限制，先产出同步字幕版与旁白文本，明确标记未完成配音，而非用不自然的机械音填充。
- 先渲染短预览检查数学清晰度、图表尺寸、中文字幕安全区，再输出完整 1080p 成片。
- 可选：从主版另导出 15–20 秒、9:16 teaser，只展示 Math / Mermaid / Code 与 CTA。不要简单裁掉 16:9 两侧，应重新布局；不影响主片交付。

## 7. 事实与宣传边界

- 当前公开产品说明明确支持 MathJax 数学公式、Mermaid、代码高亮、WeChat 模板、主题色及中英文内容输出。三种公式具体样式与最终公众号兼容性，仍须在制作阶段实际运行测试。
- `中文 / English` 选择器在当前源码中是输出语言控制，不足以证明整个 UI 已完成英文国际化。只有亲测存在全英文 UI 后才可宣传英文界面。
- 基础排版可免费使用，仓库 README 标明 MIT 许可；OpenRouter 翻译及 X AI 生成须配置 API，可能产生模型费用。使用“免费排版”，不要使用“全部 AI 功能免费”。
- 这是格式转换与复制粘贴工具，不是自动发文工具。X Article 的部分素材可能需要手动上传。不得宣称一键发布、零人工或所有平台完全无损。
- 宣传用前后对比必须基于真实渲染。不得捏造竞品失败截图、耗时统计、用户数据或测试过的兼容性结果。
- 本片以主推场景 `Markdown to WeChat` 命名，片尾或片尾小字可保留总产品名 `Markdown Publishing Toolkit`。不要求修改现有网页、仓库名称或产品代码。

## 8. Definition of Done

- [ ] 第一眼就能看到数学公式、Mermaid 和代码的成品效果；不以长 Logo 动画开场。
- [ ] 前 12 秒明确产品名、目标平台和技术写作价值。
- [ ] 数学公式是最长的单功能镜头，且行内、独立、矩阵等真实样式可读，无公式语义错误。
- [ ] Mermaid 节点、连线、反馈分支完整，代码缩进和高亮正确。
- [ ] 三个主功能全部来自真实产品，且贯穿同一篇演示文章。
- [ ] 个性化和英文内容展示不抢主线；其他三个渠道仅在末尾出现约 4 秒。
- [ ] 真实公众号验证或明确标注的 WeChat-ready preview；无假后台、无发布成功伪造。
- [ ] 结尾保留不少于 4 秒的产品名称与可读 URL；二维码如有，实测可扫描。
- [ ] 75 秒左右，中文配音清晰，中文字幕与声音同步，音乐不压旁白；静音观看也能理解三个卖点。
- [ ] 交付 MP4、SRT、封面、可运行源工程及取材/限制说明；不包含 API Key、私有账号信息或未经许可的第三方素材。

**执行目标：** 做一支有专业技术审美、适合发给 researchers 和 engineers 的产品发布片。让数学公式、图表和代码自己证明产品的价值，而不是用大量形容词代替真实演示。
