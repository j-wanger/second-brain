---
name: Record which kind of rerun turned a failure green
kind: technique
attached_to:
  - {to: retry-only-on-the-cause, as: technique}
---
Keep one field per flake record naming which kind of rerun turned the failure green, and try a cheaper retry only if the records show it would suffice.

## Sources
- notes/items/cs-cornell-edu-legunsen-pubs-belletal18deflaker-pdf.md: proposed by the note from the rerun study (unmeasured)

## History
- 2026-11-16 b12: created from DeFlaker
