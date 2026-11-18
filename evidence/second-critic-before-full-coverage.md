---
name: Full coverage needs a second, separate critic to find nothing
kind: technique
attached_to:
  - {to: independent-verifier, as: technique}
---
After each worker wave a fresh read-only critic returns missing units; full coverage is claimed only when a second, separate final critic also finds nothing, and a silent cap never counts as coverage.

## Sources
- notes/items/gh-cloudflare-security-audit-skill.md: HUNTING.md; written rules, unmeasured
- sources/repos/cloudflare__security-audit-skill.md: HUNTING.md; an early stop marks untouched units deferred and discloses the gap

## History
- 2026-11-16 b45: created from Cloudflare's security-audit skill
- 2026-11-17 b119: Sources line from the security-audit-skill repo study; statement unchanged
