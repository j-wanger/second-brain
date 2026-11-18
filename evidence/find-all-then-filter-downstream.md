---
name: Report every review finding with severity and confidence; filter later
kind: technique
attached_to:
  - {to: coverage-then-selection, as: technique}
---
In code review, tell the agent to report every issue without filtering for importance or confidence while finding, attaching severity and confidence to each, so filtering happens in a separate downstream step.

## Sources
- notes/items/gh-trailofbits-claude-code-config.md: claude-md-template.md (unmeasured)
- sources/repos/trailofbits__skills.md: AGENTS.md: a reviewer told to report only high severity finds the bugs and then declines to report them, so recall looks collapsed; ask for all with a severity and filter in a separate pass
- sources/repos/yamadashy__repomix.md: six parallel specialist reviewers are told not to pre-filter and to report severity and confidence; the orchestrator is the filter (unmeasured)

## History
- 2026-11-17 b73: created from the Trail of Bits Claude Code config study
- 2026-11-18 b160: Sources line from the trailofbits skills repo study; statement unchanged
- 2026-11-18 b164: Sources line from the Repomix repo study
