# Audio execution notes

## Cue sheet and stems

Use `music-cue-sheet.md` for planned beat and scene energy. One shared timeline; no drift. Deliver separate selected VO files and narration/music/FX stems plus mix, preferably lossless WAV or FLAC at 48 kHz (adapt if source requires). If you provide an already-ducked music stem, label it, and preserve parameters or dry music to enable future remixing. Preserve raw voice and FX; never claim a bit-identical master when limiting affects final bus.

## Practical mixing

Build speech activity from envelope (optionally K-weighted, short-window energy); smooth lookahead and release for a stable duck. Automate music by scene and phrase; targeted midrange cuts can reduce masking. Do not universally set fixed thresholds/ducking. Meter LUFS, true peak, active-voice lead (dB using same weighting/window for tracks), local minima and listening checks. If a peak limiter is needed, monitor how much gain reduction it applies. An already encoded MP4 may not expose stems; do not claim independent gain or unchanged VO from a master-only file. Ask for stems if critical or clearly explain the limited source-separation alternative. Keep musical changes within requested scope.

## Example audio-only remux (FFmpeg)

```bash
ffmpeg -i approved.mp4 -i new-mix.wav -map 0:v:0 -map 1:a:0 -c:v copy -c:a aac -b:a 320k -ar 48000 -movflags +faststart revision.mp4
ffmpeg -v error -i approved.mp4 -map 0:v:0 -c copy -f hash -hash sha256 -
ffmpeg -v error -i revision.mp4 -map 0:v:0 -c copy -f hash -hash sha256 -
ffmpeg -hide_banner -nostats -i revision.mp4 -vn -af ebur128=peak=true -f null -
```

Confirm both files have equal frame count, duration, stream packet hash and presentation timings, and preserve SRT (compare hash). Use the Reviewer probe script if available. If mux metadata changes but compressed video payload matches, describe video-bitstream parity, not identical entire MP4. Ensure mix duration is exact, not hidden via -shortest.

## Case-derived starting reference (not prescriptive)

In Markdown to WeChat final 47-second edit, the original score was Minimal Electronic / Future Garage-like, 120 BPM, opening/end three-note motif, math quieter, diagrams syncopated, code denser percussion, end simplified. Mix 2 added ~4.5 dB under narration and ~6 dB in long gaps while ducking key names. Delivered mix measured -14.8 LUFS integrated, -1.9 dB true peak; original verification reported active-speech median lead 8.4 dB and some negative local minima. Do not infer speech intelligibility from that number alone. Exact values serve as a regression example, not templates for every product.
