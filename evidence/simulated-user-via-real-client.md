---
name: Let a simulated user drive the target through its real client
kind: technique
attached_to:
  - {to: simulated-attackers-pass-when-goal-fails, as: technique}
---
Have the simulated user reach the target agent through the agent's real client protocol, not a bespoke chat tool, with permissions auto-approved and only the consolidated assistant text returned, so the user never sees tool calls or thinking.

## Sources
- sources/repos/harbor-framework__harbor.md: bridges/acp.py and RFC 0002 patch; a forced chat tool risks unnatural model behaviour (unmeasured)

## History
- 2026-11-17 b130: created from the Harbor repo study
