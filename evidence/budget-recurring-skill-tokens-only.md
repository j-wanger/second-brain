---
name: Budget a skill's recurring tokens, not its on-demand files
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
Cap a skill's body, which stays in context for the session once triggered, at 5000 tokens counted at 4 characters a token; report references and scripts as zero context cost until read or run.

## Sources
- sources/repos/skillberry-ai__cap-evolve.md: skills/capabilities/skill-package/scripts/token_report.py; a script's source is never loaded, only its output; unmeasured

## History
- 2026-11-18 b156: created from the cap-evolve repo study
