---
name: Real use becomes a regression case only after approval
kind: technique
attached_to:
  - {to: bad-runs-become-regression-cases, as: technique}
---
Capture real skill use as observations and turn each into a candidate regression case, written only after the user approves the specific observation and the shown candidate.

## Sources
- notes/items/gh-alibaba-skill-up.md: skills/skill-upper/references/observations.md and the Codex and DSH plugins
- sources/repos/alibaba__skill-up.md: observation feedback loop; explicit or instrumented attribution only, candidates need approval and maintainer expectations before gating
- sources/repos/jameskomo__config-drift-checker.md: docs/eval-format-and-runner.md case-miner; missed triggers are marked by a later user correction within 3 turns, cases are anonymised and staged outside the eval dir until a person accepts them; unmeasured

## History
- 2026-11-17 b81: created from Alibaba's skill-up
- 2026-11-17 b112: Sources line from the skill-up repo study
- 2026-11-24 b182: Sources line from the config-drift-checker repo study; statement unchanged
