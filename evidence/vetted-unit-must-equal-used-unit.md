---
name: "Refuse to use a skill file whose hash differs from the vetted one"
kind: technique
attached_to:
  - {to: bind-check-to-hash, as: technique}
---
Hash each skill file as it is written to the registry and refuse to proceed unless the hash matches the candidate digest in its admission record, so the unit that was vetted is the unit that is used.

## Sources
- sources/repos/veriker__admit-only-what-rederives.md: exp4/registry.py (unmeasured)

## History
- 2026-11-18 b162: created from a second admit-only-what-rederives note
