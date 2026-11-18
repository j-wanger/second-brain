---
name: A judge grades correct, incorrect or not attempted, allowing hedges that hold the gold
kind: technique
attached_to:
  - {to: grader-surfaces-uncertainty, as: technique}
---
Have the judge grade each answer as correct, incorrect or not attempted; hedged answers count as correct if they fully include the gold target and contradict nothing, and only correct scores 1.

## Sources
- sources/repos/letta-ai__letta-leaderboard.md: leaderboard/utils.py grade_sample (unmeasured)

## History
- 2026-11-18 b138: created from the letta-leaderboard repo study
