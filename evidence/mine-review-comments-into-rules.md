---
name: Mine past human review comments into rules, ranked but not gated by frequency
kind: technique
attached_to:
  - {to: enforce-advice-at-action-points, as: technique}
---
Turn past human review comments into reviewer rules, refusing to run below about 20 reviewed PRs; how often a complaint recurs ranks the rules but never decides whether one is kept.

## Sources
- notes/items/alexitc-com-blog-2026-11-02-trading-speed-for-correctness-with-claude.md: the post's bootstrap prompt; the note keeps these two parts as the ones that transfer
- sources/repos/AlexITC__portfolio.md: the post's mining prompt as published in the site repo; raw API JSON kept on disk, only reduced comment slices read into context

## History
- 2026-11-16 b41: created from the Orca reviewer-gates post
- 2026-11-17 b87: refined with the portfolio repo note; statement unchanged
