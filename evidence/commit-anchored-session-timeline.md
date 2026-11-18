---
name: Index an agent session by its prompts and the commits it made
kind: technique
attached_to:
  - {to: error-analysis-before-evaluators, as: technique}
---
To review an agent session, pull commit hashes and messages out of tool output by pattern and merge them with the user's prompts into one timeline ordered by time, so each commit leads to the turn that made it.

## Sources
- sources/repos/simonw__claude-code-transcripts.md: COMMIT_PATTERN in src/claude_code_transcripts/__init__.py matches git's [branch hash] message line (unmeasured)

## History
- 2026-11-18 b155: created from the claude-code-transcripts repo study
