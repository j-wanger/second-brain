---
name: Make repo-local tasks from a call graph and a vague bug prompt
kind: technique
attached_to:
  - {to: unverified-trajectories-still-teach, as: technique}
---
Pick a function from the repository's call graph and tell an agent a bug may be in it or upstream or downstream, naming one of about 30 generic bug categories; no bug is planted.

## Sources
- notes/items/gh-allenai-sera.md: create_rollout_one_prompts.py and generate/codebase_parsing.py (code2flow)

## History
- 2026-11-17 b75: created from SERA
