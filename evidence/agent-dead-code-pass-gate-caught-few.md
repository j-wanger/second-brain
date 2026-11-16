---
name: An agent dead-code pass deleted thousands of lines; the build caught three errors
kind: finding
attached_to:
  - {to: selective-repair, as: evidence+}
---
An agent dead-code command found about 356 candidates and deleted 5,156 lines in 143 files in about two hours; the build caught two false positives and one agent error. Breaks that show only at runtime were not counted.

## Sources
- notes/items/yunjeongiya-github-io-posts-035-en.md: the post author's own run on a Java and TypeScript monorepo; the stated false-positive rate is a lower bound

## History
- 2026-11-16 b40: created from the dead-code slash-command post
