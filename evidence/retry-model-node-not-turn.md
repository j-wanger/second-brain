---
name: Retry the model call, not the whole agent turn
kind: technique
attached_to:
  - {to: retry-only-on-the-cause, as: technique}
---
Wrap retries of transient provider failures around the model call only, not the whole agent turn, so completed tool calls are not run again. When the retry budget runs out, fail; never return the error text as a model answer.

## Sources
- sources/repos/langchain-ai__deepagents.md: model_retry.py; contrasted with a runner that retries the whole graph invocation and can replay work already begun; unmeasured

## History
- 2026-11-18 b137: created from the deepagents repo study
