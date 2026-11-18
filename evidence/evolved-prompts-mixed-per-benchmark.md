---
name: An overall prompt-evolution gain hid a loss on one benchmark
kind: finding
attached_to:
  - {to: no-weighted-composite-score, as: evidence+}
---
Evolved prompts were reported at +6.4 points overall on a set of benchmarks, while one of them, HoVer, went down 0.9 points.

## Sources
- notes/items/gh-algorithmicsuperintelligence-openevolve.md: examples/llm_prompt_optimization README; whether evolution and reporting used disjoint data is unverified
- sources/repos/algorithmicsuperintelligence__openevolve.md: the repo study: HotpotQA 77.93% to 88.62%, HoVer 43.83% to 42.90%; single run, no variance; another doc in the repo cites +23% for HotpotQA

## History
- 2026-11-16 b20: created from OpenEvolve
- 2026-11-17 b111: Sources line from the OpenEvolve repo study; statement unchanged
