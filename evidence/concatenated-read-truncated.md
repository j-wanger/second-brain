---
name: Joining files into one read hit output truncation and cost turns
kind: finding
attached_to:
  - {to: tool-interface-is-context, as: evidence+}
---
A headless orchestrator joined several large files into one cat call, hit the harness's output truncation and re-read files, one three times, spending twelve turns on what was planned as two reads.

## Sources
- sources/repos/EveryInc__compound-engineering-plugin.md: one run, and the baseline run showed the same pattern; the proposed fix, one reference per read call, is unmeasured

## History
- 2026-11-17 b93: created from the compound-engineering plugin repo study
