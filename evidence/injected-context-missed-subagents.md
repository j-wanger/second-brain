---
name: Context injected into the parent often did not reach sub-agents
kind: finding
attached_to:
  - {to: guard-survives-runtime-change, as: evidence+}
---
In live tests of three harnesses, context injected into the parent did not reach some sub-agents: one's sub-agents lacked appended prompt sections, another's delegated agents fired no hooks yet inherited steering files, a third's dynamic agents lacked the workspace hook.

## Sources
- sources/repos/aerovato__operator-memory.md: Claude Code, Kiro and Antigravity injection guides; one version each; the Kiro guide says results hold for the tested runtime only

## History
- 2026-11-17 b110: created from the operator-memory repo study
