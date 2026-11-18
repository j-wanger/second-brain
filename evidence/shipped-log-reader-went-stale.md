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
