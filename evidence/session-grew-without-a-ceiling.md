---
name: With compaction off and no outside stop, one session reached 909k tokens
kind: finding
attached_to:
  - {to: limits-outside-the-agent, as: evidence+}
---
With native compaction turned off and nothing able to end the session, one coding-agent session grew to 909k tokens of context before its owner noticed.

## Sources
- sources/repos/2akouwu__reverify.md: README; a single observed session, reported by the tool's author

## History
- 2026-11-17 b86: created from the reverify repo note; context growth stayed open-ended with no stop held outside the agent
