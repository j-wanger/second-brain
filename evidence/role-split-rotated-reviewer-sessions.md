---
name: One reviewer session per role, rotated after a few audits
kind: technique
attached_to:
  - {to: independent-verifier, as: technique}
---
Keep one reviewer conversation per project, session and role, briefed once and kept through retries, retired after 3 audits (stop supervisor every 6). Commit review and stop supervision run in separate sessions, so one cannot contaminate or pre-approve the other.

## Sources
- sources/repos/rladr-org__reviewer-agent.md: reviewer_state.py audit limit, CHANGELOG rotation of the stop supervisor so its per-stop cost stops growing; unmeasured

## History
- 2026-11-18 b153: created from the reviewer-agent repo study
