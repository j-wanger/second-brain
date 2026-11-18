---
name: Whether compression saves latency depends on the model's prefill speed
kind: finding
attached_to:
  - {to: judge-part-changes-by-whole-run, as: evidence+}
---
On JSON tool outputs, compression was a net latency win in 11/12 scenarios for one model and 12/12 for a slower one, but a net loss for a fast small model, such as -7201ms on 5K search results.

## Sources
- sources/repos/headroomlabs-ai__headroom.md: wiki/LATENCY_BENCHMARKS.md, v0.3.7, marked outdated; model time saved computed from assumed prefill rates, not measured calls

## History
- 2026-11-17 b130: created from the headroom repo study
