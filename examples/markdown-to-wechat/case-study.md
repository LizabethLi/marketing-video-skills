# Golden Example：Markdown to WeChat · 47 秒 Mix 2

## 资料依据与范围

- 聊天记录的版本变化：原 75 秒中文方案→75 秒英文旁白→保留功能压至 47 秒→新增音乐→音乐音量提升。提取的对话有部分截断，不能声称获得逐字完整聊天。
- 已获取并检查最终 MP4 `markdown-to-wechat-47s-mix2.en.mp4` 和最终工程 `markdown-to-wechat-47s-mix2-source.zip`。直接抽取最终文件 12 帧（`final-contact-sheet.jpg`），用 ffprobe/FFmpeg 验证时长、规格、音频响度；阅读源工程 README、采集、分镜、时间轴、配音、混音、复用及校验代码。没有独立完整播放并主观听评。早期版本的流/分轨相等性来自原工程 verification，不是本次逐个文件独立对比。
- `original-production-brief.md` 是原 75 秒脚本；`timeline.json` 从实际最终 `src/timeline.py` 重建，保留帧级时间轴、18 段配音和 20 个字幕 cue；场景目标和证据说明为本次提炼。`narration.md`、`captions.en.srt`、`demo/`、`original-verification.txt` 来自原工程。没有把原 MP4 或完整素材工程重新打包。

## 策略与视觉

主推 Markdown to WeChat，不平均展示全部发布渠道；技术写作人群的三种表达语言：Math、Diagrams、Code。使用同一篇 Attention 演示文章贯穿全片，真实输出是主要证据。开场直接展示结果，3 秒产品亮相。深紫色底、浅色真实内容卡片、大标题、源→结果运动及局部放大。抽帧可见公式特写、多行公式与矩阵、Mermaid 源码及工作流、带语法高亮代码、主题色、复制状态、其他渠道、二维码尾板。

| Scene | 75s 原 brief | 47s 终版 | 变化 |
|---|---:|---:|---|
| Hook | 5 | 3 | 三个结果开门见山 |
| Reveal | 7 | 4 | 压缩痛点与亮相 |
| Math | 15 | 11 | 保留多类公式证据 |
| Mermaid | 13 | 8 | 保留模型图与 Agent workflow |
| Code | 10 | 6 | 展示实际高亮代码 |
| Style | 10 | 5 | 模板/品牌色/英文内容压缩合并 |
| WeChat proof | 7 | 3 | 真实复制/预览，未声称已发布 |
| Channels | 4 | 3 | 三平台并排 |
| End | 4 | 4 | 保持 CTA 停留 |
| 合计 | 75 | 47 | 缩短 37.3%；核心三段占比 50.7%→53.2% |

## 实际执行工程（不是指定唯一工具）

Playwright/Chromium → pinned build 静态重放（产品原代码与样式不改动）→ MathJax/Mermaid/highlight.js 真实渲染 → 2× UI、3× 文章/编辑区、5× 公式截图 → Skia 逐帧合成 → FFmpeg。页面就绪检查包括 8 个 MathJax SVG、2 个 Mermaid 图、代码关键词高亮、无公式错误、字体等。记录 commit、依赖散列、元素几何、真实复制状态与剪贴板格式。原工程采用 Python/Skia，而不是初稿建议的 Remotion。说明 Skill 应约束质量与真实性，不锁定具体框架。

项目拆分：`scripts/capture.py`（取材），`src/art.py`（画布、字体、遮罩、曲线、相机），`src/scenes.py`（九镜），`src/timeline.py`（统一时间轴及实际 WAV 时长），`src/render.py`（逐帧管道、单帧/镜头/区间预览），`scripts/production.py`（精确区间并行渲染），`scripts/voices.py`、`src/english.py`（配音），`src/score.py`、`src/sound.py`（配乐、混音），`scripts/remix.py`（保留视频流替换音轨），`scripts/check.py`（元数据、解码、QR、字幕、技术内容一致性）。默认随工程冻结素材可离线复渲染，重新取材和 TTS 则需对应环境；本次没有重新跑全套工程。

## 英文配音 / 47 秒剪辑

Kokoro-82M v1.0 + sherpa-onnx，原工程记录美式女声 af_heart。18 句独立 WAV，术语词典（LaTeX、WeChat、LinkedIn 等），书面文字保留正式拼写，口语发音覆盖，按句微调读速及停顿。根据实际音频长度生成 20 个 SRT cues；英文旁白/字幕不意味着产品 UI 已英文化。英文演示文章是离线翻译，公式/图/代码保持不变。最终字幕见实际 SRT。

## 配乐和二次混音

原工程生成原创 120 BPM 轻电子/Future Garage-like 音乐；首尾三音 motif，数学段减少鼓点，Mermaid 切分节奏，代码段短打击乐，片尾简化合成器/和弦。音乐不是后贴无差别 BGM，而按画面节奏分段。48 kHz 分轨；以语音包络控制 ducking，并在中置声道削减冲突的中频，保留人声可懂度。用户反馈音乐太小后：约 +4.5 dB 有旁白、+6 dB 长停顿；全片 K-weighted 音乐增益原报告为 +5.06 dB，口播区 +4.43 dB、长间隙 +5.96 dB。产品名和关键短语附近仍保留额外衰减，VO/FX 原分轨不变，峰值保护可作用于最终 bus。通过 `-c:v copy` 复用视频流，不重渲染画面；原报告视频流匹配、字幕 byte-for-byte 匹配。最终实测 -14.8 LUFS integrated、-1.9 dBTP、LRA 1.5 LU。原报告 active-speech median lead 8.4 dB，同时个别片段局部最小值为负，不宜只依赖中位数判断语音清晰；听评应保留为 QA 项。

## 边界和经验

实际公众号后台未访问，未验证真实粘贴或移动端兼容，未发布；图像是 WeChat-ready preview。未展示完整英文 UI、在线 AI 翻译和 X Thread 生成。原工程有功能说明、实际复制成功和预览，不能外推。最终片尾有免费排版/开源说明和正确产品 URL。当前案例非常适合确定性 Coding Agent，不自动证明其能生成真实电影表演、人物动作或实拍素材。抽象出来的 Skill 应支持这些产品的策划，但执行要经过能力和素材 gate。

## 验收状态

本次直接检查：实际媒体流规格、47 秒、最终抽帧、媒体哈希、响度与峰值；另用随包 QA scripts 做结构/媒体检查。源工程报告：QR 三次读取、原版视频流一致、SRT 一致、VO/FX 未主控分轨一致、完整解码成功。没有独立获取前一版 MP4 做视频流对比，没有主观完整听评/连续播放、重现外部 WeChat 发布或从零复渲染。参见 `qa-current.json` 和 `timeline-validation.json` 的机械检测结果。
