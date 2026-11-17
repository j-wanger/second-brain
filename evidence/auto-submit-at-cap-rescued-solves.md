---
name: Auto-submitting at the call cap supplied a large share of solves
kind: finding
attached_to:
  - {to: record-harness-version, as: evidence+}
---
Auto-submitting the agent's work at a 50-call cap rescued 24 of one model's 158 solves and 33 of another's 139; without it both solve rates would read roughly 9 to 13 points lower.

## Sources
- sources/repos/TransformerOptimus__superscout.md: SuperScout results, SWE-bench Pro Python 266 tasks; the cap was reached in 36.5% of one model's runs; absolute rates hold only for this capped, auto-submit tier

## History
- 2026-11-17 b107: created from the SuperScout repo study
