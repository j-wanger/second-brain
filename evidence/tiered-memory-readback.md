---
name: Read memory back in tiers, from an index-only summary to one commit's detail
kind: technique
attached_to:
  - {to: small-always-loaded-layer, as: technique}
---
Read memory back in tiers: a summary prints one line per index entry with no git calls; deeper modes add per-commit stats for the last few entries, one commit's details, or only entries with decision notes.

## Sources
- sources/repos/ImprintLab__git-context-controller.md: scripts/gcc_context.sh and SKILL.md, which tell the agent to start with the summary (unmeasured)

## History
- 2026-11-17 b95: created from the git-context-controller repo study
