---
repo: mozilla__treeherder
url: https://github.com/mozilla/treeherder
commit: bc23c2de41ac6c286cd2110d1062d870444b6b48
studied: 2026-11-16
files_read: [README.md, .gitignore, docs/accessing_data.md, treeherder/config/settings.py]
---
Treeherder is Mozilla's CI results dashboard and ingestion service (Django backend, React UI) for builds and tests.

## Nothing general

The repo is a CI reporting service with no agent, LLM, prompt or context-handling code; the only agent-adjacent text is CLAUDE.md being gitignored.
