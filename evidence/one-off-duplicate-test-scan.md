---
name: Find duplicate tests by hashing normalized test bodies
kind: technique
attached_to:
  - {to: passing-code-still-erodes, as: technique}
---
Hash normalized test functions to find duplicate test bodies as cheap cuts. Run it once, not as a standing check, and keep it only if it finds something.

## Sources
- notes/items/matthiasnehlsen-substack-com-p-13671-lines-deleted.md: suggested after two byte-identical test files passed review; not run

## History
- 2026-11-16 b12: created from the 13,671-lines-deleted post
