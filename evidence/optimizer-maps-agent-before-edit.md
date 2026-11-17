---
name: The optimizer maintains a map of the current agent before editing it
kind: technique
attached_to:
  - {to: label-each-text-with-its-role, as: technique}
---
Each round, generate a list of the parent's enabled plugins and their hooks, have the optimizer add what each plugin solves, its real capability, known failures and overlaps, and refuse evaluation without a written proposal.

## Sources
- sources/repos/HuangShengZeBlueSky__dsh-harness-evolution.md: loops/l45.py and prompts/L4-L5.md; the prompt says an auto-extracted hook list must not replace understanding (unmeasured)

## History
- 2026-11-17 b95: created from the dsh-harness-evolution repo study
