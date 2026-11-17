---
repo: chromiumos__repohooks
url: https://chromium.googlesource.com/chromiumos/repohooks
commit: 8bf15cc3bcb19fe7e43f76a73d0b4e45b2f459d6
studied: 2026-11-16
files_read: [README.md, PRESUBMIT.cfg, pre-upload.py]
---
ChromiumOS pre-upload hooks for `repo upload`: linters, license, whitespace, commit-message and blocked-term checks configured per repository through PRESUBMIT.cfg.

## Nothing general

A conventional pre-upload linting framework for human developers with no agent, LLM, context or evaluation angle (a grep of the README and the 3,715-line pre-upload.py for agent/LLM terms finds nothing).
