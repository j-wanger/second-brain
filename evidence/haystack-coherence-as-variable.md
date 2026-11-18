---
name: Vary the haystack's coherence, keeping its text fixed
kind: technique
attached_to:
  - {to: planted-ground-truth, as: technique}
---
Build each long-context probe twice from the same source texts: once in original order, once split into sentences and shuffled, so the effect of surrounding structure on finding the planted item can be measured.

## Sources
- sources/repos/chroma-core__context-rot.md: create_haystacks.py build_haystack_shuffled; the result is in shuffled-haystack-beat-ordered

## History
- 2026-11-17 b118: created from the context-rot repo study
