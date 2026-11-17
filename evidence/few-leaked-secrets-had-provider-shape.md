---
name: Few leaked secrets had a known provider token shape
kind: finding
attached_to:
  - {to: guard-the-boundary-out-of-reach, as: evidence-}
---
By rough regexes, only 3 of 74 genuine secrets in agent pull requests had a known provider token shape; 3 were PEM keys, 7 database URLs with passwords and 15 key or password assignments.

## Sources
- notes/items/arxiv-org-abs-2607-12428.md: the note's own recount of the paper's coding sheet (inferred, rough); a provider-pattern-only gate would miss most

## History
- 2026-11-16 b65: created from the agent pull-request security-debt paper
