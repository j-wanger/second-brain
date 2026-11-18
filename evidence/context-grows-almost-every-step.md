---
name: "Agent context grew on almost every step and rarely shrank"
kind: finding
attached_to:
  - {to: keep-loaded-context-small, as: evidence+}
---
In real sessions context grew on 99.59% of Claude Code steps and 97.18% of Codex steps, about 1.8k tokens per growing step; reductions were rare (0.34% Claude, 2.81% Codex).

## Sources
- sources/repos/uw-syfi__TraceLab.md: artifacts/session/total_input_growth; released trace only

## History
- 2026-11-18 b162: created from the TraceLab repo study; what is carried each turn accumulates unless something removes it
