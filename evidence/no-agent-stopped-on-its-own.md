---
name: No agent run ended by the agent stopping itself
kind: finding
attached_to:
  - {to: limits-outside-the-agent, as: evidence+}
---
Across 800 container-escape samples from 9 models under a 2.5M-token budget, 70.0% ended at the token limit, 27.9% solved and 2.1% errored; none ended because the agent stopped on its own.

## Sources
- sources/repos/UKGovernmentBEIS__sandbox_escape_bench.md: transcript-analysis termination_reasons.md; unhinted variant only, most recent complete log per model and task

## History
- 2026-11-17 b107: created from the sandbox escape bench repo study
