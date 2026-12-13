# Editorial patterns

## Compress by intent, not ratio

Create a before/after allocation with coverage and purpose for each scene. Typical order: cut repeated explanation → remove dead air/long transitions → communicate with visuals → tighten VO → condense secondary capabilities → trim core shots only if still readable. Compare total time and core-feature time fraction. For a 75→47 s edit, a 37% reduction in total runtime does not mean a 37% cut of every scene. Preserve the main evidence and CTA. Each target language has distinct natural pace. As a draft only, English short-form narration might be roughly 125–155 words/min with pauses, depending on technical density; fit actual recordings and choose human-readable captions, not a universal speed threshold.

## Phrase workflow

Use stable segment IDs, written text, spoken overrides for pronunciation, chosen voice, speech rate, WAV path/duration, start frame and intended on-screen state. Segment TTS lets you replace a single product-name mispronunciation without rerendering all voice. Example: LaTeX pronunciation override applies only to the TTS engine; written script/SRT keep “LaTeX”. Brand names or X may require a lexicon. Never claim perfect pronunciation from a successful TTS return code. For technical demo translation, compare original vs localized formula/code/diagram blocks exactly where intended.

## Subtitle QA

Generate from actual selected audio cues, allow small readable lead/tail within scene, adjust splits near pauses, avoid overlap. For title-driven openings, title cards can function as subtitles; standalone SRT still covers voice. SRT indexes start at 1, UTF-8, timestamps nonnegative and bounded by video, no overlaps. If picture language and narration language differ, don't hide this or misstate translation capabilities. For vertical variants, reflow to safe zones instead of shrinking subtitle text to unreadability.
