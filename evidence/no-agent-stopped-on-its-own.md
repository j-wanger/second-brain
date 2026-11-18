---
name: No agent run ended by the agent stopping itself
status: dropped
dropped_why: "verifier b107 (log 15369): the failing runs were prompted to continue 14,497 times, so no run ending by the agent's own stop reflects the harness loop, not open-ended spend without an outside limit"
kind: finding
attached_to:
  - {to: limits-outside-the-agent, as: evidence+}
---
Across 800 container-escape samples from 9 models under a 2.5M-token budget, 70.0% ended at the token limit, 27.9% solved and 2.1% errored; none ended because the agent stopped on its own.

## Sources
- sources/repos/UKGovernmentBEIS__sandbox_escape_bench.md: transcript-analysis termination_reasons.md; unhinted variant only, most recent complete log per model and task

## History
- 2026-11-17 b107: created from the sandbox escape bench repo study
- 2026-11-17 f-b107: dropped (verifier b107, log 15369): the same source shows failing runs got 14,497 continue prompts, so the termination breakdown is a property of the harness loop and does not support limits-outside-the-agent; the continue-prompt result is held as continue-prompts-only-on-failures
