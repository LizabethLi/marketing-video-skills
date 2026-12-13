# Marketing Video Skills

[中文首页](README.md) · [Detailed guide in Chinese](docs/usage.md) · [Example](examples/markdown-to-wechat/) · [MIT](LICENSE)

Plan, produce and review product videos with six Agent Skills. Start with a URL, repository, product brief or footage. Pick a real task, show its outcome, and tie claims to evidence. One agent can use multiple skills.

![Twelve sampled frames from a product video demonstrating equations, diagrams, syntax highlighting, and article previews](examples/markdown-to-wechat/final-contact-sheet.jpg)

The [47-second Markdown to WeChat example](examples/markdown-to-wechat/case-study.md) uses one technical article to demonstrate equations, Mermaid diagrams and code. The [brief](examples/markdown-to-wechat/production-brief.md) and [timeline](examples/markdown-to-wechat/timeline.json) reflect the finished video. The example includes sample inputs, captions, frame samples and QA records. The original MP4 and full rendering project are excluded.

## Install

Run the [Skills CLI](https://github.com/vercel-labs/skills) from your target project. Select your agent and all six skills for the full workflow.

```sh
npx skills add LizabethLi/marketing-video-skills
```

For manual installation, [download the ZIP](https://github.com/LizabethLi/marketing-video-skills/archive/refs/heads/main.zip) and copy the individual folders under `skills/` to your agent's skills directory. Keep each folder intact. For a [Codex project](https://developers.openai.com/codex/skills/), the pipeline should be at `.agents/skills/marketing-video-pipeline/SKILL.md`. You can also ask a file-aware agent to read `skills/marketing-video-pipeline/SKILL.md` from a checkout and follow the references for the task.

## Try a planning-only task

```text
Use $product-launch-video-director to plan a 20-second launch video
for a CSV comparison tool. The target viewer is a data analyst.
Show how matching by ID catches an inventory change from 18 to 21
even when the rows move. Create both sample CSV files. The tool also
exports a diff, but keep that secondary. No screenshots are available.
Mark which actions still need verification. Deliver the brief, timeline,
asset manifest, narration, demo and execution prompt. Stop before rendering.
```

For a complete production, replace the placeholders and set your target duration. The agent plans the shots to fit that duration from the start.

```text
Use $marketing-video-pipeline to produce a 30-second video for [URL or repo].
Show [one workflow] for [audience]. End with [call to action].
Keep the real UI language. Test the hardest shot first. Deliver the MP4,
captions, cover, editable project, stems, QA report and revision log.
Report missing evidence or tools. Do not publish the video.
```

The host agent needs its own capture, rendering, voice and audio capabilities. Supply authorized materials. Avoid putting private data in captures.

## Pick a skill

| Skill | Use it for |
|---|---|
| [Pipeline](skills/marketing-video-pipeline/SKILL.md) | Scope, routing, handoffs and version control |
| [Director](skills/product-launch-video-director/SKILL.md) | Story, priority features, demo data and shot design |
| [Production](skills/video-production-engineer/SKILL.md) | Real product captures, motion, rendering and source packaging |
| [Editorial](skills/video-editor-localization/SKILL.md) | Pacing, voice localization and caption timing |
| [Sound](skills/video-sound-designer/SKILL.md) | Scoring, mixing and audio-only revisions |
| [Reviewer](skills/video-creative-reviewer/SKILL.md) | Marketing, authenticity, technical QA and change verification |

## Check the example

From a repository checkout, run the Python 3 checker. No third-party Python packages are required.

```sh
python3 skills/video-creative-reviewer/scripts/validate_timeline.py \
  examples/markdown-to-wechat/timeline.json \
  --assets examples/markdown-to-wechat/asset-manifest.json
```

Expect `pass`, 1,410 frames, nine scenes, 18 narration segments and 20 captions. To inspect your own export, install FFmpeg and ffprobe and adjust the target parameters.

```sh
python3 skills/video-creative-reviewer/scripts/probe_video.py path/to/final.mp4 \
  --duration 30 --fps 30 --width 1920 --height 1080 \
  --srt path/to/captions.srt --decode --loudness
```

For audio-only changes add `--baseline path/to/previous.mp4` to compare video payload and packet timing. Check display orientation, caption files and stems separately. Watch the result, listen to the mix and verify product claims against the original evidence.

See the [handoff contract](skills/marketing-video-pipeline/references/handoff-contract.md) and [test scenarios](tests/smoke-scenarios.md). Original skills, scripts, templates and documentation are licensed under [MIT](LICENSE). Third-party assets and marks remain subject to their respective rights.
