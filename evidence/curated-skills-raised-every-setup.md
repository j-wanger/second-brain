---
name: Curated skills found on demand raised pass rate in every setup
kind: finding
attached_to:
  - {to: small-always-loaded-layer, as: evidence+}
---
Across 18 model and harness setups, mounting curated skills the agent had to find raised pass rate from 33.9% to 50.5% (+16.6 pp); every setup gained, by +4.1 to +25.7 pp. Software engineering gained +11.6 pp, second smallest.

## Sources
- notes/items/arxiv-org-abs-2602-12670.md: SkillsBench Tables 2 and 3, 87 tasks in 8 domains; the authors sell the harness used
- notes/items/gh-benchflow-ai-skillsbench.md: repo and abstract: 7,308 trajectories, +16.2 pp average, +4.5 pp software engineering to +51.9 pp healthcare, 16 of 84 tasks worse; an earlier count than the tables
- conflicts with: one-harness-curated-skills-no-gain
- sources/repos/benchflow-ai__skillsbench.md: v1.1 news post, 87 tasks, 3 trials per task, 4 harnesses; the authors' own skills and tasks

## History
- 2026-11-16 b29: created from SkillsBench
- 2026-11-16 b31: Sources line from the SkillsBench repo; statement unchanged
- 2026-11-16 b31: conflicts-with line added: the SkillsBench repo reports one harness with no gain from curated skills, against every setup gaining in the paper tables
- 2026-11-16 f-b31: conflicts-with line now points at one-harness-curated-skills-no-gain, not harness-moved-skill-use (verifier b31, log 4095); statement unchanged
- 2026-11-17 b116: Sources line from the SkillsBench repo note; statement unchanged
