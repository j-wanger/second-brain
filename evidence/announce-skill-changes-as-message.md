---
name: Announce skill changes in an appended message, not the system prompt
kind: technique
attached_to:
  - {to: stable-prefix-for-cache, as: technique}
---
Announce skills installed or removed mid-session in one appended message instead of rewriting the system prompt, keeping the cache.

## Sources
- sources/repos/qybaihe__mu.md: kyrn/docs/features/skill-refresh.md (unmeasured)

## History
- 2026-11-18 b151: created from the mu repo study
- 2026-11-18 f-b151: verifier b151 (log 20187): the skill-read hit and miss labels for the disclosure judge are a separate item, not a way to keep the prefix stable; moved to skill-read-labels-disclosure-judge; statement cut to its first sentence
