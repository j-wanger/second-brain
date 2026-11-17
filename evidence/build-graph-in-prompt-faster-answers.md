---
name: A precomputed build-and-test graph in the prompt sped structural answers
kind: finding
attached_to:
  - {to: precompute-before-the-question, as: evidence+}
---
With a deterministic build-and-test graph pasted into the prompt, coding agents' mean relative accuracy on structural questions rose 12.2%, time fell 53.9% and seconds per correct answer fell 57.8%, from baselines already at 80-99% on most repos.

## Sources
- notes/items/arxiv-org-abs-2601-10112.md: RIG; near-circular, since the prompt pastes what answers are scored against; 8 repos, 7 synthetic; manual runs, no significance test
- sources/repos/Greenfuze__Spade.md: analysis_v14.md; relative gains over 8 repos and 3 agents; benefit rose with repo complexity, R²=0.46

## History
- 2026-11-17 b74: created from RIG (2601.10112)
- 2026-11-17 b94: Sources line from the Spade repo note
