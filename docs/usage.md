# 从产品需求到一支可核验的宣传片

[返回首页](../README.md) · [English quick start](../README.en.md)

<a id="install"></a>

## 安装或直接试用

选择一种方式即可。若安装器只复制技能目录，案例和本文提到的仓库路径需要在单独下载的完整仓库里查看。

### 方式一 · 使用 Skills CLI

在目标项目目录中运行。第一条只列出可选技能，第二条进入交互式安装。需要 Node.js、npx 和 Git。

```sh
npx skills add LizabethLi/marketing-video-skills --list
npx skills add LizabethLi/marketing-video-skills
```

如只想做策划，可以单独选择导演技能。

```sh
npx skills add LizabethLi/marketing-video-skills --skill product-launch-video-director
```

安装范围和支持的 Agent 以 [Skills CLI 文档](https://github.com/vercel-labs/skills)为准。

### 方式二 · 手动安装到 Codex

在 macOS 或 Linux 终端中，将工作目录切换到**目标项目根目录**。下面的命令先下载仓库，再将六个目录复制到项目内的 `.agents/skills/`。同名目录会跳过，已有内容不会被覆盖。

```sh
git clone https://github.com/LizabethLi/marketing-video-skills.git
mkdir -p .agents/skills
for src in marketing-video-skills/skills/*; do
  dest=".agents/skills/$(basename "$src")"
  if [ -e "$dest" ] || [ -L "$dest" ]; then
    printf 'Skip existing %s\n' "$dest"
  else
    cp -R "$src" "$dest"
  fi
done
```

如果希望所有项目共用，可改用 `$HOME/.agents/skills/`。Windows 用户可以在资源管理器中手动复制。正确的目录结构形如 `.agents/skills/marketing-video-pipeline/SKILL.md`。

在目标项目新开 Codex 会话，输入 `$` 查找 `marketing-video-pipeline`。完整安装应能找到首页所列六个名称。其他 Agent 若没有 `$` 语法，可直接写出技能名称或路径。参见 [Codex 的技能发现与调用说明](https://developers.openai.com/codex/skills/)。

### 方式三 · 免安装

[下载整个仓库](https://github.com/LizabethLi/marketing-video-skills/archive/refs/heads/main.zip)并解压。在支持读取项目文件的 Agent 中打开该目录，或者提供解压后的文件。将下面的指令放在你的需求前。

```text
先读取 skills/marketing-video-pipeline/SKILL.md 和其中引用的交接规范。
根据任务读取 skills/ 下相应的其他 SKILL.md，使用各自的模板和脚本。
```

## 推荐的第一轮工作

先提供产品链接或 PRD、目标用户、最重要的一个操作和片尾希望观众做的事。指定时长后，Agent 会直接按这个时长安排分镜。时长未定时，可以说明发布渠道，让 Agent 根据内容和渠道建议时长。已有录屏、品牌素材、必须保留的内容或禁止出现的资料，可以一起列出。没有链接时可从需求开始，功能的实际表现留待取证。

| 目标 | 准备什么 | 完成标志 |
|---|---|---|
| 只做创意、分镜和制作交接 | 能读取需求并写文件的 Agent | 可以逐镜解释取材动作、预期结果与待验证项 |
| 制作 UI 演示片 | 可访问的产品或授权素材，浏览器或录屏工具，动效与编码环境 | 能先看关键镜头，再拿到可播放 MP4 和工程 |
| 加旁白或音乐 | 有权使用的录音、音色或配乐来源 | 实际配音时长已测量，分轨可用于后续调整 |
| 做机器检查 | Python 3，媒体检测另需 FFmpeg 和 ffprobe | 结构、媒体指标和未检查项分开记录 |

### 只做策划

```text
使用 $product-launch-video-director。阅读 [产品资料]，只交付策划包。
目标观众是 [用户]，首要信息是 [价值]，核心操作为 [输入、动作、结果]。
请生成一个能复用的演示样本，标出每个镜头如何取证、需要停留多久、如何验收。
把实际观察、文档描述和未验证的假设分开。输出到 runs/demo/，不要渲染。
```

交接时将目录整体交给制作方。下面六项可按项目调整命名。

| 文件 | 下一位执行者从中获得什么 |
|---|---|
| [production-brief.md](../skills/product-launch-video-director/templates/production-brief.md) | 受众、主推功能、叙事、取舍和验收条件 |
| [timeline.json](../skills/product-launch-video-director/templates/timeline.json) | 统一帧率、画面尺寸、镜头边界、旁白和字幕 |
| [asset-manifest.json](../skills/product-launch-video-director/templates/asset-manifest.json) | 每个主张的证据、素材来源、使用范围和缺口 |
| [narration.md](../skills/product-launch-video-director/templates/narration.md) | 旁白原文、语言和术语读法 |
| [demo/](../examples/markdown-to-wechat/demo/) | 复现操作所需的输入文件 |
| [execution-prompt.md](../skills/product-launch-video-director/templates/execution-prompt.md) | 可以交给下一位 Agent 的执行指令 |

时间轴按整数帧计时。30 fps 下，3 秒的首镜为 `[0, 90)`，下一镜从第 90 帧开始。模板里的 10 秒仅供参考。策划时估算配音时长，录音后用实际时长更新旁白位置和字幕。清单中的 `claims[].evidence` 请填写 `assets[].id`，将链接放在对应素材的 `source` 字段。

### 从交接包制作视频

```text
使用 $video-production-engineer，读取 runs/demo/ 的完整制作包。
保留真实产品界面，先试做最难的镜头，检查操作结果、文字可读性和动效。
按需调用剪辑、声音和审片技能。交付到 runs/demo/out/v01/。
提供 MP4、SRT、封面、源工程、分轨、重渲染命令、质检报告和修订记录。
若某项工具或素材缺失，说明具体影响，未验证的操作不要当成成功结果。
```

同一 Agent 可以先策划再执行。希望中途确认时，在指令里加一句“给我看完分镜后暂停，确认再渲染”。

### 可选任务 · 修改或检查已有视频

**只换英文旁白和字幕**

```text
使用 $video-editor-localization，把 v01 的旁白和字幕换成英文。
保留原片时长、画面和真实中文界面。逐句测量英文配音，按实际发音时间对齐字幕。
如果某句超出镜头时长，先精简该句并重新录制。输出 v02，保留 v01。
```

**只调音乐**

```text
使用 $video-sound-designer。输入是上版 MP4、SRT、旁白、音乐和音效分轨。
只提高背景音乐的存在感，口播时保持清晰。不要修改画面、字幕和旁白。
交付新混音和 MP4，检查原视频流、时间戳、字幕和旁白分轨是否保持一致。
```

只有混音 MP4 时，应先说明无法精确独立调整其中一轨。可提供原始分轨，或接受分离处理可能改变人声的限制。

**只审片**

```text
使用 $video-creative-reviewer。对照简报、演示证据和成片，只出报告，不改文件。
按时间点列出问题、影响、建议修改和复测方法。分开报告实测、抽帧观察和未验证项。
```

## 可复现的检查

从完整仓库根目录运行。替换自己的项目目录、文件名和目标时长。两个检查脚本都只依赖 Python 标准库，失败时返回非零退出码。

### 时间轴与清单

```sh
reviewer=skills/video-creative-reviewer/scripts
demo=examples/markdown-to-wechat
python3 "$reviewer/validate_timeline.py" "$demo/timeline.json" \
  --assets "$demo/asset-manifest.json"
```

示例的[预期结果](../examples/markdown-to-wechat/timeline-validation.json)为 47 秒、1410 帧、9 镜。它检查镜头连续性、引用和部分文字一致性。素材是否真实存在、镜头信息是否足够、字幕是否跟上语音仍需人工复核。

### 成片和仅换音轨的版本

```sh
reviewer=skills/video-creative-reviewer/scripts
python3 "$reviewer/probe_video.py" runs/demo/out/v01/final.mp4 \
  --duration 30 --fps 30 --width 1920 --height 1080 \
  --srt runs/demo/out/v01/captions.srt --decode --loudness
```

如果只改了音频，改用下面的命令比较两个版本。

```sh
python3 skills/video-creative-reviewer/scripts/probe_video.py \
  runs/demo/out/v02/final.mp4 --baseline runs/demo/out/v01/final.mp4 \
  --srt runs/demo/out/v02/captions.srt --decode --loudness
```

`--baseline` 比较压缩视频数据和数据包时间。另行核对显示方向、字幕和分轨。`--loudness` 说明是否测得响度和峰值，听感仍需试听。精简版 FFmpeg 可能缺少 `ebur128` 滤镜或 `hash` 复用器。

## 用另一个产品试一次

[Open Bento Me](https://github.com/researchaiplus/open-bento-me) 是一次独立试用。这个练习使用虚构创作者资料，避免把真实用户的信息放进镜头。

1. 在本地副本准备一张作品图和一个 GitHub 项目卡。让画面先回答“这个人做过什么”。
2. 进入编辑，在 Seeking 里选择 Open-source contributors。点 Preview，核对标签出现在主页上。
3. 打开 Share my site，检查分享卡上是否仍有相同标签。刷新页面后单独检查是否保留。
4. 如果二维码指向本机，裁掉该部分。片尾另放经过核对的公开仓库链接，明确扫码目标。

本次本地测试中，预览和分享卡显示了标签，刷新后未保留。影片文案因此只描述预览。这个结果不代表线上部署的行为。测试用的完整工程、截图、配乐和视频保留在本地。

## 常见问题

- **找不到技能**　检查是否多嵌套了一层 `skills/`。安装目录下应直接出现六个各自包含 `SKILL.md` 的子目录。
- **只拿到脚本**　明确要求渲染 MP4，并检查 Agent 是否能写文件、运行程序和读取素材。只能对话的环境可以先完成策划。
- **换了旁白，字幕仍是旧时间**　用新音频分句重建字幕，同时更新统一时间轴。
- **检查通过但产品演示存疑**　回到产品实际操作，核实预览、保存、发布和外部访问分别到了哪一步。可参照[审片表](../skills/video-creative-reviewer/templates/qa-report.md)记录。
