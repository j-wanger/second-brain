---
name: Score a clarifying question by what its answer adds
kind: technique
attached_to:
  - {to: ask-before-acting-when-ambiguous, as: technique}
---
Score clarifying questions by the information their answers add to the task: a model judge rates new relevant detail from 1 to 5, and an embedding cosine distance compares the issue alone with the issue plus the answer.

## Sources
- sources/repos/sani903__InteractiveSWEAgents.md: llm_judge.py and generate_cosine_distances.py; unmeasured here

## History
- 2026-11-18 b153: created from the InteractiveSWEAgents repo study
