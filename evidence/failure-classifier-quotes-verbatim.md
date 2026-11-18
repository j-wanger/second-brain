---
name: A failure classifier must quote the failing assert, output and spec verbatim
kind: technique
attached_to:
  - {to: quote-bound-judgment, as: technique}
---
A model that attributes test failures must copy the failing assert and observed output verbatim and quote the spec (at least 12 characters) for a contradiction; over 20% classifier breakage rejects the batch.

## Sources
- notes/items/gh-eth-sri-testsuitebench.md: failure_attribution.py, MIN_VERIFIABLE_QUOTE
- notes/items/arxiv-org-abs-2610-13065.md: failure_attribution.py; mismatches are demoted and re-judged; batch rejected at 10 or more broken records and over 20%
- sources/repos/eth-sri__testsuitebench.md: repo study; a verdict pasted from a neighbouring record quotes another traceback and is caught; demoted records are judged once more

## History
- 2026-11-16 b27: created from TestSuiteBench
- 2026-11-16 b34: Sources line from the TestSuiteBench paper
- 2026-11-17 b124: Sources line from the TestSuiteBench repo study
