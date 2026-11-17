---
name: Reviewing the fix plan before edits cleared fix-caused findings for one round only
kind: finding
attached_to:
  - {to: own-unchecked-output-compounds, as: evidence+}
---
After written fix plans were reviewed before any code edit, findings per round ran 15, 6, 6, 4, 4; only the first round after gated fixes had zero findings caused by earlier fixes.

## Sources
- notes/items/gh-anthropics-claude-code-issues-78346.md: self-reported, no control; the zero held for one round

## History
- 2026-11-16 b44: created from Claude Code issue 78346 and its author's memory repo; checking the fix before later work builds on it cut carried errors, briefly
