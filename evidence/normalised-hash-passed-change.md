---
name: Hashing normalised text let a changed file pass
kind: finding
attached_to:
  - {to: bind-check-to-hash, as: evidence+}
---
Staging hashed text after CRLF-to-LF normalisation, so a line-ending change passed the check.

## Sources
- notes/items/arxiv-org-abs-2611-02676.md: Sec. IV-A

## History
- 2026-11-16 b19: created from the judge input-assurance paper
