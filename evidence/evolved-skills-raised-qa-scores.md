---
name: Evolved skill folders raised QA scores in single runs
kind: finding
attached_to:
  - {to: induce-routines-from-successes, as: evidence+}
---
Evolving skill folders for a frozen agent raised OfficeQA exact match from 60.6 to 65.8 and SealQA from 26.6 to 38.7; the SealQA skill, moved unchanged, raised BrowseComp from 43.5 to 48.8 on 128 items. One run each, no variance.

## Sources
- notes/items/arxiv-org-abs-2603-02766.md: EvoSkill section 3; 17 validation items, no cost or iteration counts, no ablations; the 15% split scored below the 10% split

## History
- 2026-11-16 b26: created from EvoSkill
- 2026-11-16 f-b26: moved from search-from-an-archive to induce-routines-from-successes (verifier b26, log 3295): the gains compare evolved skills with no skills, so nothing isolates the archive against greedy search; they bear on reusable lessons; statement unchanged
