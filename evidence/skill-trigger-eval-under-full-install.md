---
name: Measure a skill's triggering under the full installed list
kind: technique
attached_to:
  - {to: tool-interface-is-context, as: technique}
---
Test a skill's description by running paraphrased queries headless, one turn in plan mode, from a neutral directory with the full installed skill list; score the first skill call as trigger, confusion or miss.

## Sources
- sources/repos/wanshuiyin__Auto-claude-code-research-in-sleep.md: tools/meta_opt/trigger_eval.py; unmeasured

## History
- 2026-11-18 b163: created from a second ARIS repo study; skill trigger tests under realistic conditions
- 2026-11-19 b169: moved from keep-loaded-context-small to tool-interface-is-context (consolidation): evaluates description routing on paraphrased queries
