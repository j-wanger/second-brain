---
name: In rule conflicts, the system prompt and the user beat project docs
kind: finding
attached_to:
  - {to: rule-channel-changes-compliance, as: evidence+}
---
When rules conflicted, the system prompt beat project docs 61-94% of the time and the user beat project docs 67-96%; user against system split 40-64% depending on the model.

## Sources
- notes/items/arxiv-org-abs-2601-10343.md: OctoBench conflict results; project-doc checks are only 606 (9%) of the dataset's checks

## History
- 2026-11-17 b80: created from OctoBench
