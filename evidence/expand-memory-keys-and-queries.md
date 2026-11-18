---
name: Add keywords to memories at write time and expand the task into several queries at read time
kind: technique
attached_to:
  - {to: memory-index-retrieve-read, as: technique}
---
At write time a model appends task-relevant keywords to each memory. At read time it expands the task into 3-4 search queries, takes the top 2 per query, removes duplicates and strips the keywords before injecting.

## Sources
- sources/repos/facebookresearch__PAHF.md: memory/utils.py, optional retrieval augmentation (unmeasured)

## History
- 2026-11-17 b125: created from the PAHF repo study
