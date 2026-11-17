---
repo: evilmartians__lefthook
url: https://github.com/evilmartians/lefthook
commit: 79bbe569fc86d3c4f70b356082a9e441805728de
studied: 2026-11-16
files_read: [README.md, AGENTS.md, CLAUDE.md, .agents/rules/unit_tests.md, docs/configuration/ai.md, internal/config/ai.go, internal/command/install_ai.go, .lefthook.yml, internal/command/uninstall_ai.go, internal/command/install_ai_test.go, CHANGELOG.md]
deepened: 2026-11-16
---
Lefthook is a Go Git-hooks manager; a beta `ai:` config key extends it to generate lifecycle hooks for coding-agent CLIs so agents run the same checks as Git hooks.

## Items

### 1. technique: One config maps coding-agent lifecycle events (Claude/Codex Stop, PreToolUse, Copilot postToolUse) to shared check jobs; install generates each provider's hook file, replaces only its own entries, and rejects references to undefined hooks.
file: `docs/configuration/ai.md`
> Declare LLM agent hooks directly in `lefthook.yml`. During `lefthook install`, lefthook generates the provider-specific settings file so that the agent calls `lefthook run <hook>` when the event fires.
file: `docs/configuration/ai.md`
> ai:
>   claude:
>     Stop: validate
>     PreToolUse: security-check
>   codex:
>     Stop: validate
>   cursor:
>     stop: validate
>     preToolUse: security-check
>   copilot:
>     postToolUse: validate
file: `docs/configuration/ai.md`
> Claude, Codex, and Cursor preserve user-authored entries in their settings files. On `lefthook install`, old lefthook-managed entries are replaced with fresh ones derived from the current config. On `lefthook uninstall`, lefthook-managed entries are stripped while user-authored entries stay intact.
file: `internal/command/install_ai.go`
> // validateAIHooks ensures every hook name referenced under the ai: key points to
> // a hook that is actually defined in the config. This catches typos early instead
> // of silently writing a `lefthook run <typo>` command that fails when the agent
> // event fires.

### 2. instance: Agent instructions kept in one AGENTS.md, with CLAUDE.md pointing to it, and a path-scoped rule file (frontmatter `paths:`) that applies only to test files (unmeasured).
file: `CLAUDE.md`
> See [AGENTS.md](AGENTS.md) for build commands, directory map, and contribution rules.
file: `.agents/rules/unit_tests.md`
> paths:
>   - "internal/**/*_test.go"
