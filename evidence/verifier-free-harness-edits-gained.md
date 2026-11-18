---
name: Verifier-free per-task harness edits raised judged scores
kind: finding
attached_to:
  - {to: self-correction-needs-external-signal, as: evidence-}
---
Editing the harness per task from run contrasts, with no verifier, gained +11.5 on one workplace benchmark, +4.5 on another and +11.8 pp on a third at k = 1; parallel k = 5 added about 3 to 7 more.

## Sources
- notes/items/arxiv-org-abs-2610-14224.md: Tables 1-3; three runs, no significance tests; rubric and LLM-judged benchmarks; editor model stronger than executor
- notes/items/gh-google-research-harness2.md: README restates the gains, LLM-rubric judged, unverified against the paper

## History
- 2026-11-16 b30: created from Harness^2
- 2026-11-16 b31: Sources line from the Harness2 repo; statement unchanged
- 2026-11-17 b129: Sources line from the Harness2 repo study; statement unchanged
- 2026-11-17 f-b129: duplicate google-research__harness2 line removed (verifier b129, log 17863): a second study of one repository is not a second source; the gh-google-research-harness2 line already records the README's restated gains
