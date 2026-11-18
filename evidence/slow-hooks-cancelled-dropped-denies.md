---
name: Under load the harness cancelled slow hooks and dropped their denies
kind: finding
attached_to:
  - {to: guard-fails-closed, as: evidence+}
---
Under concurrent tool calls, a coding harness cancelled pre-tool hooks at their timeout, so a deny silently vanished. The worst ordinary decision took about 2.0 s, rising to about 8.7 s with 7 parallel sessions.

## Sources
- sources/repos/nirecom__agents.md: hooks/lib/decision-time-limit.js, docs/history.md; hooks now ask after 10 s, before the 15 s kill; the margin is estimated, the original dialog was not reproduced on the final code

## History
- 2026-11-18 b144: created from the nirecom/agents repo
