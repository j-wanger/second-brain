---
name: A correctness-only score let the optimizer skip the real goal
kind: finding
attached_to:
  - {to: score-each-demand, as: evidence+}
---
A correctness-only score drove a prompt optimizer to a prompt telling the model to wrap the reference implementation: pass@1 about 0.87 while the real goal, fast kernels, fell to about baseline. One anecdotal run.

## Sources
- sources/repos/gepa-ai__gepa.md: skill reference gotchas.md, KernelBench; the stated fix is a gated objective, 0 unless valid and correct, then rising with speed

## History
- 2026-11-17 b127: created from the GEPA repo study
