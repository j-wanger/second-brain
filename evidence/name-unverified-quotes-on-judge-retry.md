---
name: On a judge retry, name the quotes that failed verification
kind: technique
attached_to:
  - {to: quote-bound-judgment, as: technique}
  - {to: feedback-names-the-failure, as: technique}
---
Check each quote a model judge cites against the exact material it was shown; when any fail, retry with text naming the exact spans that failed, since a judge re-reading an identical prompt fabricated again.

## Sources
- sources/repos/abundant-ai__swe-marathon.md: scripts/audit_common.py unsupported_quotes and the corrective retry text; the repeat fabrication is an observation in a code comment, not counted

## History
- 2026-11-17 b110: created from the swe-marathon repo study
