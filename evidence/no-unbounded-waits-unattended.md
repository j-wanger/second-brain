---
name: An unattended harness puts a deadline on every wait
kind: technique
attached_to:
  - {to: limits-outside-the-agent, as: technique}
---
Give every wait a deadline (first byte, idle stream, progress) and cap retries with backoff. Deny questions to the absent user at once, as a tool result saying what to do instead; an overlong shell command becomes a background job.

## Sources
- notes/items/nullprogram-com-blog-2026-10-31.md: Prospero, src/engine.cpp and src/tools.cpp; idle stream 90 s, progress 600 s, at most 10 retries, shell timeout 120 s by default; unmeasured
- notes/items/linear-app-blog-ci-bottleneck-reworked.md: a custom checkout aborts a stalled fetch after about 30 s and retries with backoff, built after real stalls on new runners
- notes/items/linear-app-now-ci-bottleneck-reworked.md: git low-speed limits plus retry with backoff abort a stalled fetch after about 30 s
- notes/items/gh-nodejs-node-pull-63361.md: the note's warning on a Node PR: its new readiness wait has no deadline, so a missed write becomes a silent 120 s runner timeout with no named cause
- sources/repos/langchain-ai__open-swe.md: a 900-second model-call deadline; unmeasured

## History
- 2026-11-16 b24: created from Prospero
- 2026-11-16 b39: Sources line added from Linear's CI post (blog notes)
- 2026-11-16 b39: Sources line added from the second Linear note
- 2026-11-17 b68: Sources line from Node PR 63361
- 2026-11-18 b137: Sources line from the open-swe repo study
