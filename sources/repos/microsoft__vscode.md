---
repo: microsoft__vscode
url: https://github.com/microsoft/vscode
commit: b8538dd7119b2e2727456d6fc6bbb9fc92cb937d
studied: 2026-11-16
files_read: [AGENTS.md, README.md, src/server-main.ts, src/bootstrap-import.ts]
---
A partial checkout of the VS Code editor: only bootstrap entry points, a few base/node utilities and the terminal pty host (60 source files); the chat and agent code is not present.

## Nothing general
The checkout holds editor bootstrap and terminal-process plumbing, and its AGENTS.md only points to a Copilot instructions file that is absent, so there is no agent or context mechanism to extract.
