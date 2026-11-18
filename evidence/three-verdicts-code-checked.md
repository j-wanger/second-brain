---
name: Three finding verdicts whose shapes code checks
kind: technique
attached_to:
  - {to: quote-bound-judgment, as: technique}
---
Findings are confirmed, needs_validation or rejected. Code requires a confirmed one to carry an entrypoint-to-sink trace, an observed result and a remediation, with severity no higher than demonstrated impact; needs_validation carries no severity.

## Sources
- notes/items/gh-cloudflare-security-audit-skill.md: report-schema.json and validate-findings.cjs
- sources/repos/cloudflare__security-audit-skill.md: validate-findings.cjs rejects severity above demonstrated impact and any severity on needs_validation

## History
- 2026-11-16 b45: created from Cloudflare's security-audit skill
- 2026-11-17 b119: Sources line from the security-audit-skill repo study; statement unchanged
