---
name: One narrow write tool per case, not one tool with mode flags
kind: technique
attached_to:
  - {to: tool-interface-is-context, as: technique}
---
Split a write action into several narrow tools, each taking only the parameters its own case needs, such as separate submit and update tools, so a wrong optional argument cannot turn an update into a create.

## Sources
- sources/repos/mozilla__bugbug.md: docs/hackbot/actions.md, submit_patch and update_patch kept separate as the general pattern for write actions; unmeasured

## History
- 2026-11-18 b143: created from the bugbug repo study
