---
name: A fresh verifier is told to refute a candidate it did not write
kind: technique
attached_to:
  - {to: independent-verifier, as: technique}
---
Send each candidate to a fresh verifier whose prompt says it did not write it and should try to refute it; it gets the candidate and linked checks, never another verifier's conclusion.

## Sources
- notes/items/gh-cloudflare-security-audit-skill.md: VALIDATION-AND-REPORTING.md Phase 3
- sources/repos/cloudflare__security-audit-skill.md: VALIDATION-AND-REPORTING.md; the checking agent is never the one that found the candidate

## History
- 2026-11-16 b45: created from Cloudflare's security-audit skill
- 2026-11-17 b119: Sources line from the security-audit-skill repo study; statement unchanged
