---
name: Multi-task search beat dedicated single-task reruns on picked problems
kind: finding
attached_to:
  - {to: optimize-related-tasks-together, as: evidence+}
---
On KernelBench, a multi-task search converged faster and solved more problems at every speedup threshold than dedicated single-task reruns, but only the 10 problems where multi-task did best were rerun.

## Sources
- sources/repos/gepa-ai__gepa.md: optimize-anything blog post; the 10 problems were picked where multi-task mode did best, so selection favours it; gpt-5 proposer, V100; numbers only in figures

## History
- 2026-11-17 f-b127: created (verifier b127, missed GEPA item 16), with the selection bias the source states
