---
name: Three context-trimming flags cut a headless reviewer's prompt tokens
kind: finding
attached_to:
  - {to: keep-loaded-context-small, as: evidence+}
---
A tool allowlist, a strict tool-server config with no servers, and project-only settings cut a headless reviewer's prompt from 54,814 to 38,322 tokens before it read anything.

## Sources
- sources/repos/umputun__revmux.md: .claude/rules/executor.md; one measurement on one machine's config, claude 2.1.260; per-flag savings depend on the config, and instruction files still load

## History
- 2026-11-18 b161: created from the revmux repo note
