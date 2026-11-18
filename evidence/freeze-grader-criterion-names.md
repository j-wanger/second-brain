---
name: Freeze the grader's criterion names after its first pass
kind: technique
attached_to:
  - {to: independent-verifier, as: technique}
---
Send a rubric grader the request plus only the newest 30 messages, each capped at 4_000 characters. Freeze the criterion names it lists first and replay them on later passes, so the criterion set cannot shrink across revisions.

## Sources
- sources/repos/langchain-ai__deepagents.md: rubric.py and the middleware catalog; names only, not verdicts, are replayed so a later grader is not primed; the authors say it does not make the first decomposition complete; unmeasured

## History
- 2026-11-18 b137: created from the deepagents repo study
