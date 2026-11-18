---
name: On resume, a subagent summarizes the old transcript tail
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
When resuming an interrupted session, write the old transcript's tail to a capped file and return only its path; a subagent reads it and reports in at most 15 lines, so the raw transcript never enters the resuming context.

## Sources
- sources/repos/nirecom__agents.md: skills/resume-session/scripts/summarize-transcript-tail.md (unmeasured)

## History
- 2026-11-18 b144: created from the nirecom/agents repo
