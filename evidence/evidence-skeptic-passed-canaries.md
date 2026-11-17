---
name: An evidence-cited skeptic refuted planted false findings and kept real ones
status: dropped
kind: finding
attached_to:
  - {to: measure-checker-on-a-panel, as: evidence+}
---
A third-party evidence-cited skeptic logged 97 agree and 1 evidence disagreement over 74 judge-confirmed findings, at about 50k tokens per finding; its canary run refuted 4 of 4 planted false findings and confirmed 4 of 4 real ones.

## Sources
- notes/items/arxiv-org-abs-2608-18167.md: third-party repo read through the API only; small canary set

## History
- 2026-11-16 b64: created from Qiu and Gill's Adversarial Review paper
- 2026-11-17 f-b64: dropped (verifier b64, log 9896): a checker scoring 4 of 4 on its own planted panel is an instance of the technique uncited-disagreement-downgraded, already on measure-checker-on-a-panel, not evidence that one-reference scoring overrates a checker
