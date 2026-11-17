---
name: Narrow from repo tree to file skeletons to full code
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
Localize in steps: rank files from a tree listing, then classes and functions from file skeletons (signatures and comments, no bodies), then edit locations from the full code of only those elements.

## Sources
- notes/items/arxiv-org-abs-2407-01489.md: section 3.1, compress_file.py

## History
- 2026-11-16 b49: created from Agentless
