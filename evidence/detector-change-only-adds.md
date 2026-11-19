---
name: Pin a matcher with a labelled corpus and an only-adds test
kind: technique
attached_to:
  - {to: measure-checker-on-a-panel, as: technique}
  - {to: remeasure-checker-on-change, as: technique}
---
Pin a text matcher with a literal labelled corpus of sentences in its tests, and assert that a detector change only adds detections.

## Sources
- notes/items/gh-primefoldtools-andon.md: hooks/tests/test_claim_corpus.py, about 70 labelled sentences

## History
- 2026-11-16 b38: created from Andon
- 2026-11-19 b170: also attached to remeasure-checker-on-change as technique (consolidation): a pinned labelled corpus re-run on every detector change is re-measuring the checker when it changes; it stays on measure-checker-on-a-panel as a labelled panel
