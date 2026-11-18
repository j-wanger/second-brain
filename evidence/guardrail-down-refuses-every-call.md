---
name: "A content-safety guardrail that is down refuses every model call"
kind: technique
attached_to:
  - {to: guard-fails-closed, as: technique}
---
Check every model call's prompt before it runs and its answer after. An unsafe verdict, a guardrail that does not answer, or a check that cannot be traced stops the step; an empty guardrail key means down, never off.

## Sources
- sources/repos/saphan-ai__proven.md: Proven internal/guardrail/wrap.go and ADR-0005; unmeasured

## History
- 2026-11-18 b154: created from the Proven repo study
