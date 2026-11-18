---
name: Only the fix stage holds write tools
kind: technique
attached_to:
  - {to: restraint-needs-a-missing-permission, as: technique}
---
In a two-stage agent, add write-action tools only to the fix stage; the read-only analysis stage has no tool that submits anything, so nothing is reported before a verified fix exists.

## Sources
- sources/repos/mozilla__bugbug.md: build-repair agent.py, fix_allowed_tools adds the action tools only for the fix stage; unmeasured

## History
- 2026-11-18 b143: created from the bugbug repo study
