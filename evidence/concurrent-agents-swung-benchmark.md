---
name: Benchmarks swung with other agents running on the machine
kind: finding
attached_to:
  - {to: small-gaps-need-intervals, as: evidence+}
---
Readings taken while other agents shared the machine swung from +4% to -4% on one comparison, above the roughly 3% noise floor on mid and large repositories; the rule is one run at a time on an idle machine.

## Sources
- sources/repos/webpro-nl__knip.md: .agents/PERFORMANCE.md; run, machine and agent counts not given

## History
- 2026-11-18 b163: created from a second knip repo study; noise from concurrent agents on a shared machine
