---
name: Query-selected excerpts answered worse than full sessions
kind: finding
attached_to:
  - {to: raw-value-summary-key, as: evidence+}
---
Replacing full retrieved sessions with query-selected excerpts lowered answers on a frozen 60-question holdout from 53/60 to 48/60, with zero improved and five worsened, paired difference -8.3 points, interval [-16.7, -1.7].

## Sources
- sources/repos/garrytan__gbrain.md: docs/eval/ANSWER_PACKET_RESULTS.md; interval covers question sampling only; one byte-identical prompt still flipped

## History
- 2026-11-17 b126: created from the gbrain repo study
