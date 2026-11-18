---
name: Three stdin-blocked calls took over two hours
kind: finding
attached_to:
  - {to: limits-outside-the-agent, as: evidence+}
---
In one 27-pair run, three commands blocked on stdin consumed 3553s, 2353s and 2200s, 2.25 hours in all, against a median tool call of 0.4s.

## Sources
- sources/repos/cooperbench__CooperBench.md: CHANGELOG.md; one run

## History
- 2026-11-17 b120: created from the CooperBench repo study
