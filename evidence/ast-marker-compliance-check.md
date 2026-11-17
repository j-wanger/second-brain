---
name: Grade a rule by a code-shape marker checked in the AST
kind: technique
attached_to:
  - {to: deterministic-baseline-first, as: technique}
---
Grade compliance with a deterministic AST check: mark functions holding an added diff line and check for the required code-shape marker after the header, rather than asking the agent to say a token.

## Sources
- notes/items/arxiv-org-abs-2611-04367.md: src/judge.py; deleting the rule line is its own category

## History
- 2026-11-16 b59: created from the AGENTS.md wording paper
