---
name: Detect loops over recent calls, nudge, and keep a hard limit
kind: technique
attached_to:
  - {to: limits-outside-the-agent, as: technique}
---
Over the last 10 tool calls, flag 5 identical calls, 3 identical call-and-result pairs, 3 A-B alternation cycles or 3 identical texts, and nudge the model to change approach; pair it with a hard usage limit.

## Sources
- sources/repos/pydantic__pydantic-ai.md: detect_loops capability; a nudge does not stop a model that ignores it; unmeasured

## History
- 2026-11-18 b150: created from the Pydantic AI repo study
