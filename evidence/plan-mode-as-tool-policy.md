---
name: Enforce a read-only plan mode by tool policy
kind: technique
attached_to:
  - {to: restraint-needs-a-missing-permission, as: technique}
---
Make plan mode a tool policy, not a prompt: allow only read, search, research and ask-user tools, and allow file writes only to markdown files in the session's plans folder, matched by an argument pattern.

## Sources
- sources/repos/google-gemini__gemini-cli.md: policies/plan.toml argsPattern; docs/cli/plan-mode.md; unmeasured

## History
- 2026-11-17 b129: created from the Gemini CLI repo study
