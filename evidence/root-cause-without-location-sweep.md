---
name: State the root cause without its location, then search the siblings
kind: technique
attached_to:
  - {to: fix-the-class-at-a-shared-point, as: technique}
---
For each confirmed finding, state its root cause in one sentence that does not mention the location, then search the sibling sites, such as the other branch, the other client or the mirror function.

## Sources
- notes/items/gh-anthropics-claude-code-issues-78346.md: skills/review/agents/code-review-sweep.md, once per high-stakes review

## History
- 2026-11-16 b44: created from Claude Code issue 78346 and its author's memory repo; names the class, so the fix reaches every case rather than one
