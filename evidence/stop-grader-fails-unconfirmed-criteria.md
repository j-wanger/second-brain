---
name: A separate rubric grader at stop fails what it cannot confirm
kind: technique
attached_to:
  - {to: independent-verifier, as: technique}
---
When the agent would stop, a separate grader agent reads the transcript against a rubric, treats it as untrusted, fails any criterion it cannot positively confirm, and returns per-criterion gaps for revision.

## Sources
- notes/items/gh-langchain-ai-deepagents.md: middleware/rubric.py; a model judge, capped at max_iterations; unmeasured

## History
- 2026-11-16 b60: created from the Deep Agents repo study
