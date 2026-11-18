---
name: One self-evolving memory method scored below the agent with no learned state
kind: finding
attached_to:
  - {to: memory-can-raise-task-outcomes, as: evidence-}
---
On a hidden-rule curriculum, one self-evolving memory method (ReasoningBank) scored below the frozen agent with no learned state on both base models: 33.5 against 47.8, and 24.8 against 32.5.

## Sources
- sources/repos/yausankit__clr-bench.md: README results table, average test accuracy over levels 1-4 and 20 chains; one run per condition apparently

## History
- 2026-11-18 b164: created from the CLR-Bench repo study
