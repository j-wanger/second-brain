---
name: Give the reviewer a computed manifest of what a deletion changes
kind: technique
attached_to:
  - {to: review-only-the-anomalies, as: technique}
---
For a large deletion, a script over the diff lists each deleted test, the requirement it pinned and that requirement's status before and after, plus any ID given new text. The reviewer reads that list, not every deleted line.

## Sources
- notes/items/abseil-io-resources-swe-book-html-ch22-html.md: the note's proposal, inferred and unmeasured; judging status flips still needs a reader

## History
- 2026-11-16 b32: created from the Google SWE book ch. 22
