# Editorial patterns

## Shortening an existing video on request

When a shorter cut is requested, review the purpose of each scene. Remove repetition and dead air, let the visuals carry details, tighten the spoken script and condense secondary features. Check that the main evidence remains readable and the CTA stays visible long enough to act on. Compare scene timings if useful for the review.

## Narration pace

Each language has a distinct natural pace. For a draft, English short-form narration might run roughly 125–155 words per minute with pauses, depending on technical density. Fit the actual recordings and allow time to read captions.

## Phrase workflow

Use stable segment IDs, written text, spoken overrides for pronunciation, chosen voice, speech rate, WAV path/duration, start frame and intended on-screen state. Segment TTS lets you replace a single product-name mispronunciation without rerendering all voice. Example: LaTeX pronunciation override applies only to the TTS engine; written script/SRT keep “LaTeX”. Brand names or X may require a lexicon. Never claim perfect pronunciation from a successful TTS return code. For technical demo translation, compare original vs localized formula/code/diagram blocks exactly where intended.

## Subtitle QA

Generate from actual selected audio cues, allow small readable lead/tail within scene, adjust splits near pauses, avoid overlap. For title-driven openings, title cards can function as subtitles; standalone SRT still covers voice. SRT indexes start at 1, UTF-8, timestamps nonnegative and bounded by video, no overlaps. If picture language and narration language differ, don't hide this or misstate translation capabilities. For vertical variants, reflow to safe zones instead of shrinking subtitle text to unreadability.
