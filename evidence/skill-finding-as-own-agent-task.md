---
name: Find skills in a separate agent task that writes a ranked list
kind: technique
attached_to:
  - {to: separate-retrieval-from-use, as: technique}
---
Before the real task, run skill finding as its own agent task: split the task into sub-tasks, search each, inspect snippets, and write ranked skill IDs to a file; install the top-k for every agent.

## Sources
- sources/repos/UCSB-NLP-Chang__Skill-Usage.md: find-skills SKILL.md (keyword, semantic and hybrid endpoints, 100-word snippets, 10 skills) and retrieve_skills.py under an always-pass verifier; unmeasured apart from the paper

## History
- 2026-11-17 b107: created from the Skill-Usage repo study
