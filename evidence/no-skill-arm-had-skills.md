---
name: Some no-skill baseline runs still had skills baked into the image
kind: finding
attached_to:
  - {to: verify-arm-isolation, as: evidence+}
---
Some trials of a no-skill baseline arm still received skills, baked into the image at the harness's skill path; trajectory evidence (skill invocations and skill-path text) exposed it, and the build was changed.

## Sources
- notes/items/arxiv-org-abs-2602-12670.md: SkillsBench repo, skill-pollution trial summary; no count given in the note
- notes/items/gh-benchflow-ai-skillsbench.md: 15 no-skill trials had skills mounted; fix: inject skills per run
- sources/repos/benchflow-ai__skillsbench.md: skill-pollution-trial-summary.md: 15 trials counted with any skill evidence, 5 of them lower confidence; trials 7, 8 and 12 succeeded skill-assisted

## History
- 2026-11-16 b29: created from SkillsBench
- 2026-11-16 b31: Sources line from the SkillsBench repo; statement unchanged
- 2026-11-17 b116: Sources line from the SkillsBench repo note; statement unchanged
- 2026-11-19 b169: moved from check-the-scoring-instrument to verify-arm-isolation (consolidation): member of the new idea verify-arm-isolation
