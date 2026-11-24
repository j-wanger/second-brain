---
name: On reasoning benchmarks, multi-agent debate often failed to beat simple single-agent baselines despite more compute
kind: finding
attached_to:
  - {to: cost-beside-accuracy, as: evidence+}
---
A systematic evaluation on reasoning benchmarks found multi-agent debate often failed to outperform chain-of-thought and self-consistency single-agent baselines, even when consuming significantly more inference-time computation.

## Sources
- sources/web/arxiv-2502-08788.md: the authors trace earlier claims to limited benchmark coverage, weak baseline comparisons and inconsistent setups; they propose model heterogeneity as a remedy, with no numbers in the fetched text

## History
- 2026-11-24 b185: created from the multi-agent debate evaluation paper
- 2026-11-24 f-b185: verifier b185 (log 23471): name scoped to reasoning benchmarks, as the statement and source are
