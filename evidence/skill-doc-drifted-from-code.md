---
name: Agent-facing skill docs drifted from the code they describe
kind: finding
attached_to:
  - {to: hand-notes-hold-what-rarely-changes, as: evidence+}
---
A post-merge review found a skill body reported at about 5,444 tokens measured 5,580, 11.6% over a 5,000 bar, and cross-file line citations had moved as files grew; the reviewer argued for citing symbols, not lines.

## Sources
- sources/repos/skillberry-ai__cap-evolve.md: .review/postmerge-algos.md; one review of four merged PRs; a test now asserts a property instead of a sentence

## History
- 2026-11-18 b156: created from the cap-evolve repo study
