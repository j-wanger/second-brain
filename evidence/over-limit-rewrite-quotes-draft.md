---
name: "An over-limit rewrite gets one fresh call quoting the draft"
kind: technique
attached_to:
  - {to: feedback-names-the-failure, as: technique}
---
When a generated description exceeds its 1024-character hard limit, make one fresh call that quotes the too-long version with its length and asks for a shorter one that keeps the trigger words.

## Sources
- sources/repos/anthropics__skills.md: skill-creator/scripts/improve_description.py (unmeasured)

## History
- 2026-11-17 b114: created from the anthropics/skills repo study
