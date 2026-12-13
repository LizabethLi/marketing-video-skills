# Handoff contract v1

## Project structure (suggested)

```
project/
  production-brief.md
  timeline.json
  asset-manifest.json
  narration.md
  demo/
  execution-prompt.md
  source/                 # capture, composition, render, audio scripts and dependencies
  assets/                 # snapshots, clips, graphics, licensed fonts (when redistribution permitted)
  audio/voice/            # stable phrase IDs, raw selected takes
  audio/stems/            # narration, music, FX, mixed master
  out/v01/                # deliverables, reports, hashes
  out/v02/                # revised deliverables
  revision-log.md
```

## Timeline

`timeline.json` is the canonical timing contract, with `fps` (positive integer), `duration_frames`, dimensions, `scenes` in chronological order, `narration_segments` and optionally `captions`. Scene IDs are stable lowercase strings. Each scene has start/end frames (exclusive end, adjacent with no implicit gaps; transitions may occur inside the window), purpose, feature IDs, visual instructions, asset IDs and acceptance criteria. `narration_segments` have `id`, `scene_id`, `start_frame`, `end_frame`, `text`, optional `audio_path`; use actual durations after synthesis. Captions use same clock; splitting one narration phrase is allowed, and wording must stay in parity unless deliberately localized/accessible and documented. An audio phrase crossing boundaries needs explicit redesign or a documented cross-cut representation with assigned scene; the simple validator checks contained phrases by default. Render all assets on the same timebase. Derive seconds from integer frames; do not keep an independently editable conflicting timing table.

Before execution, the timeline is a draft (estimated durations, marked provisional). After voiceover, measured lengths supersede guesses, and the approved duration and content priorities stay constraints. Update all derivatives when timing changes.

## Asset and claims manifest

Each asset: `id`, `kind`, `status` (`verified`, `user-provided`, `planned`, `unavailable`, `illustrative`), `source`, optional local path, license/permission and capture instructions/conditions, optional dimensions/crop/commit/hash, fallback and limitation. Each claim: `id`, text, evidence (asset IDs or source), status and scope. Source product is never confused with motion layer; an illustrative asset may not serve as proof of a real feature. If source files are inaccessible, mark unverified; don't fabricate UI or data. Store capture time and product version; redact personal info and credentials. Keep demo inputs and provenance, never expose secrets. Use required consent/rights for people, music, imagery and TTS. Do not redistribute fonts or models without permission; use appropriate local installation instructions.

## Handoff versioning

A change request records base artifact(s), user request, affected stages, locked invariants, chosen approach, assumptions, files changed and tests. Use SHA-256 for immutable file comparison, and compressed video packet stream hash for audio-only mux changes. Keep source and project state in sync with delivered version. If capture or re-recording differs, distinguish semantic parity from byte parity. Store actual commands and versions, plus a quick start. A single timeline must drive render, subtitle and audio schedule; lock the picture before audio-only changes.

## File status

Mark every mandatory artifact `created`, `not requested`, `blocked` or `not verified`, plus path when present. Reviewers report both objective metrics and unresolved subjective/real-product checks. Only state pass for tests actually run. MP4 + source + captions + cover + QA and revision log are the default deliverables for a complete software launch video; optional vertical edition requires a separate layout and QA.
