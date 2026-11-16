---
name: Pause on auth and quota errors, retry only server errors
kind: technique
attached_to:
  - {to: retry-only-on-the-cause, as: technique}
---
A metering proxy classifies provider errors: it pauses at once on 401, 402 and 429, and retries 5xx errors three times.

## Sources
- notes/items/gh-twaldin-hone.md: hone trusted/proxy; read, not run

## History
- 2026-11-16 b24: created from hone
