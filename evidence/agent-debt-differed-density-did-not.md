---
name: Agents differed in technical debt, not in issue density
status: dropped
kind: finding
attached_to:
  - {to: passing-code-still-erodes, as: evidence+}
---
Across 189 merged agent fix PRs that introduced static issues, issue density per KLOC did not differ by agent (Kruskal-Wallis H 3.0450), while the analyzer's technical-debt estimate did (H 38.4903).

## Sources
- sources/repos/cynthia247__MSR-Mining-2026.md: Scripts/result-analysis.ipynb; density p-value above 0.05, debt p-value 8.8769e-08; only PRs with at least one issue; debt is SonarQube's remediation estimate

## History
- 2026-11-17 b120: created from the MSR Mining 2026 replication repo
- 2026-11-17 f-b120: dropped (verifier b120, log 16841: the density half is already merged-agent-fixes-add-static-issues from the same study, and agents differing in debt says nothing about passing code eroding)
