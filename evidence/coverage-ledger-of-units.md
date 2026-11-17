---
name: Track coverage in a code-validated ledger of stable units
kind: technique
attached_to:
  - {to: completeness-query-before-work, as: technique}
---
Seed a coverage ledger of stable units (surface by boundary by attack class), each with a status, owner, reviewed paths and checks; a code validator enforces the rules, such as a covered unit listing paths and checks.

## Sources
- notes/items/gh-cloudflare-security-audit-skill.md: coverage-ledger.json and validate-coverage-ledger.cjs

## History
- 2026-11-16 b45: created from Cloudflare's security-audit skill
