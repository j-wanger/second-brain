---
name: Keep only post-cutoff tasks and drop tasks whose text holds the fix
aliases: [contamination filter]
kind: technique
attached_to:
  - {to: freeze-memory-before-scoring, as: technique}
  - {to: benchmark-contamination, as: technique}
---
Build the test set only from tasks dated after the models' training cutoffs, and remove by hand any task whose text contains the fix.

## Sources
- notes/items/arxiv-org-abs-2410-06992.md: SWE-Bench+ Section 3, 548 instances; the note argues a post-cutoff date is not proof of no contamination (inferred)
- notes/items/arxiv-org-abs-2503-09089.md: Loc-Bench, 560 issues created after October 2024, so fewer sit in training data; no hand filter for issue text holding the fix is described
- notes/items/gh-microsoft-swe-bench-live.md: SWE-bench-Live adds 50 tasks monthly and filters scores by task creation month, so a score can be cut to tasks after a model's cutoff; fix-in-text screening only by a tolerant LLM filter that keeps a task if any of three tries says fine

## History
- 2026-11-16 b9: created from SWE-Bench+
- 2026-11-16 f-b9: also attached to the new idea benchmark-contamination (verifier b9: the post-cutoff half targets training-data memorisation); the freeze-memory-before-scoring link kept, since the verifier left the split unclear
- 2026-11-16 b66: Sources line from the LocAgent paper
- 2026-11-17 b68: Sources line from SWE-bench-Live
- 2026-11-17 f-b68: SWE-bench-Live Sources line corrected (verifier b68, log 10611): the note describes an LLM filter with an 'answer given in statement' class; statement unchanged
