---
name: "Judge model families erred in opposite directions"
kind: finding
attached_to:
  - {to: measure-checker-on-a-panel, as: evidence+}
---
Judging first mistakes, one model family over-flagged (recall 82%, precision 61%) while another under-flagged (recall 32%), so one accuracy number hides which way a checker errs.

## Sources
- notes/items/arxiv-org-abs-2609-17930.md: software-agent runs; one model per family

## History
- 2026-11-16 b42: created from the first-mistake localization preprint
