---
name: Enforce a read-only plan mode by tool policy
kind: technique
attached_to:
  - {to: restraint-needs-a-missing-permission, as: technique}
---
Make plan mode a tool policy, not a prompt: allow only read, search, research and ask-user tools, and allow file writes only to markdown files in the session's plans folder, matched by an argument pattern.

## Sources
- sources/repos/google-gemini__gemini-cli.md: policies/plan.toml argsPattern; docs/cli/plan-mode.md; unmeasured
- sources/web/lucumr-pocoo-org-2025-12-17-what-is-plan-mode.md: one practitioner's inspection of Claude Code's plan mode (late 2025) found a prompt-injected markdown plan file with the file-writing tools still there and no other enforcement found (the case to avoid, unmeasured)

## History
- 2026-11-17 b129: created from the Gemini CLI repo study
- 2026-11-24 b186: Sources line added from Armin Ronacher's plan-mode post as the case to avoid; statement unchanged
