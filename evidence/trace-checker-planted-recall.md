---
name: A rule-based trace checker caught planted fabrication and tampering with no false alarms
kind: finding
attached_to:
  - {to: measure-checker-on-a-panel, as: evidence+}
---
On a planted set of 100 runs, a rule-based trace checker had zero false alarms on controls; recall was 0.98 for tampering, 0.93 for fabricated output, 0.53 for success-over-failure (sub-type 3) and 0.47 for sub-type 1.

## Sources
- notes/items/gh-azimuth-labs-git-agent-trace-integrity.md: results/README.md, set D2; five rule changes made after seeing evaluation data are disclosed
- sources/repos/Azimuth-Labs-Git__agent-trace-integrity.md: results/README.md; tests the authors' own blind-written phrasings, a regression test, not a rate

## History
- 2026-11-16 b44: created from agent-trace-integrity; checker scored on planted cases and controls
- 2026-11-16 f-b44: statement names only sub-type 3 as success-over-failure (verifier b44, log 6449)
- 2026-11-17 b89: Sources line from the repo note
