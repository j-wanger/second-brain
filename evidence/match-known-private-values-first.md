---
name: Match known private values exactly before falling back to patterns
kind: technique
attached_to:
  - {to: keep-private-values-out-of-context, as: technique}
---
Seed a redactor with real values from the owner's own data (databases, fixtures, schema annotations, git author and co-author fields) and match them exactly, including JSON-escaped, URL-encoded and NFD forms; regex patterns come second.

## Sources
- notes/items/gh-lemonadesaltbagel-veil.md: veil's known-value detector and git source; bots and AI co-authors are skipped
- notes/items/blog-gitguardian-com-the-state-of-secrets-sprawl-2026.md: before copy-out of a sandbox holding a live model API key, exact-match the injected key values against every copied-out file and record; no pattern library, no false positives (proposed, not built)
- notes/items/gh-gitleaks-gitleaks.md: the note's proposal: for a sandbox's known keys, search copy-out and transcript for each value plus its base64, hex and percent-encoded forms
- sources/repos/enes-alatas__spool.md: the output redactor matches each held secret plus its hex (both cases), percent-encoded and base64 forms, base64 at all three alignments, since encoding is a steered agent's first try

## History
- 2026-11-16 b46: created from veil
- 2026-11-16 b63: Sources line from GitGuardian's 2026 secrets sprawl report
- 2026-11-16 b68: Sources line from gitleaks
- 2026-11-17 b123: Sources line from the spool repo study
