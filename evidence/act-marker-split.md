---
name: Mark wiring and acting apart, and split results by acted tasks
kind: technique
attached_to:
  - {to: separate-retrieval-from-use, as: technique}
---
Log one marker proving a mechanism is wired and another only when it actually changes the run; split gains and losses into acted and not-acted tasks, treating not-acted differences as sampling noise.

## Sources
- notes/items/arxiv-org-abs-2610-22791.md: record_result.py; promotion needs the mechanism to have acted at least once, but rests on one run and a 1-point margin with an exact McNemar p computed and unused (the case to avoid)
- sources/repos/MSR-Orchard__Self-HPO.md: repo: the gate's text calls not-acted gains and losses mostly run-to-run sampling variation
- sources/repos/anthropics__skills.md: eval-hillclimb.md: probe that the mechanism takes effect end to end, then track how often it fires as its own column beside the score

## History
- 2026-11-16 b18: created from Self-HPO
- 2026-11-17 b98: Sources line from the Self-HPO repo study
- 2026-11-17 b114: Sources line from the anthropics/skills repo study
