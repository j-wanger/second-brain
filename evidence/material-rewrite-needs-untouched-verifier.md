---
name: A material rewrite is verified by an agent that touched nothing earlier
kind: technique
attached_to:
  - {to: independent-verifier, as: technique}
---
If a final verifier proposes a stronger verdict or a material rewrite, a third agent that touched nothing earlier verifies the replacement, and the validators re-run after every applied change.

## Sources
- notes/items/gh-cloudflare-security-audit-skill.md: VALIDATION-AND-REPORTING.md Phase 5

## History
- 2026-11-16 b45: created from Cloudflare's security-audit skill
