---
name: A separate rubric grader at stop fails what it cannot confirm
kind: technique
attached_to:
  - {to: independent-verifier, as: technique}
---
When the agent would stop, a separate grader agent reads the transcript against a rubric, treats it as untrusted, fails any criterion it cannot positively confirm, and returns per-criterion gaps for revision.

## Sources
- notes/items/gh-langchain-ai-deepagents.md: middleware/rubric.py; a model judge, capped at max_iterations; unmeasured
- sources/repos/anthropics__skills.md: managed-agents-outcomes.md: a grader in an independent context scores each iteration per criterion and feeds gaps back, up to max_iterations (default 3, max 20)

## History
- 2026-11-16 b60: created from the Deep Agents repo study
- 2026-11-17 b114: Sources line from the anthropics/skills repo study
