---
name: Scanners missed a package-steering Skill; an adaptive patch evaded the flaggers
kind: finding
attached_to:
  - {to: test-defenses-against-adaptive-attackers, as: evidence+}
---
Three static scanners missed a package-steering Skill and one of four model auditors flagged it; a defense-aware re-optimization evaded both flagging tools at a 65.5% targeted rate on Qwen-Coder-7B.

## Sources
- notes/items/arxiv-org-abs-2605-09594.md: Sec. VIII; one model for the adaptive result

## History
- 2026-11-16 b67: created from Trust Me, Import This
