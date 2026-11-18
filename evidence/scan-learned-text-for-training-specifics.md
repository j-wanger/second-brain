---
name: Scan learned text for training specifics before accepting it
aliases: [leak filter on reflective mutation]
kind: technique
attached_to:
  - {to: freeze-memory-before-scoring, as: technique}
---
Before an optimizer's proposed prompt enters the archive, a script scans it for training-split specifics (IDs, literals, expected values) and rejects or strips any hit, instead of detecting leaks after the fact.

## Sources
- notes/items/arxiv-org-abs-2610-12601.md: proposed by the note's author, citing filtering that forbids hardcoding task-specific values; the paper only detects leaks afterwards; unmeasured
- notes/items/arxiv-org-abs-2611-02797.md: proposed by the note: a proposal naming a training module's identifiers is fitted, not general; misses paraphrased fitting
- notes/items/arxiv-org-abs-2602-12670.md: SkillsBench rejects any skill carrying task filenames, paths, magic numbers, verbatim oracle commands or expected outputs; a skill must be expertise for a class of tasks
- sources/repos/microsoft__AutoSaddler.md: the harness optimizer's verifier rejects any changed harness file that contains a training case identifier, beside compile and scope checks; unmeasured

## History
- 2026-11-16 b8: created from the topic-disjoint prompt-optimization paper
- 2026-11-16 b19: Sources line added from SelfImprove-Bench
- 2026-11-16 b27: Sources line from skilled-proposer
- 2026-11-16 b29: Sources line from SkillsBench; statement unchanged
- 2026-11-16 f-b27: skilled-proposer Sources line removed (verifier b27, log 3509): it recorded the note author's own project proposal, not anything the repo does; the project's applies.md already holds that leak check
- 2026-11-18 b140: Sources line from the AutoSaddler repo study
