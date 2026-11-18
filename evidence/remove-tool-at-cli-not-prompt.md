---
name: Enforce a tool ban by removing the tool from the agent's tool set
kind: technique
attached_to:
  - {to: restraint-needs-a-missing-permission, as: technique}
---
To enforce or measure no execution, drop the shell tool from the agent's capability set at launch, keeping read, edit and search tools, so it never sees it. Check that no second execution path or mode stays open.

## Sources
- sources/repos/mathieu0905__To_Run_Or_Not_To_Run.md: agent_caller.py passes --disallowedTools Bash and avoids plan mode, which also blocks source edits; Codex has two exec paths and both must be off; added after reviewers rejected prompt-level compliance (unmeasured)

## History
- 2026-11-18 b139: created from the To Run or Not to Run artifact repo
