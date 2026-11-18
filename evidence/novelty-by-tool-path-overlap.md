---
name: "Reject a generated task whose predicted tool path repeats banked ones"
kind: technique
attached_to:
  - {to: verbal-reflection-on-failure, as: technique}
---
Filter generated practice tasks for novelty without a model call: compare the task's predicted tool-call path with already banked paths by IDF-weighted bigram cosine.

## Sources
- notes/items/gh-illuin-tech-daedalus.md: DAEDALUS core/generation/novelty.py; off by default

## History
- 2026-11-16 b28: created, from DAEDALUS
