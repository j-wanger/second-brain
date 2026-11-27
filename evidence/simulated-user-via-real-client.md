---
name: Let a simulated user drive the target through its real client
kind: technique
attached_to:
  - {to: simulated-attackers-pass-when-goal-fails, as: technique}
---
One source has the simulated user reach the target through the agent's real client protocol, returning only the assistant text. Its auto-approval of the target's permissions is a source detail, not authorized here.

## Sources
- sources/repos/harbor-framework__harbor.md: bridges/acp.py and RFC 0002 patch; a forced chat tool risks unnatural model behaviour (unmeasured)

## History
- 2026-11-17 b130: created from the Harbor repo study
- 2026-11-27 evaluation closeout: statement revised per evaluation/4 (sources/owner/2026-11-27-walkthrough-evaluation-4-test-claims.md; review/evaluation-4-idea-rewordings-2026-11-27.md); Atlas recording at the evaluation theme closeout.
