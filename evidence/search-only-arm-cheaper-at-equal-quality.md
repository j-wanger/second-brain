---
name: A search-only arm cost less where every arm scored full marks
kind: finding
attached_to:
  - {to: cost-beside-accuracy, as: evidence+}
---
On 5 code comprehension tasks all three configurations scored 5/5, but the arm with local source hidden and only remote search cost $1.20 and 46 calls against $2.25 and 84 for the baseline: 47% cheaper, 34% faster.

## Sources
- sources/repos/sjarmak__codeprobe.md: docs/investigations/codeprobe-jf28/3way-sweep.md; single repeat; quality saturated, so only cost and tool use vary; on longer coding tasks the same tool cost more

## History
- 2026-11-18 b155: created from the codeprobe repo study
