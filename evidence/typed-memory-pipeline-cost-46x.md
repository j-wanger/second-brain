---
name: A typed memory pipeline cost 46x the tokens of verbatim memory per success
kind: finding
attached_to:
  - {to: cost-beside-accuracy, as: evidence+}
---
On a multi-session coding memory benchmark, a typed consolidation pipeline used 348,639 tokens per successful task against 7,509 for verbatim event memory (46.4x); raw-only memory cost 0.9x verbatim at near-equal success (0.712 vs 0.727).

## Sources
- sources/repos/iroiro147__dreambench-swe.md: CONFIRMATORY-COST.md, earlier 22-trap fold (n=66); tokens summed across result directories; in the later fold the dollar cost-per-success ratio was 0.970, so token and dollar views disagree

## History
- 2026-11-17 b133: created from the DreamBench-SWE repo study
