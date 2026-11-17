---
name: Reading only edit-site files cut resolve rate; tests and helpers recovered it
kind: finding
attached_to:
  - {to: build-on-what-the-workspace-holds, as: evidence+}
---
Restricting a coding agent to the files its fix edits cut resolve from 73.0% to 62.0% on SWE-bench Verified and from 42.0 to 23.3 on Multi-SWE-bench; adding tests, helpers, config and docs recovered most (69.0, 39.5).

## Sources
- notes/items/arxiv-org-abs-2606-11864.md: App. F.2, Table 11; partly circular, since the wider lists come from the same agent's reads; no no-context or random-file control; no instance counts

## History
- 2026-11-16 b58: created from CORE-Bench (arXiv 2606.11864)
