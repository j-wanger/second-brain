---
name: A cascade's replayed gain assumed a perfect verifier
kind: finding
attached_to:
  - {to: coverage-then-selection, as: evidence+}
---
Replayed over a cleaned 176-task matrix, a verify-and-escalate cascade scored 73.30 against 63.64 for always-Opus (oracle 78.98), with 2.66 model attempts per task; it stopped on the cached hidden-test label, so assumed a perfect verifier.

## Sources
- sources/repos/alphaXiv__agent-as-a-router-c4474ce1.md: ood176 baseline table and ood_metrics.json; one replay on cached scores, no model re-run; 29 escalations, 86.72 USD in total; the cleaned matrix differs from the paper snapshot (router-ood-gain-from-grader-cascade)

## History
- 2026-11-17 b112: created from the agent-as-a-router repo study
