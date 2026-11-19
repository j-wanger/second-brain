---
name: Skills written before solving, with no feedback, scored below no skills
kind: finding
attached_to:
  - {to: self-correction-needs-external-signal, as: evidence+}
---
Skills an agent wrote before solving, with no verifier result, scored below no skills on all three setups (43.0 to 34.9, 46.8 to 35.5, 36.0 to 24.5); in 10 of 12 audited runs the solver never found them.

## Sources
- notes/items/arxiv-org-abs-2602-12670.md: SkillsBench Table 6 and D.6.1; packs that were used locked in wrong assumptions; the one win leaked an answer key; says nothing of reflective mutation from scored runs
- notes/items/gh-benchflow-ai-skillsbench.md: abstract figure: self-generated skills -1.3 pp; written before the task with no feedback loop
- sources/repos/benchflow-ai__skillsbench.md: v1.1 news post: -8.1, -11.3 and -11.5 points against +18.2 to +24.8 for curated skills on the same configurations

## History
- 2026-11-16 b29: created from SkillsBench
- 2026-11-16 b31: Sources line from the SkillsBench repo; statement unchanged
- 2026-11-17 b116: Sources line from the SkillsBench repo note; statement unchanged
- 2026-11-19 b169: moved from keep-loaded-context-small to self-correction-needs-external-signal (consolidation): unverified self-written skills scored below none; already on self-correction-needs-external-signal
