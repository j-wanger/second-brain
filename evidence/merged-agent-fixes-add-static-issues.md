---
name: Merged agent bug fixes often added new static-analysis issues
kind: finding
attached_to:
  - {to: passing-code-still-erodes, as: evidence+}
---
Of 1,210 merged agent bug-fix PRs, 13-53% per agent added at least one new static-analysis issue, mostly code smells, with rare but almost all BLOCKER bugs; churn-normalized density did not differ significantly across agents, except Cursor's, which was higher.

## Sources
- notes/items/arxiv-org-abs-2601-20109.md: MSR '26 mining study, Python only, no human baseline, skewed per-agent samples; the note infers base.sha attribution may count other commits on main against the agent
- sources/repos/cynthia247__MSR-Mining-2026.md: replication notebooks: 181 of 1210 PRs in 206 repos introduced issues, 1107 in all, 48 BUG and 1059 CODE_SMELL; per-agent samples run from 15 to 949 PRs

## History
- 2026-11-16 b66: created from the post-merge quality study of agent PRs
- 2026-11-17 f-b66: statement keeps the exception the source states, Cursor's higher churn-normalized density (verifier b66, log 10256)
- 2026-11-17 b120: Sources line from the MSR Mining 2026 replication repo; statement unchanged
