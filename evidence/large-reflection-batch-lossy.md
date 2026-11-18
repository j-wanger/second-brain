---
name: A large reflection batch compresses lossily and lowers accuracy
kind: finding
attached_to:
  - {to: keep-loaded-context-small, as: evidence+}
---
Raising a prompt optimizer's reflection batch from 3 to 100 dropped accuracy on a financial reasoning benchmark from 87.0% to 72.5%; the authors read it as the aggregator compressing many reflections lossily, keeping generic patterns.

## Sources
- sources/repos/gepa-ai__gepa.md: Combee post on top of GEPA with DeepSeek-V3.1; trial counts and Combee's own numbers only in figures and the linked paper

## History
- 2026-11-17 b127: created from the GEPA repo study
