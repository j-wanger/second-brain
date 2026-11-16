---
name: The harness changed skill use by up to 8 points
kind: finding
attached_to:
  - {to: record-harness-version, as: evidence+}
---
With skills and tasks fixed, the harness the agent ran in changed skill use by up to 8 percentage points, so the harness is a confound in skill comparisons.

## Sources
- notes/items/arxiv-org-abs-2602-12670.md: SkillsBench, cited in the note without a table reference

## History
- 2026-11-16 b29: created from SkillsBench
- 2026-11-16 b31: Sources line from the SkillsBench repo; statement unchanged
- 2026-11-16 b31: conflicts-with line added: the SkillsBench repo reports one harness with no gain from curated skills, against every setup gaining in the paper tables
- 2026-11-16 f-b31: SkillsBench repo Sources line and conflicts-with line removed (verifier b31, logs 4094 and 4095): a no-gain claim for one harness is a different statement; it is now the finding one-harness-curated-skills-no-gain
