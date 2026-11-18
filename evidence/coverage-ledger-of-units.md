---
name: Track coverage in a code-validated ledger of stable units
kind: technique
attached_to:
  - {to: completeness-query-before-work, as: technique}
---
Seed a coverage ledger of stable units (surface by boundary by attack class), each with a status, owner, reviewed paths and checks; a code validator enforces the rules, such as a covered unit listing paths and checks.

## Sources
- notes/items/gh-cloudflare-security-audit-skill.md: coverage-ledger.json and validate-coverage-ledger.cjs
- sources/repos/cloudflare__security-audit-skill.md: validate-coverage-ledger.cjs requires owner, reviewed paths and checks on a covered unit; an invalid ledger cannot drive another assignment

## History
- 2026-11-16 b45: created from Cloudflare's security-audit skill
- 2026-11-17 b119: Sources line from the security-audit-skill repo study; statement unchanged
