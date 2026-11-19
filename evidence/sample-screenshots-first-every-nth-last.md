---
name: Show a judge the first, every 10th and last screenshot, downscaled
kind: technique
attached_to:
  - {to: reduce-bulky-input-before-the-model-reads-it, as: technique}
---
For a judge reading a GUI agent trace, attach only the first screenshot, every 10th and the last, each capped at 1024 pixels wide and re-encoded as JPEG at quality 80.

## Sources
- sources/repos/ag2ai__whowhen_pro.md: whowhen_eval/render/gui.py (unmeasured)

## History
- 2026-11-17 b110: created from the Who&When Pro repo study
- 2026-11-19 b169: moved from keep-loaded-context-small to assemble-one-shot-prompt-by-part (consolidation): budgets the screenshot part of one judge call
- 2026-11-19 f-b169: verifier b169 (log 22652): moved from assemble-one-shot-prompt-by-part to reduce-bulky-input-before-the-model-reads-it (technique): subsampling and downscaling bulky images, keeping the edges, before a judge reads them
