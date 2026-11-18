---
name: Zero a correct answer reached with the wrong tools
kind: technique
attached_to:
  - {to: score-process-from-the-log, as: technique}
---
Score a correct answer as zero when the agent's log shows the wrong process: any tool call when the answer was already in its context, or no archival search when it had to search.

## Sources
- sources/repos/letta-ai__letta-leaderboard.md: leaderboard/utils.py; whether the published scores used this penalty is not stated (unmeasured)

## History
- 2026-11-18 b138: created from the letta-leaderboard repo study; unlike score-process-from-the-log's diagnostic use, here the process gates the outcome score
