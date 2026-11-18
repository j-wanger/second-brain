---
name: Oversized tool results come back as a valid JSON envelope
kind: technique
attached_to:
  - {to: tool-output-states-its-limits, as: technique}
---
Return a tool result over a character cap (default 24_000 characters) as valid JSON stating it was truncated, its original size, a preview weighted to the head with some tail, and a hint to use a narrower or offset-bounded query.

## Sources
- sources/repos/rsanayei__Sauron.md: verifier tools.py; three quarters of the preview goes to the head; unmeasured

## History
- 2026-11-18 b153: created from the Sauron repo study
