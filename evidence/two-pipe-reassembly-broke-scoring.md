---
name: Reassembling two output pipes on the host broke scoring about three times in four
kind: finding
attached_to:
  - {to: check-the-scoring-instrument, as: evidence+}
---
When stdout and stderr were read as separate pipes and joined on the host, a fixture run failed scoring roughly three times in four: the results line landed outside the marker window, reported as no test results parsed.

## Sources
- sources/repos/bugyal__skeptic.md: docs/decisions.md; one fixture, the tool author's own observation

## History
- 2026-11-17 b117: created from the skeptic repo study
