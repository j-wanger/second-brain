---
name: A regex scorer gave wrong first scores until it was changed
kind: finding
attached_to:
  - {to: check-the-scoring-instrument, as: evidence+}
---
In a skill eval scored by regex, the first scores were wrong, 21/36 for both versions, until the scorer changed; regex scoring was the main error source.

## Sources
- notes/items/gh-nicobailon-skill-diet.md: PR #2

## History
- 2026-11-16 b37: created from skill-diet
