---
name: Fail over to another model provider on server errors, with a breaker
kind: technique
attached_to:
  - {to: retry-only-on-the-cause, as: technique}
---
On a 500, 502 or 503 from the model provider, try fallback providers in order; after 3 consecutive failures a circuit breaker skips the primary for 60 s.

## Sources
- sources/repos/THU-Agent__continual-harness-evolution.md: AHE llm_failover.py middleware; listed exception types also trigger failover; unmeasured

## History
- 2026-11-17 b106: created from the continual-harness-evolution repo
