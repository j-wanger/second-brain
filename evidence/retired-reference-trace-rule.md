---
name: Flag tests whose marker cites a retired requirement
kind: technique
attached_to:
  - {to: propagate-invalidation, as: technique}
---
Where tests carry markers naming the requirement they cover, a deterministic trace rule flags any marker citing a retired requirement, catching tests left behind after their code or requirement was removed.

## Sources
- notes/items/2025-msrconf-org-details-msr-2025-technical-papers-24-understanding-test-deletio.md: the note author's proposal after counting markers that cite retired rows; whether those tests are truly obsolete is unverified

## History
- 2026-11-16 b11: created from Understanding Test Deletion
