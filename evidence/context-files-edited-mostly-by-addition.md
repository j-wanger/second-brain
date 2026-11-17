---
name: Agent context files change often, mostly by additions
kind: finding
attached_to:
  - {to: record-why-each-instruction-exists, as: evidence+}
---
Across 2,303 agent context files, 59 to 67% were edited in more than one commit, a median of about one day apart; edits were mostly additions, and deletions were small (median under 15 words).

## Sources
- notes/items/arxiv-org-abs-2511-12884.md: Agent READMEs RQ2; open-source repos with at least 5 stars, root files only

## History
- 2026-11-17 b70: created from Agent READMEs
