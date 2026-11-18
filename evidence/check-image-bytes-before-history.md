---
name: Check an image's bytes before it enters checkpointed history
kind: technique
attached_to:
  - {to: model-history-changed-only-where-content-enters, as: technique}
---
When a file read returns an image chosen by extension, check its magic bytes and downgrade a mismatch to a plain-text result, because a bad image block saved in history makes every later provider call on the thread fail.

## Sources
- sources/repos/langchain-ai__open-swe.md: mda/rt/validate_image_reads.py; the example is a .png holding the JSON error body of an expired download link, which providers reject with HTTP 400; unmeasured

## History
- 2026-11-18 b137: created from the open-swe repo study
