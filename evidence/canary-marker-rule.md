---
name: A trivial marker rule shows whether context was followed
aliases: [adherence canary]
kind: technique
attached_to:
  - {to: separate-retrieval-from-use, as: technique}
---
Add one harmless rule with a code-checkable mark (such as a comment opening each changed function) that never appears without it. Counting the mark separates "ignored the context" from "followed it without gain".

## Sources
- notes/items/arxiv-org-abs-2605-10039.md: the "// @tracked" rule appeared in 0 of 1,669 functions without the rule, so every hit is attributable to it

## History
- 2026-11-16 b5: created from the factorial rule-file study
