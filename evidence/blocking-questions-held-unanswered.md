---
name: Peers received blocking questions and kept working
kind: finding
attached_to:
  - {to: shared-work-view-carries-coordination, as: evidence+}
---
Over 62 timed-out blocking questions, the peer held the message in 58 yet took a median 7 more actions without replying; a longer timeout would rescue 4/61 at 120s.

## Sources
- sources/repos/cooperbench__CooperBench.md: CHANGELOG.md; two runs; the timeouts' cost (about 10% of agent-alive time) did not correlate with pass rate (rho +0.25, p 0.31), so the authors call the BLOCKED marker a compute-efficiency fix

## History
- 2026-11-17 b120: created from the CooperBench repo study
- 2026-11-17 f-b120: verifier b120 (log 16790): last sentence dropped; the non-correlation (rho +0.25, p 0.31) is of the timeouts' cost with pass rate, not of the BLOCKED marker; moved to the Sources line as a limit on the support
