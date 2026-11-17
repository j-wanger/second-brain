---
name: Start a checker with no project context and a harness-held tool allowlist
kind: technique
attached_to:
  - {to: independent-verifier, as: technique}
---
Start a checker or child agent with no context files, skills, prompt templates or extensions, a fixed prompt and a harness-enforced tool allowlist, such as read-only tools, registered only and blocked again in a tool-call handler.

## Sources
- notes/items/gh-championswimmer-pi-subagent-manager.md: one pi extension; read, not run; children share the parent's process and OS permissions
- notes/items/gh-jkeskikangas-pi-verified-goal.md: the auditor runs as a separate pi process with no session, skills, prompt templates, context files or extensions, read-only tools and a fixed system prompt
- notes/items/gh-tianyucodings-jevharness.md: the JevHarness reflection proposer runs with no tools, empty MCP config, safe mode and no session persistence, so it can only read the prompt and return JSON
- notes/items/gh-narumiruna-pi-extensions.md: pi-subagents runs each job as a fresh no-session process with read-only default tools and a self-contained task; four open requests of 48 KiB, one of five terminal states
Sources

## History
- 2026-11-16 b14: created from pi-subagent-manager
- 2026-11-16 b14: Sources line from pi-verified-goal; statement widened (this batch's own item) to cover a separate judge process
- 2026-11-16 b24: gained a Sources line from JevHarness
- 2026-11-16 b53: Sources line from pi-extensions
notes/items/gh-mdalexandre-claude-code-lean-agents.md: lean subagents use a tools allowlist with no skill or tool-server tools, skip the project rules file, and carry a few numbered house rules in a fixed body
