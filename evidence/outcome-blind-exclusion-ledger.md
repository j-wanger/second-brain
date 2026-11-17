---
name: Exclude contaminated cells blind to outcome, in a ledger with evidence
kind: technique
attached_to:
  - {to: preregister-runs-keep-failures, as: technique}
---
Exclude contaminated cells without looking at outcomes; list each in a ledger with its reason and literal evidence (such as the git command that reached the gold file), and keep excluded rows in the data behind a flag.

## Sources
- notes/items/arxiv-org-abs-2606-22417.md: data/exclusion_ledger.csv, 26 cells excluded, legit flag in the DB
- sources/repos/TransformerOptimus__supercoder-eval.md: leak_audit.py flags web fetches, network commands and git-history spelunking in traces and exits non-zero to gate a run wave; a reviewer rerun excluded 5 more cells outcome-blind

## History
- 2026-11-16 b17: created from Code Isn't Memory
- 2026-11-17 b106: Sources line from the SuperCoder eval repo; statement unchanged
