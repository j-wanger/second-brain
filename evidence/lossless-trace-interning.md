---
name: Shrink traces losslessly by interning repeats
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
Encode traces as a lossless JSON graph that interns repeated containers and long strings, with a guide telling the model how to resolve references, so long repetitive traces fit without summarizing.

## Sources
- notes/items/arxiv-org-abs-2610-21244.md: trace_codec.py pack_json, strings of 80+ chars; savings unmeasured

## History
- 2026-11-16 b18: created from System1-Arena
