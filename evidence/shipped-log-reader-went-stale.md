---
name: A shipped session-log reader went stale as log formats changed
kind: finding
attached_to:
  - {to: check-the-scoring-instrument, as: evidence+}
---
A session-log reader shipped with an eval tool went stale as agent log formats changed: it missed calls made inside code-mode scripts and undercounted one agent's errors by a third; agents reading the current logs got both right.

## Sources
- sources/repos/nicobailon__skill-diet.md: README.md; the tool now has the agent read its own session logs

## History
- 2026-11-18 b144: created from the skill-diet repo
- 2026-11-18 f-b144: also attached as evidence- to keep-loaded-context-small (verifier b144, missed at log 19455): the same repository's earlier technique scripts-summarize-logs-for-agent had scripts read logs for the agent; the README now says shipped readers go stale and the agent reads its own logs
- 2026-11-19 b169: moved from keep-loaded-context-small to check-the-scoring-instrument (consolidation): stale log reader is a measurement instrument; arms are not standing context size
