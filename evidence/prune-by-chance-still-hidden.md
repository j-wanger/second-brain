---
name: Prune a known-flake entry when it is unlikely still hidden
aliases: [flake list prune rule]
kind: technique
attached_to:
  - {to: exceptions-retire-by-check, as: technique}
---
Retire a known-flake entry once clean runs make hidden flaking unlikely: an entry seen 1 in 80 has about a 0.2% chance of 500 clean builds in a row. A prune removed 44 of 153 entries after 708 builds.

## Sources
- notes/items/gh-oven-sh-bun-blob-main-test-flaky-tests-txt.md: Bun's prune lane; an entry also stays if a separate runtime bug remains

## History
- 2026-11-16 b8: created from Bun's flaky-tests list
