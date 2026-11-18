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
- +1 more like these: notes/items/gh-mdalexandre-claude-code-lean-agents.md (lean subagents use a tools allowlist with no skill or tool-server tools, skip the project rules file, and carry a few numbered house rules in a fixed body)
- sources/repos/google__elephant-goldfish-model.md: reviewers: Read, Grep, Glob; omitClaudeMd
- sources/repos/mdalexandre__claude-code-lean-agents.md: repo study; tools allowlist without Skill or mcp__ tools, omitClaudeMd, house rules in the body
- sources/repos/manaflow-ai__cmux.md: tab-title summaries of untrusted agent transcripts run the agent CLI with --no-tools, --no-session, --no-skills, --no-prompt-templates and --no-context-files; agents without a verified tool-less mode are skipped (unmeasured)

## History
- 2026-11-16 b14: created from pi-subagent-manager
- 2026-11-16 b14: Sources line from pi-verified-goal; statement widened (this batch's own item) to cover a separate judge process
- 2026-11-16 b24: gained a Sources line from JevHarness
- 2026-11-16 b53: Sources line from pi-extensions
- 2026-11-17 f-b74: verifier b74 (log 11313): the gh-mdalexandre-claude-code-lean-agents line written as a bare line after History moved into ## Sources as an uncounted '+1 more' line (five counted lines cannot be reordered to fit), stray heading text removed; statement unchanged
- 2026-11-17 b129: Sources line from the Elephant-Goldfish repo study; statement unchanged
- 2026-11-17 b134: Sources line from the pi-verified-goal repo study; statement unchanged
- 2026-11-18 f-b134: jkeskikangas__pi-verified-goal line removed (verifier b134, log 18412): the same auditor of the same repository is cited twice
- 2026-11-18 b143: Sources line from the pi-extensions repo study
- 2026-11-18 f-b139: verifier b139 (log 19100): Sources line from the cmux repo study, moved from summarize-tool-output-in-side-call
- 2026-11-18 f-b143: narumiruna__pi-extensions line removed (verifier b143, log 19380): the same repository's same claim is already cited on this item (gh-narumiruna-pi-extensions)
