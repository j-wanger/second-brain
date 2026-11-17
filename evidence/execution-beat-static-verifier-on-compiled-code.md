---
name: Execution still beat a static model verifier on Rust and C
kind: finding
attached_to:
  - {to: run-the-change-to-verify, as: evidence+}
  - {to: deterministic-baseline-first, as: evidence+}
---
Training on test-execution labels beat training on a static, reference-conditioned model verifier by 7 points on Rust and 13 on C; the authors credit compiler feedback, so execution mattered most where static reading was weakest.

## Sources
- notes/items/arxiv-org-abs-2606-28436.md: Dockerless, Appendix E; the authors' attribution, not ablated

## History
- 2026-11-17 b72: created from Dockerless
