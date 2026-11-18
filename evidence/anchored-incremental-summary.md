---
name: Update the last compaction summary in place
kind: technique
attached_to:
  - {to: persist-state-before-context-loss, as: technique}
---
Summarize at compaction into fixed sections (intent, key decisions, artifacts, current state, next steps, open questions) and feed the previous summary back as an anchor to update in place, avoiding summary-of-summary decay.

## Sources
- sources/repos/pydantic__pydantic-ai.md: compaction/_summarizing_compaction.py; a summary from a different model is flagged as such; application data on the user channel is not recorded as the user's requests; unmeasured

## History
- 2026-11-18 b150: created from the Pydantic AI repo study
