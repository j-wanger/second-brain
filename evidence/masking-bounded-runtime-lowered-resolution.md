---
name: Observation masking cut runtime once but lowered resolution
kind: finding
attached_to:
  - {to: learn-the-context-policy, as: evidence+}
  - {to: keep-loaded-context-small, as: evidence-}
---
On the same 10 instances, observation masking resolved 20% against 30% with no management, generated 80% against 70%, and took 63 against 90 minutes, its worst instance 6.5 against 73 minutes.

## Sources
- sources/repos/pepealonso95__TDAD.md: RESEARCH_SUMMARY.md; single runs; confounded with trimmed prompts; masking with the original prompts took 194 min, so the runtime gain did not hold

## History
- 2026-11-18 b148: created from the TDAD repo study
- 2026-11-18 f-b148: verifier b148 (log 19869): also attached as evidence- to keep-loaded-context-small; masking is collapse-old-observations, a technique of that idea, and this is its measured result (resolution 20% against 30%); statement unchanged
