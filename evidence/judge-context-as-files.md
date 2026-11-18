---
name: Hand a judge its material as listed files
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
Write a judge's material (transcript, diff, final message) to files and list each with path and size in the prompt; inline excerpts are cut at a cap (default 64 KiB) with a pointer to the full file.

## Sources
- sources/repos/alibaba__skill-up.md: agent_judge.go and proposal 0004; inlining the whole transcript into one command line had failed with argument list too long

## History
- 2026-11-17 b112: created from the skill-up repo study
