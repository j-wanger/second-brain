---
name: On one hand-authored lesson-recall set with one embedder, adding vectors to words raised recall, almost all in the paraphrase class
kind: finding
attached_to:
  - {to: hybrid-retrieval, as: evidence+}
---
On a hand-authored golden set (40 rules, 30 requests) split into failure-targeted query classes, recall_any@3 was 0.967 with a vector (one embedder, qwen3-embedding:0.6b) and 0.800 on words alone; the gap was the paraphrase class (0.833 against 0.167). One run.

## Sources
- sources/repos/kirodotdev__KiroCrew.md: kirocrew bench lesson-recall, one embedding model (qwen3-embedding:0.6b), single run, no intervals; per-class query counts not given in the note

## History
- 2026-11-23 b181: created; keyword match missed paraphrased requests that embeddings caught
- 2026-11-24 f-b181: verifier b181 (log 23289): statement and name now name the single embedder measured, and the name no longer reads the hybrid arm as vectors alone
