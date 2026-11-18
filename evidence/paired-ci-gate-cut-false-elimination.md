---
name: A paired-interval drop rule cut wrongly dropped prompts from 18.3% to 2.5%
kind: finding
attached_to:
  - {to: regularize-search-moves, as: evidence+}
---
In offline replay of a prompt search at budget 640, dropping prompts on point estimates wrongly eliminated 18.3% of reference-best prompts; a paired bootstrap interval gate plus an archive cut that to 2.5%, with no worse regret.

## Sources
- sources/repos/moonriver0922__DSAI6707-PACE.md: outputs/pace/gate1/PACE_GO_NOGO.md and README; 20 replay seeds on one frozen matrix; the archive doubled capacity (8 vs 16), so gate and archive are confounded

## History
- 2026-11-18 b142: created from the PACE repo study
