---
name: Discard malformed agent output and re-run, never repair it
kind: technique
attached_to:
  - {to: answers-code-reads-go-through-typed-tools, as: technique}
---
A verifier must return one JSON object; malformed or prose-wrapped output is discarded, never repaired, and a fresh verifier re-runs it.

## Sources
- notes/items/gh-cloudflare-security-audit-skill.md: VALIDATION-AND-REPORTING.md Phase 3

## History
- 2026-11-16 b45: created from Cloudflare's security-audit skill
