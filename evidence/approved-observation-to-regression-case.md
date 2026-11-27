---
name: "Real use becomes a regression case once confirmed"
kind: technique
attached_to:
  - {to: bad-runs-become-regression-cases, as: technique}
---
Capture real skill use as observations and keep each as a candidate regression case now. Treat it as established only once the failure is confirmed and its expected outcome is grounded in the requirements; per-case user approval is optional.

## Sources
- notes/items/gh-alibaba-skill-up.md: skills/skill-upper/references/observations.md and the Codex and DSH plugins
- sources/repos/alibaba__skill-up.md: observation feedback loop; explicit or instrumented attribution only, candidates need approval and maintainer expectations before gating
- sources/repos/jameskomo__config-drift-checker.md: docs/eval-format-and-runner.md case-miner; missed triggers are marked by a later user correction within 3 turns, cases are anonymised and staged outside the eval dir until a person accepts them; unmeasured

## History
- 2026-11-17 b81: created from Alibaba's skill-up
- 2026-11-17 b112: Sources line from the skill-up repo study
- 2026-11-24 b182: Sources line from the config-drift-checker repo study; statement unchanged
- 2026-11-27 evaluation closeout: statement and display name revised per evaluation/1 (sources/owner/2026-11-26-walkthrough-evaluation-1-cases-and-checks.md; review/evaluation-1-idea-rewordings-2026-11-26.md); Atlas recording at the evaluation theme closeout.
