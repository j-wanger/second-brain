---
name: Meter every model call in one model wrapper
kind: technique
attached_to:
  - {to: check-the-scoring-instrument, as: technique}
---
Count tokens in a wrapper around the model that fires a usage callback after every request, streamed ones once complete, so orchestrator turns, sub-agent runs and tool follow-ups are all metered in one place; callback errors are logged, never raised.

## Sources
- sources/repos/kayba-ai__agentic-context-engine.md: ace/core/metered_model.py (unmeasured)

## History
- 2026-11-17 b134: created from the Agentic Context Engine repo study
