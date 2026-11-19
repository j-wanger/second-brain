---
name: With one harness, curated skills scored about equal to no skill
kind: finding
attached_to:
  - {to: record-harness-version, as: evidence+}
---
With Codex CLI as the harness, curated skills scored about equal to no skill; the authors attribute this to the harness, not the model. The repo's figure scripts use placeholder data, so the numbers are not in the repo.

## Sources
- notes/items/gh-benchflow-ai-skillsbench.md: repo figures README (docs/paper-figures); figure scripts use synthetic placeholder data
- conflicts with: curated-skills-raised-every-setup

## History
- 2026-11-16 f-b31: created (verifier b31, logs 4094 and 4095): a no-gain claim for one harness is a different statement from harness-moved-skill-use; it carries the conflict with curated-skills-raised-every-setup
- 2026-11-19 b169: moved from keep-loaded-context-small to record-harness-version (consolidation): authors attribute the null result to the harness; already on record-harness-version
