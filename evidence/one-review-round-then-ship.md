---
name: For bug-fix branches, one review round, then ship
kind: technique
attached_to:
  - {to: limits-outside-the-agent, as: technique}
---
For bug-fix branches, run one review round, then ship. Review tooling that files every finding is expansionary by construction, turning each fix into an issue generator, and nothing in it pushes scope down.

## Sources
- notes/items/gh-anthropics-claude-code-issues-78346.md: feedback_finish_the_fix_spree.md
- notes/items/gh-anthropics-claude-code-issues-78346.md: feedback_symmetry_expansion_via_documentation.md: review tooling and the sanity pass are expansionary by construction

## History
- 2026-11-16 b44: created from Claude Code issue 78346 and its author's memory repo; a fixed stop rule held outside the review loop
