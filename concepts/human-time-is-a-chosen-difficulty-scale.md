---
name: Human completion time is a chosen, partial scale of task difficulty
aliases: [human baseline time, task length as difficulty, time horizon scale]
kind: principle
parent: null
theme: evaluation
hubs:
  - {hub: misleading-scores, role: primary}
relations:
  - {to: understanding-not-editing-limits-agents, type: overlaps, why: "shared: a size or length proxy is a weak gauge of how hard a task is for an agent; differs: there lines edited, here human time and who set it"}
---
Task difficulty measured as human completion time depends on which humans set it, by several-fold, and misses how messy a task is. Label the reference humans as a choice; agent scores on one scale do not carry to another.

## Implementations
- notes/items/arxiv-org-abs-2503-14499.md: METR rates 170 tasks by skilled-human time and checks the scale against maintainer time and 16 messiness factors
- sources/repos/LongjuBai__agent_token_consumption_analysis.md: the token-consumption analysis repo reports that human difficulty labels only weakly track model cost: some easy tasks are expensive and many hard ones cheap (unmeasured in the repo)
- sources/repos/METR__eval-analysis-public.md: the analysis code tags each task's human time as a measured baseline or an estimate, and turns SWE-bench Verified time buckets into minutes by geometric mean, noting the 960-minute top end is arbitrary (unmeasured)
- sources/repos/abundant-ai__swe-marathon.md: the task-proposal rubric judges difficulty mainly by human difficulty, naming its reference human (an expert who knows the idea, solving in a few hours at most), and rejects volume of work as difficulty (unmeasured)

## History
- 2026-11-17 b79: created from the METR time horizon paper; no idea said a human-time difficulty scale is relative to its reference humans
- 2026-11-17 f-b98: refined with the token-consumption analysis repo (verifier b98, missed item, log 14218); statement unchanged
- 2026-11-23 b181: refined with the METR eval-analysis repo study; statement unchanged
- 2026-11-24 b182: refined with the swe-marathon repo study; statement unchanged
