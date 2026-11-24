---
name: In one vendor incident, a Claude Code change passed weeks of internal testing and evals, then regressed for users
kind: finding
attached_to:
  - {to: stage-harness-change-live, as: evidence+}
---
A Claude Code change passed multiple weeks of internal testing with no regressions on the evaluations run; soon after rollout users reported it felt less intelligent, and a broader eval later showed a 3% drop for Opus 4.6 and 4.7.

## Sources
- sources/web/anthropic-com-engineering-april-23-postmortem.md: Anthropic's April 23 postmortem; one incident, not a controlled study; the 3% is from one broader eval run after the fact; internal usage missed it partly because staff ran different builds; the soak periods and gradual rollouts it commits to are not yet measured

## History
- 2026-11-24 b183: created; evidence+ on stage-harness-change-live: a harness change that passed offline gates regressed only in real use, the case staging and a way back are for
