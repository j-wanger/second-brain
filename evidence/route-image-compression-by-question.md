---
name: Choose how to compress an image from the user's question
kind: technique
attached_to:
  - {to: reduce-bulky-input-before-the-model-reads-it, as: technique}
---
Pick image compression from the question: a trained text router chooses low detail, preserve, crop or OCR transcode, and an image model can override it when the image holds fine details.

## Sources
- sources/repos/headroomlabs-ai__headroom.md: wiki/image-compression.md and image/trained_router.py; unmeasured

## History
- 2026-11-17 b130: created from the headroom repo study
- 2026-11-19 b169: moved from keep-loaded-context-small to reduce-bulky-input-before-the-model-reads-it (consolidation): member of the new idea reduce-bulky-input-before-the-model-reads-it
