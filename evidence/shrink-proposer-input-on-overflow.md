---
name: Retry an overflowing proposer call with less trace
kind: technique
attached_to:
  - {to: retry-only-on-the-cause, as: technique}
---
When the proposer call fails on context length, retry with tighter head and tail truncation of each trace and fewer failures, ending with the single shortest failure.

## Sources
- notes/items/arxiv-org-abs-2603-02766.md: EvoSkill _mutate_with_fallback, 60k/60k characters down to 5k/2k with 2 failures; the note calls it machinery for a problem not yet hit
- notes/items/gh-sentient-agi-evoskill.md: repo helpers.py; also triggers on timeout

## History
- 2026-11-16 b26: created from EvoSkill
- 2026-11-16 b28: Sources line added, from the EvoSkill repo
- 2026-11-19 b169: moved from keep-loaded-context-small to retry-only-on-the-cause (consolidation): a retry that answers the context-length cause
