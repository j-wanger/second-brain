---
name: A cost warning in a context file changed process, not pass rate
kind: finding
attached_to:
  - {to: cost-beside-accuracy, as: evidence+}
---
On one repo, a context-file warning that the full suite takes 20 minutes cut an agent's blind full-suite runs from 3.67 to 2.44 to 1.67 across arms and wall time about 24 percent, with pass rate flat.

## Sources
- notes/items/arxiv-org-abs-2607-27250.md: Table 2; the author flags it as exploratory
- notes/items/addyosmani-com-blog-audit-your-agent-files.md: the post's summary of the same ablation, 288 runs, correctness flat within about 10 to 15 points; exploratory (n=4, p=0.25)
- sources/repos/codeprakhar25__context-files-coding-agents.md: the released analysis: mean +623 s without context, faster with it on 4 of 5 tasks; post-hoc, sign-flip p = 0.250 on 4 tasks

## History
- 2026-11-16 b30: created from the two-agent context-file ablation
- 2026-11-16 b40: Sources line from Osmani's agent-file audit post
- 2026-11-17 b119: Sources line from the context-files-coding-agents repo study; statement unchanged
