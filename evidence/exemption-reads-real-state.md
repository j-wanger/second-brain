---
name: A guard's exemption reads the real state
kind: technique
attached_to:
  - {to: guard-the-boundary-out-of-reach, as: technique}
---
Decide a guard's exemption from the world, not the command text: before a hard reset, run one status check and only warn when the working tree is clean.

## Sources
- notes/items/gh-devmortimer-pi-warden.md: cleanHardReset; read, not run

## History
- 2026-11-16 b36: created from pi-warden
- 2026-11-23 b177: text-classified-exemptions-let-edits-through (finding) attached to this technique
