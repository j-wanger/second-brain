---
name: Stopping runs early saved more tokens than steps
status: dropped
kind: finding
attached_to:
  - {to: early-stop-pays-above-break-even, as: evidence+}
---
Halting eval runs once the outcome was predictable cut 26.0% of steps but 32.7% of input tokens on SWE-bench Verified, with 1.1 pp resolve-rate deviation; the cut falls on the long late tail where each step costs most.

## Sources
- sources/repos/inphotoo__earlyeval.md: README table at threshold 0.95, leave-one-agent-out, 16 agents, one scaffold, seed 42; token savings exceeded step savings on every benchmark listed

## History
- 2026-11-17 b132: created from the EarlyEval repository
- 2026-11-18 f-b132: dropped (verifier b132, log 18254): a rival finding for a result outcome-prediction-cut-eval-steps already holds from the same work (13-26% of steps, 33-44% of input tokens)
