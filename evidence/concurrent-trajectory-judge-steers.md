---
name: A second model judges the run as it goes and steers
kind: technique
attached_to:
  - {to: limits-outside-the-agent, as: technique}
---
A second model judges the recent trajectory window (every 10 requests, last 20_000 tokens) concurrently with the agent and passes or steers; its feedback arrives as escaped user-channel data under a random reference, so forged feedback is disowned.

## Sources
- sources/repos/pydantic__pydantic-ai.md: trajectory_judge capability; unmeasured

## History
- 2026-11-18 b150: created from the Pydantic AI repo study
