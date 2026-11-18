---
name: Score whether the agent asks as a classifier against gold labels
kind: technique
attached_to:
  - {to: ask-before-acting-when-ambiguous, as: technique}
---
Run tasks with low, medium or high prompt encouragement to ask, compare whether the agent asked against a gold label of whether the task was underspecified, and report precision, recall, F1 and accuracy per encouragement level.

## Sources
- sources/repos/sani903__InteractiveSWEAgents.md: test_interactivity.py and interaction_stats.py; unmeasured here

## History
- 2026-11-18 b153: created from the InteractiveSWEAgents repo study
