---
name: One subagent's large log read set it apart from the others
status: dropped
dropped_why: "verifier b114 (log 16051): whether keeping the subagent paid is the answer key's verdict on a planted example, so nothing measured supports the split paying; moved to fan-out-only-for-separable-work as an unmeasured line"
kind: finding
attached_to:
  - {to: fan-out-only-for-separable-work, as: evidence+}
---
In a planted example, one subagent read about 31,200 median input tokens per call (26k to 36k), 31% of subagent time at 12% of traces, against 1,000 to 3,000 for others; that unneeded read justified keeping it separate.

## Sources
- sources/repos/anthropics__single-agent-loop-kit.md: examples/support-desk PLAN.md and ANSWER-KEY.md; synthetic example built with known verdicts; the key says that if the log tool returned only ERR lines, the read would vanish and the verdict would be fold

## History
- 2026-11-17 b114: created from the single-agent-loop-kit repo study
- 2026-11-17 f-b114: dropped (verifier b114, log 16051): planted example, payoff not measured; moved to fan-out-only-for-separable-work as an Implementations line
