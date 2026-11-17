---
name: A labelled replay showed a reworked gate cut redundant denials and bypasses
kind: finding
attached_to:
  - {to: measure-checker-on-a-panel, as: evidence+}
---
Replaying 20 labelled scenarios (184 hook calls), a reworked edit gate cut denials from 157 to 132, redundant denials from 38 to 0 and must-deny bypasses from 8 to 0, while fresh-process median latency rose from 11.58 to 23.68 ms.

## Sources
- sources/repos/affaan-m__ECC.md: docs/gateguard/evaluation.md; corpus labelled by the gate's authors; measures which questions the gate asks, not whether agents change

## History
- 2026-11-17 b110: created from the ECC repo study
