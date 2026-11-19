---
name: Restricting agents to one code tool moved cost, not pass rate, and the sign varied
kind: finding
attached_to:
  - {to: agent-writes-programs-over-tools, as: mixed}
---
Restricting two coding agents to one execute_code tool left pass rate unchanged (NS in all four cells) while cache-adjusted cost moved -24.6% and -19.9% (significant), -6.7% and +14.4% (NS), by agent and benchmark.

## Sources
- sources/repos/hyang0129__onlycodes.md: paper outline, 05_results.md; 3 seeds per task and arm, 93 artifact and 100 SWE-bench tasks, one model per agent, cost cache-adjusted not billed; an earlier 12-task one-run pilot read the code-only arm as cheaper, a framing the repo marks superseded by these results

## History
- 2026-11-17 b131: created from the onlycodes repo study
- 2026-11-18 f-b131: Sources line names the superseded 12-task pilot, whose own finding file was dropped (verifier b131, log 18171)
- 2026-11-18 x: attached both for and against agent-writes-programs-over-tools; now one mixed attachment (owner ruling: mixed type)
