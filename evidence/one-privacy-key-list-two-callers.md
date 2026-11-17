---
name: One privacy key list serves both the sanitizer and the upload gate
kind: technique
attached_to:
  - {to: keep-private-values-out-of-context, as: technique}
---
Keep one list of private keys that the sanitizer imports to drop keys and the upload endpoint imports as a read-only gate naming each offending path, so the two never drift apart.

## Sources
- notes/items/gh-uw-syfi-tracelab.md: scripts/trace_privacy.py; unmeasured

## History
- 2026-11-16 b47: created from the TraceLab repository study
