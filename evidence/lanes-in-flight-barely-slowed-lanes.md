---
name: Other agent lanes in flight barely slowed a lane
status: dropped
kind: finding
attached_to:
  - {to: cap-parallel-agents-at-the-constraint, as: evidence+}
---
Across 56 parallel agent lanes, the rank correlation between other lanes in flight and lane hours was 0.19; lanes with fewer than 1.5 others in flight had a median of 1.89 h against 2.70 h.

## Sources
- notes/items/pureadmin-qub-ac-uk-ws-portalfiles-portal-724967-lean-software-management-bbc-wo.md: the note author's check on one repository's lane ledgers; weak at n=56; about 2.2 lanes in flight against a cap of 4, so the cap seldom bound

## History
- 2026-11-16 b48: created from a note on the BBC Worldwide lean case study
- 2026-11-16 f-b48: dropped from the brain layer (verifier b48, log 7156): a project measurement, moved to that project's applies line
