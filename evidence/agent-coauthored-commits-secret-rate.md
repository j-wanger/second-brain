---
name: Agent co-authored commits held secrets more often per commit, a confounded gap
status: dropped
kind: finding
attached_to:
  - {to: keep-private-values-out-of-context, as: evidence+}
---
In 2025 public commits, 3.2% of commits co-authored by one coding agent contained a secret against 1.5% of all commits; those commits were about 2x larger, and by December the rate matched the human baseline.

## Sources
- notes/items/blog-gitguardian-com-the-state-of-secrets-sprawl-2026.md: vendor report pp. 14-16; per-commit unit, so per line the gap may be near baseline (the note's inference); no control for project type, no intervals; the vendor sells a scanner

## History
- 2026-11-16 b63: created from GitGuardian's 2026 secrets sprawl report
- 2026-11-17 f-b63: dropped (verifier b63, log 9750): nothing in the source ties the leaked secrets to values in an agent's context, and the per-commit gap is confounded and closed by December, so it supports no idea in the store; not attached elsewhere
