---
repo: stryker-mutator__stryker-js
url: https://github.com/stryker-mutator/stryker-js
commit: 8f24ef0be3a2119fc44ac48bfce58930ab2c9032
studied: 2026-11-16
files_read: [README.md, CONTRIBUTING.md, .devcontainer/devcontainer.json, .devcontainer/devcontainer-lock.json]
---
A mutation testing framework for JavaScript and TypeScript, with plugins for many test runners; its only agent-facing content is a devcontainer for running a coding agent.

## Items

### 1. technique: Contributors run the coding agent inside a devcontainer named "Claude Code Sandbox" that installs the agent CLI in an Ubuntu base image, keeping its shell commands off the host machine.
file: `.devcontainer/devcontainer.json`
> "name": "Claude Code Sandbox",
> "image": "mcr.microsoft.com/devcontainers/base:ubuntu",
file: `.devcontainer/devcontainer.json`
>   "postCreateCommand": "sudo chown -R vscode:vscode /workspaces/stryker-js/.pnpm-store && npm install -g @anthropic-ai/claude-code"
