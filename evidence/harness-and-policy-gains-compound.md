---
name: Tuning harness and model together beat either alone
kind: finding
attached_to:
  - {to: scaffolding-expires-with-the-model, as: evidence+}
---
On one 35B coding model (avg@3), base scored 57.8, harness search alone 60.1, RL alone 61.9 and alternating both 64.8; cross-pairing gave harness +3.5, policy +3.4 and both +8.5.

## Sources
- notes/items/arxiv-org-abs-2610-22791.md: Tables 1 and 3; 2 rounds, 1 base model, no compute or spend reported, many gaps within about 1 point of reported standard deviations; a fixed search set cost 1.5 points against one evolved from never-solved tasks; the premise is that a harness tuned for one checkpoint goes stale once the model is retrained; winning mechanisms were event-timed guards (budget warning, empty-patch guard, delayed first submission)
- sources/repos/MSR-Orchard__Self-HPO.md: repo README: seed 57.8, policy proposing its own harness 64.8, a stronger outside proposer 66.3; no run counts or harness-versus-RL split

## History
- 2026-11-16 b18: created from Self-HPO
- 2026-11-17 b98: Sources line from the Self-HPO repo study
