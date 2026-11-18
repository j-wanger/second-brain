---
name: Stripping the agent's old reasoning broke runs
kind: finding
attached_to:
  - {to: keep-own-reasoning-in-turn-history, as: evidence+}
---
A pruning variant that removed the agent's reasoning from old messages but kept tool outputs failed both test instances (0/2), turning a resolved instance into a patch with 590 pass-to-pass regressions.

## Sources
- sources/repos/pepealonso95__TDAD.md: EXPERIMENTS.md and RESEARCH_SUMMARY.md; 2 instances, single run; one instance is called highly stochastic elsewhere

## History
- 2026-11-18 b148: created from the TDAD repo study
