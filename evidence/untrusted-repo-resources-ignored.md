---
name: A child agent ignores an untrusted repo's own settings and prompts
kind: technique
attached_to:
  - {to: content-keeps-its-trust-tier, as: technique}
---
When a sub-agent targets a repository not marked trusted, it still runs, but that repository's settings, extensions, skills, prompts and system prompt files are ignored and a warning is shown, so a cloned repo cannot instruct the child.

## Sources
- sources/repos/AlexParamonov__pi-subagents-lite.md: src/spawn/project-trust.ts and README; an undecided target counts as untrusted unless the global default is always; unmeasured

## History
- 2026-11-17 b87: created from a second pi-subagents-lite note
