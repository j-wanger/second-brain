---
name: Retry a model call only on transient statuses
kind: technique
attached_to:
  - {to: retry-only-on-the-cause, as: technique}
---
Retry a harness's model calls only on transient statuses (408, 409, 425, 429, 500, 502, 503, 504) with capped exponential backoff and jitter, up to 6 retries; fail other client errors at once.

## Sources
- sources/repos/cryer__agent-eval.md: retry.py; parallel runs slow down rather than fail; unmeasured
- sources/repos/langchain-ai__langgraph.md: _retry.py; node retries default to 3 attempts, 0.5 s first interval, 2.0 backoff with jitter, retrying connection and 5xx errors but not ValueError or TypeError; unmeasured

## History
- 2026-11-17 b120: created from the agent-eval repo study
- 2026-11-18 b137: Sources line from the langgraph repo study
