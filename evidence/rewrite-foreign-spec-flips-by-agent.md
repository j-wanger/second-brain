---
name: Rewriting a foreign spec first helped one agent and hurt another
kind: finding
attached_to:
  - {to: select-changes-with-the-deployed-agent, as: evidence+}
---
Having the consuming agent rewrite a foreign spec into its own form first recovered most loss for Gemini (F1 0.68, validity 43.6%) but hurt Copilot (validity 14.1%).

## Sources
- notes/items/arxiv-org-abs-2608-21208.md: Sec. VII.C rewrite arm; single runs

## History
- 2026-11-16 b59: created from the spec portability paper
