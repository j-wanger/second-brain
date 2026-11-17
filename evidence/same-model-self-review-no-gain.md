---
name: Same-model self-review gave no gain on code tasks
kind: finding
attached_to:
  - {to: self-correction-needs-external-signal, as: evidence+}
---
On 105 LiveCodeBench tasks, zero-shot, Self-Refine and a same-model single reviewer each scored 77%; a fresh critic auditing the reviewer reached 87%, multi-agent review 82%.

## Sources
- notes/items/arxiv-org-abs-2608-18167.md: single runs; adversarial review over multi-agent is about 5 of 105 tasks, sign test p = 0.0625 at best

## History
- 2026-11-16 b64: created from Qiu and Gill's Adversarial Review paper
