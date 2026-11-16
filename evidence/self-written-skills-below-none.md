---
name: Skills written before solving, with no feedback, scored below no skills
kind: finding
attached_to:
  - {to: self-correction-needs-external-signal, as: evidence+}
  - {to: small-always-loaded-layer, as: evidence-}
---
Skills an agent wrote before solving, with no verifier result, scored below no skills on all three setups (43.0 to 34.9, 46.8 to 35.5, 36.0 to 24.5); in 10 of 12 audited runs the solver never found them.

## Sources
- notes/items/arxiv-org-abs-2602-12670.md: SkillsBench Table 6 and D.6.1; packs that were used locked in wrong assumptions; the one win leaked an answer key; says nothing of reflective mutation from scored runs
- notes/items/gh-benchflow-ai-skillsbench.md: abstract figure: self-generated skills -1.3 pp; written before the task with no feedback loop

## History
- 2026-11-16 b29: created from SkillsBench
- 2026-11-16 b31: Sources line from the SkillsBench repo; statement unchanged
