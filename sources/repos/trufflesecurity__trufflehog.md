---
repo: trufflesecurity__trufflehog
url: https://github.com/trufflesecurity/trufflehog
commit: 188766766fd81cde66e5500b0db0379235637134
studied: 2026-11-16
files_read: [README.md, .cursor/skills/dep-updates/SKILL.md, .claude/skills/dep-updates, .codex/skills, .captain/config.yaml]
---
TruffleHog is a secret scanner (Go) that finds credentials across many sources and verifies them; its only agent-facing material is one dependency-update skill shared by Cursor, Claude and Codex via symlinked skill directories.

## Items

### 1. instance: Fan sub-agents out for read-only research and review, but keep all writes to shared state (go.mod/go.sum) in one coordinating agent (unmeasured)
file: `.cursor/skills/dep-updates/SKILL.md`
> - Use sub-agents for per-package advisory and diff review, but keep `go.mod` / `go.sum` edits in a single coordinating agent.
file: `.cursor/skills/dep-updates/SKILL.md`
> - Use sub-agents wherever practical for read-only research and independent validation; keep `go.mod` and `go.sum` edits under one coordinating agent.

### 2. instance: An agent adopting a new dependency version first has a sub-agent review the release notes and diff for supply-chain signals, and checks that scanner-reported fixed versions actually exist (unmeasured)
file: `.cursor/skills/dep-updates/SKILL.md`
> - Verify that any advisory-listed "fixed version" actually exists upstream before planning around it; scanners can report versions that are not yet published.
> - For each incoming dependency update, spawn a sub-agent to inspect the new version for malicious or suspicious supply-chain changes before you adopt it.
> - Have the sub-agent review release notes and the module diff for typosquat signals, maintainer churn, unexpected build tags or generated code, obfuscated code, unexpected network or process behavior, credential or filesystem access, and unexplained new transitive dependencies.
