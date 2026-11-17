---
name: "Tasks declare hidden keys; the harness strips them"
kind: technique
attached_to:
  - {to: bound-eval-sandbox-by-information, as: technique}
---
Each task declares which fields are hidden ground truth; the harness strips them before anything reaches the agent and warns when a task declares none and has not opted out.

## Sources
- notes/items/gh-princeton-pli-hal-harness.md: hal/benchmarks/base_benchmark.py get_dataset; not run

## History
- 2026-11-16 b69: created from the HAL harness repo
