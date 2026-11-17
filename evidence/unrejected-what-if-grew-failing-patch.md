---
name: A critic that let a speculative concern through grew a failing patch
kind: finding
attached_to:
  - {to: review-checks-correctness-not-need, as: evidence+}
---
The reviewer raised a speculative out-of-scope "what if" and the critic did not reject it; the reviewed 32-line patch failed where the zero-shot 24-line patch passed.

## Sources
- notes/items/arxiv-org-abs-2608-18167.md: one case (astropy-14182)

## History
- 2026-11-16 b64: created from Qiu and Gill's Adversarial Review paper
