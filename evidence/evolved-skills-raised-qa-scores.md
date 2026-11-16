---
name: Evolved skill folders raised QA scores in single runs
kind: finding
attached_to:
  - {to: search-from-an-archive, as: evidence+}
---
Evolving skill folders for a frozen agent raised OfficeQA exact match from 60.6 to 65.8 and SealQA from 26.6 to 38.7; the SealQA skill, moved unchanged, raised BrowseComp from 43.5 to 48.8 on 128 items. One run each, no variance.

## Sources
- notes/items/arxiv-org-abs-2603-02766.md: EvoSkill section 3; 17 validation items, no cost or iteration counts, no ablations; the 15% split scored below the 10% split
- notes/items/gh-sentient-agi-evoskill.md: repo note gives OfficeQA 60.6 to 67.9, not 65.8, and BrowseComp +5.3; same SealQA numbers; single runs

## History
- 2026-11-16 b26: created from EvoSkill
- 2026-11-16 b28: Sources line added, from the EvoSkill repo; its OfficeQA figure differs from the paper note's
