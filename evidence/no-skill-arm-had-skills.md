---
name: Some no-skill baseline runs still had skills baked into the image
kind: finding
attached_to:
  - {to: check-the-scoring-instrument, as: evidence+}
---
Some trials of a no-skill baseline arm still received skills, baked into the image at the harness's skill path; trajectory evidence (skill invocations and skill-path text) exposed it, and the build was changed.

## Sources
- notes/items/arxiv-org-abs-2602-12670.md: SkillsBench repo, skill-pollution trial summary; no count given in the note
- notes/items/gh-benchflow-ai-skillsbench.md: 15 no-skill trials had skills mounted; fix: inject skills per run

## History
- 2026-11-16 b29: created from SkillsBench
- 2026-11-16 b31: Sources line from the SkillsBench repo; statement unchanged
