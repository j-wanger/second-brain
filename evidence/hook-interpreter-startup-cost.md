---
name: A hook that starts an interpreter on every call costs tens of milliseconds
kind: finding
attached_to:
  - {to: deterministic-baseline-first, as: evidence+}
---
Per shell call, a pure-bash hook prefilter took 11.2 ms against 35.6 ms for the full Python path (n=100), and a hook spawning python3 unconditionally cost about 65 ms, which got a secret-scan hook removed.

## Sources
- sources/repos/tillmeier__claude-code-guardrails.md: docs/git-staging-safety.md; one arm64 Mac, system Python 3.9, sequential runs; numbers track interpreter start-up

## History
- 2026-11-18 b159: created from the claude-code-guardrails repo study
