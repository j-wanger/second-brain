---
repo: awslabs__git-secrets
url: https://github.com/awslabs/git-secrets
commit: 7d6b970cbd3c216353cb22b383b70c150140662e
studied: 2026-11-16
files_read: [README.rst]
---
A shell-script git hook that scans commits, commit messages and merges for regex-matched secrets (such as AWS keys) and rejects them.

## Nothing general

It is a generic pre-commit secret scanner with no agent, context, memory or evaluation angle; nothing in it says how to build, run or judge agents.
