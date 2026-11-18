---
name: Split a shell script for policy checks only when it is a plain chain
kind: technique
attached_to:
  - {to: guard-fails-closed, as: technique}
---
Before checking a shell script against command rules, split it into commands only when it is a plain chain joined by &&, ||, ; or |. Judge one with redirection, substitution, variables, globs or control flow as one opaque command.

## Sources
- notes/items/learn-chatgpt-com-docs-agent-configuration-rules.md: Codex's bash -lc handling for exec policy (read in code, unmeasured)
- sources/repos/openai__codex.md: codex-rs/prompts/templates/permissions/approval_policy/on_request.md: each segment is checked alone, and commands using redirection, substitution, env assignments or globs are not matched against rules (unmeasured)

## History
- 2026-11-17 b83: created from the Codex rules docs and code
- 2026-11-18 b146: Sources line from the OpenAI Codex repo study
