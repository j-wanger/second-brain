---
name: Adding a validation step to a skill helped in every model tested
kind: finding
attached_to:
  - {to: self-correction-needs-external-signal, as: evidence+}
---
On 16 SWE tasks, removing the "No Validation Step" smell from skills (adding a validation step) raised pass@1 in all 4 models, by +0.06 to +0.31; best case 5 tasks better, 0 worse. Most task pairs tied.

## Sources
- notes/items/arxiv-org-abs-2607-01456.md: RQ5 in the replication package, not in arXiv v2; SkillsBench v1.1 tasks, LLM-rewritten injected and removed variants

## History
- 2026-11-16 b59: created from the SKILL.md smells paper
