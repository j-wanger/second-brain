---
name: Discard malformed agent output and re-run, never repair it
kind: technique
attached_to:
  - {to: answers-code-reads-go-through-typed-tools, as: technique}
---
A verifier must return one JSON object; malformed or prose-wrapped output is discarded, never repaired, and a fresh verifier re-runs it.

## Sources
- notes/items/gh-cloudflare-security-audit-skill.md: VALIDATION-AND-REPORTING.md Phase 3
- notes/items/gh-codeintegrity-ai-mutahunter.md: Mutahunter sends YAML parse failures to a second model call to fix the format, which hides generator failures (the case to avoid)
- sources/repos/codeintegrity-ai__mutahunter.md: a YAML parse failure goes back to the model with the parser error, up to 2 retries, then falls back to an empty result (the case to avoid)

## History
- 2026-11-16 b45: created from Cloudflare's security-audit skill
- 2026-11-17 b70: Sources line added, from Mutahunter
- 2026-11-17 b119: Sources line from the Mutahunter repo; statement unchanged
