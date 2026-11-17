---
name: A published memory benchmark claim did not match its committed run
kind: finding
attached_to:
  - {to: check-the-scoring-instrument, as: evidence+}
---
A post named four file tools including grep, but the committed benchmark code gave the agent only semantic search and an answer tool; its grader counted hedged answers containing the gold as correct and dropped adversarial questions.

## Sources
- notes/items/letta-com-blog-benchmarking-ai-agent-memory.md: locomo_benchmark.py lines 856-868 with grep, open and close commented out; utils.py grade_sample; _build_dataset drops category 5

## History
- 2026-11-16 b61: created from Letta's LoCoMo benchmarking post
