---
name: Most holds by agent command guards were deletes of scratch files
kind: finding
attached_to:
  - {to: checks-judged-by-action, as: evidence+}
---
One agent guard held 817 of 184,249 judged calls; 632 holds (77%) were recursive deletes of scratch, and scratch-precision work did not bring the share down. In another guard, about 116 of 160 dangerous-command blocks were recursive deletes.

## Sources
- notes/items/gh-devmortimer-pi-warden.md: the guard's own field report; the second guard's count is a one-off scan of session files, mostly temp or scratch targets in 40 sampled sessions, not cross-checked

## History
- 2026-11-16 b36: created from pi-warden
