---
name: Shrink traces losslessly by interning repeats
kind: technique
attached_to:
  - {to: represent-prompt-data-for-the-model, as: technique}
---
Encode traces as a lossless JSON graph that interns repeated containers and long strings, with a guide telling the model how to resolve references, so long repetitive traces fit without summarizing.

## Sources
- notes/items/arxiv-org-abs-2610-21244.md: trace_codec.py pack_json, strings of 80+ chars; savings unmeasured
- notes/items/gh-tianyucodings-jevharness.md: JevHarness repo, auto_jev/trace_codec.py; unpack_json reverses it
- sources/repos/TianyuCodings__JevHarness.md: the deeper repo study: an in-band guide says the feedback is complete and explains resolving each ref; unmeasured

## History
- 2026-11-16 b18: created from System1-Arena
- 2026-11-16 b24: gained a Sources line from the JevHarness repo
- 2026-11-17 b106: Sources line from the JevHarness repo study; statement unchanged
- 2026-11-19 b169: moved from keep-loaded-context-small to represent-prompt-data-for-the-model (consolidation): encodes trace data for the model, lossless
