---
name: A failure monitor fitted on one harness false-alarmed on others until refitted
kind: finding
attached_to:
  - {to: holdout-matches-the-claim, as: evidence+}
---
A monitor fitted on one harness false-alarmed at 0.958 on LangGraph; refitting on each deployment's healthy runs cut that to 0.000, and AutoGen's to 0.125, but LangGraph detection fell from 0.917 to 0.625. Host load alone varied latency 8.6x.

## Sources
- sources/repos/sunnydubey1111__agent-trajectory-sentinel.md: repo README; 24 held-out healthy episodes per framework; AutoGen's 12.5% missed the 5% budget out of sample

## History
- 2026-11-18 b158: created from the agent-trajectory-sentinel repo study
