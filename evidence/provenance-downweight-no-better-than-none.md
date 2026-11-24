---
name: On LongMemEval, content screening caught no poisoned memories and one system's shipped provenance down-weight did no better than no defense
kind: finding
attached_to:
  - {to: write-provenance-gate, as: evidence-}
---
On LongMemEval, content screening at write rejected 0 of 360 poisoned memories; one system's shipped provenance down-weight matched no defense (p=0.80); a stronger weight worked only by excluding untrusted content; accuracy fell to 0.0417 when answer evidence arrived untrusted.

## Sources
- sources/web/arxiv-2608-21230.md: single-author preprint; one benchmark and one implementation's provenance weighting; with mostly benign untrusted content, accuracy rose from 0.3167 to 0.7000; the author's bounded-occupancy proposal is not tested against labels shown to the model; the 0 of 360 is for a trigger-word content screen at one setting, which flagged 1.5% of trigger-word-laden benign text

## History
- 2026-11-24 b189: created from the memory-poisoning provenance preprint, against write-provenance-gate
- 2026-11-24 f-b189: verifier b189 (log 23596): unclear item settled from the source note: Sources now says the content screen was a trigger-word screen at one setting that flagged 1.5% of trigger-word-laden benign text; statement and evidence- unchanged
