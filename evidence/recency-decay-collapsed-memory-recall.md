---
name: A default recency decay collapsed episodic memory retrieval
kind: finding
attached_to:
  - {to: memory-fit-for-use, as: evidence+}
---
A default recency decay of 0.03 a day (23-day half-life) in episodic ranking dropped strict session recall@1 on LoCoMo from 0.4742 with decay neutral to 0.0814 with real time gaps; only 73 queries exposed 5 distinct sessions.

## Sources
- sources/repos/kirodotdev__KiroCrew.md: memory-benchmarks.md; the two columns are not directly comparable runs, decay is confounded with a score-rounding collapse, one embedder, re-measurement outstanding

## History
- 2026-11-18 b135: created from the KiroCrew repo study; age alone buried relevant old memories
