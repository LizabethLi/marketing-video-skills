# Deterministic capture and composition patterns

## Browser capture

Inspect real page/source to find stable IDs, role/text selectors, and actual output readiness; don't assume generic IDs exist. Open fresh viewport with explicit size/locale/device scale. Wait for application readiness plus relevant conditions: nonempty preview, complete SVG/canvas or image, correct output text, no known error node, loaded fonts, expected code highlighting. Validate user action using a real UI event and returned state (e.g. clipboard types if permission allows). Capture verified states and local crops. Example for a text editor, not a universal script:

```python
page.goto(url)
page.locator(verified_input_selector).fill(demo)
page.wait_for_function(verified_ready_condition)
page.evaluate("document.fonts.ready")
page.screenshot(path="assets/ui/full.png", animations="disabled")
page.locator(verified_preview_selector).screenshot(path="assets/ui/preview.png")
```

If high-density preview requires changing panel width/viewport, use legitimate controls and document it. Avoid overriding CSS/layout to misrepresent what ships. Snapshot original UI; any presentation-only spotlight, mask, pointer, crop, transition stays separate. Record browser version, screenshot scale, UI geometry and crop bounds, commit/hash, data used, and whether live or pinned replay. Pin dependencies and hashes for captured offline replay only when authorized. Store secrets outside project; no actual user data. Don't simulate publish/checkout/payment/deployment as proof.

## Frame composition

At every integer frame `n`, derive `t = n/fps`, scene and local time. Resolve actual assets with IDs. Reuse primitives: background, header, card/crop, spotlight, cursor, caption, CTA. Interpolate properties with easing; use masks to reveal real diagrams rather than re-creating them. Hold final results long enough. Prefer one visual focal point per shot. Render true 1080p (or requested dimensions); check contrast and font coverage. Build preview/contact sheet and short moving sample. Measure rendering throughput; use parallel segments with exact frame boundaries only if helpful.

## Encoding examples (adapt to environment)

For an existing silent video plus master mix:

```bash
ffmpeg -i picture.mp4 -i mix.wav -map 0:v:0 -map 1:a:0 -c:v copy -c:a aac -b:a 256k -ar 48000 -movflags +faststart final.mp4
```

Only stream-copy if picture already meets output spec and audio spans same duration. Do not use `-shortest` to silently truncate a locked picture; verify actual end times. For new full rendering, use renderer-native export or a frame/raw-pixel pipe to FFmpeg; e.g. H.264 libx264, yuv420p, BT.709 for ordinary SDR, explicit FPS. Validate with `ffprobe`; `ffmpeg -v error -xerror -i final.mp4 -f null -` tests decoding. Caption rendering follows same frame clock; separate UTF-8 SRT as editing artifact. QR from verified URL only, test decode at final frame.

## Reproducibility

Keep scripts for capture, single frame, individual shot, time interval, clean/with-captions full render, audio render, encode, QA. Freeze actual snapshots, approved selected voice files, and licensed audio (or regenerate via fixed seeds). Store references to fonts and license/installation rather than redistributing without permission. Include exact version and how to render without network if possible. A fast preview and partial rerender can be more useful than one huge video-generation call. Avoid promising full fidelity across different OS fonts or encoders; document differences.
