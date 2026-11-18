---
name: The early-stop threshold traded savings against score deviation monotonically
kind: finding
attached_to:
  - {to: early-stop-pays-above-break-even, as: evidence+}
---
On SWE-bench Verified, a 0.75 stop threshold cut 63.4% of steps and 81.5% of input tokens at 4.1 pp resolve-rate deviation; 0.97 cut 16.6% of steps at 0.6 pp.

## Sources
- sources/repos/inphotoo__earlyeval.md: README threshold sweep; 16 agents, one scaffold, leave-one-agent-out

## History
- 2026-11-17 b132: created from the EarlyEval repository
