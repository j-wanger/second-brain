---
name: Give an agent the non-interactive form of every command
kind: technique
attached_to:
  - {to: tool-interface-is-context, as: technique}
---
A CLI that picks interactivity from a TTY check also takes explicit overrides, and its agent skill gives a flag form for every command, since under a PTY bare commands open prompts or full-screen interfaces and block forever.

## Sources
- sources/repos/github__gh-stack.md: config.go IsInteractive and the skill's flag table; read, not run

## History
- 2026-11-17 b128: created from the gh-stack repo study
