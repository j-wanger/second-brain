---
name: How much tool output shrinks depends on its content type
kind: finding
attached_to:
  - {to: reduce-bulky-input-before-the-model-reads-it, as: evidence+}
---
Type-specific compression shrank JSON arrays and build logs 83.1-93.9% in about 1-2 ms, while grep results and Python source passed through at 0%; over all types 23,921 tokens became 8,110, 66.1%.

## Sources
- sources/repos/headroomlabs-ai__headroom.md: wiki/benchmarks.md, v0.5.18; one run per type on synthetic tool outputs; no task-accuracy measure

## History
- 2026-11-17 b130: created from the headroom repo study
- 2026-11-19 b169: moved from keep-loaded-context-small to reduce-bulky-input-before-the-model-reads-it (consolidation): member of the new idea reduce-bulky-input-before-the-model-reads-it
