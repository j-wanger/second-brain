---
name: Close stdin and time-limit every sandbox command
kind: technique
attached_to:
  - {to: limits-outside-the-agent, as: technique}
---
Run every sandbox command with stdin closed and under a per-command timeout (300s), and on a kill return a message saying so and asking for a form that terminates, instead of empty output.

## Sources
- sources/repos/cooperbench__CooperBench.md: environments/modal.py; the longest real command observed was about 104s; unmeasured after the fix

## History
- 2026-11-17 b120: created from the CooperBench repo study
