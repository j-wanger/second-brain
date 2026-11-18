---
name: "Count static-analysis findings a commit introduces in touched files"
kind: technique
attached_to:
  - {to: passing-code-still-erodes, as: technique}
---
Measure security regressions deterministically: count static-analysis findings present after a commit and absent before, limited to the files the change touched.

## Sources
- notes/items/arxiv-org-abs-2604-20779.md: Semgrep before and after each commit, touched files only
- notes/items/arxiv-org-abs-2601-20109.md: SonarQube scans of base and merge commits keep only issues flagged new, per KLOC of churn; the note infers the PR's opening base, not the merge parent, can misattribute issues
- notes/items/arxiv-org-abs-2603-28592.md: Pylint, ESLint and Semgrep before and after on changed production files; an unmatched after-issue counts as introduced only on a changed line, matched by rule and message at a nearby line; the note would weight correctness and security rules and ignore smells
- sources/repos/cynthia247__MSR-Mining-2026.md: the replication notebook scans base then merge SHA into one SonarQube project with a previous-version new-code period and fetches issues since the leak period; it sets no projectVersion, so the split is unverified

## History
- 2026-11-16 b42: created from SWE-chat
- 2026-11-16 b66: Sources line added from the post-merge quality study
- 2026-11-17 b74: Sources line from the AI commit debt study
- 2026-11-17 f-b74: verifier b74 (log 11426): the 2603.28592 Sources line gains the note's correctness and security weighting, moved from passing-code-still-erodes; statement unchanged
- 2026-11-17 b120: Sources line from the MSR Mining 2026 replication repo; statement unchanged
