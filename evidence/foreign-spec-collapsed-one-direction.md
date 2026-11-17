---
name: A spec written in one agent product collapsed when another consumed it
kind: finding
attached_to:
  - {to: select-changes-with-the-deployed-agent, as: evidence+}
---
In a spec-driven Oracle-to-PostgreSQL migration, Gemini consuming Kiro's spec collapsed (Token F1 0.035, SQL validity 2.33%, AST similarity 0.015); the one repeated configuration matched. Portability was directional.

## Sources
- notes/items/arxiv-org-abs-2608-21208.md: Sec. VII.B-D; most cells single runs, no intervals, tables internally odd

## History
- 2026-11-16 b59: created from the spec portability paper
