---
name: Announce skill changes in an appended message, not the system prompt
kind: technique
attached_to:
  - {to: stable-prefix-for-cache, as: technique}
---
Announce skills installed or removed mid-session in one appended message instead of rewriting the system prompt, keeping the cache; log each skill-file read as a free hit or miss label for the judge that chose which skills to show.

## Sources
- sources/repos/qybaihe__mu.md: kyrn/docs/features/skill-refresh.md; a read is not proof the skill was needed (unmeasured)

## History
- 2026-11-18 b151: created from the mu repo study
