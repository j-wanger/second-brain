---
name: Lower reasoning effort held review quality at much lower cost
kind: finding
attached_to:
  - {to: cost-beside-accuracy, as: evidence+}
---
Benchmarking a cross-model review peer on reversed bug fixes, dropping reasoning from high to medium held quality within noise at ~30-70% lower token cost; a cheaper model at xhigh tied detection at ~0.30x API cost.

## Sources
- sources/repos/EveryInc__compound-engineering-plugin.md: blind judge from another model family, 3-vote majority; n per cell not stated; results as ranges across languages; the mean overstated savings by ~2x against the median; scored on findings only, one arm showed 50% where true detection was 79%

## History
- 2026-11-17 b93: created from the compound-engineering plugin repo study
