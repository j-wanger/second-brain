---
name: Cut task, patch and test output for the reflector but keep the trace
kind: technique
attached_to:
  - {to: assemble-one-shot-prompt-by-part, as: technique}
---
When feeding coding-agent rollouts to a reflector, cut the problem statement to 200 characters, the patch to 500 and long test output to its first and last 500, but pass the agent trace whole.

## Sources
- sources/repos/gepa-ai__gepa.md: src/gepa/gskill/gskill/swe_fitness_fn.py; unmeasured

## History
- 2026-11-17 b127: created from the GEPA repo study; halve-trace-caps-before-dropping-examples cuts tool results inside the trace instead
- 2026-11-19 b169: moved from keep-loaded-context-small to assemble-one-shot-prompt-by-part (consolidation): per-part budgets of one reflector call
