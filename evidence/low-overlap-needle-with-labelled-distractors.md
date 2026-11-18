---
name: Low-overlap needles at fixed depths with labelled near-miss distractors
kind: technique
attached_to:
  - {to: planted-ground-truth, as: technique}
---
Build long-context probes whose needle shares few words with the question, so the model must match on meaning; insert it at fixed depths, add near-miss distractors, and label which distractor a wrong answer picked.

## Sources
- notes/items/gh-chroma-core-context-rot.md: create_haystacks.py and analyze_distractors.py; the distractor labels come from an LLM judge
- sources/repos/chroma-core__context-rot.md: the repo study: depths 0 to 100% at sentence boundaries, lengths 500 to 900_000 tokens; the judge labels a hedged or multiple answer -1

## History
- 2026-11-17 b81: created from Chroma's context-rot repo
- 2026-11-17 b118: Sources line from the context-rot repo study; statement unchanged
