---
name: Showing a model its earlier tests beat asking only for a different test
kind: finding
attached_to:
  - {to: build-on-what-the-workspace-holds, as: evidence+}
---
Over rounds of test generation, showing the model all its earlier tests gave more coverage than only asking for a different test; only two models were tested, on coverage only.

## Sources
- notes/items/arxiv-org-abs-2508-00408.md: ULT paper section 7.2; no numbers given in the note

## History
- 2026-11-17 b79: created from the ULT benchmark paper
