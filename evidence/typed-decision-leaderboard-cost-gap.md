---
name: On typed decisions, the top LLM led by points at far higher cost and latency
kind: finding
attached_to:
  - {to: cost-beside-accuracy, as: evidence+}
---
On non-agentic typed decisions, the top closed LLM scored 81.1% accuracy at 2,293 ms and $10.38 per thousand requests; an open 31B model scored 73.9% at 60 ms, and a small decision model 72.6% at $0.05.

## Sources
- sources/repos/TianyuCodings__S1-Arena.md: README leaderboard; probability sources differ by family (verbalized against log-probabilities), some closed models could not turn reasoning off, open-model cost in GPU-seconds; the configuration is marked provisional

## History
- 2026-11-17 b106: created from the S1-Arena repo study
