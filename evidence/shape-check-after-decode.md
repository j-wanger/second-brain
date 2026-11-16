---
name: Check an answer's shape after it decodes
aliases: [required top-level key, out-of-enum is unverified]
kind: technique
attached_to:
  - {to: grader-surfaces-uncertainty, as: technique}
---
After decoding a structured answer, require the expected top-level key, because another shape decodes to an empty list and reads as no problems. Map a verdict word outside the allowed set to unverified.

## Sources
- notes/items/gh-umputun-revmux.md: revmux's answered and known checks

## History
- 2026-11-16 b8: created from revmux
