---
name: A turn usage total overstated context fill about fivefold
kind: finding
attached_to:
  - {to: one-fullness-measure-for-context-actions, as: evidence+}
---
One agent's turn usage record, which sums every request of the session, showed 175k context tokens when its last request was about 32k.

## Sources
- sources/repos/mattpocock__sandcastle.md: ADR 0023 and src/ContextWindow.ts; one observed case, reported by the maintainers

## History
- 2026-11-18 f-b139: created (verifier b139, log 19114): the 175k-versus-32k observation is a measured result about context-fill-from-last-call, moved off that technique's Sources line (owner ruling 2026-11-17)
