---
name: On-demand skill loading saves most tokens in large libraries
kind: finding
attached_to:
  - {to: keep-loaded-context-small, as: evidence+}
---
Loading only skill frontmatter and one body on demand saved 58 to 82% of tokens at 20 or more skills but 0.5 to 41% at 5; eager loading overflowed a 32k context in every rollout at 100 skills.

## Sources
- notes/items/arxiv-org-abs-2609-35692.md: Table 1; 7-14B open models, non-thinking, 32k context; the extra call is counted

## History
- 2026-11-17 b81: created from the progressive-disclosure skills report
