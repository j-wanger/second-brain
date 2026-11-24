---
name: Letting model decoding continue while functions execute gave end-to-end speedup with task accuracy preserved, without model changes
kind: finding
attached_to:
  - {to: overlap-tool-work-with-generation, as: evidence+}
---
A future-based execution layer that overlaps model decoding with function execution, with no fine-tuning or change to the synchronous function-calling protocol, gave end-to-end speedup while preserving task accuracy.

## Sources
- sources/web/arxiv-2605-15077.md: AsyncFC (UC Berkeley); abstract-level read, so the size of the speedup, task set and models are not in the note; the baseline blocks decoding until each function call completes

## History
- 2026-11-24 b184: created; evidence+ on overlap-tool-work-with-generation
