---
name: A post-merge regeneration bot added commits, check runs and upkeep
kind: finding
attached_to:
  - {to: parallel-tasks-collide-in-shared-files, as: evidence+}
---
A bot regenerating committed files after each merge made 17 of the last 100 main commits; two sampled ones each drew 8 check runs. About half its script's commits pinned its toolchain, and a runner image update broke it.

## Sources
- notes/items/gh-protocolbuffers-protobuf-blob-main-ci-push-auto-update-sh.md: git history of the script and workflows; one repository

## History
- 2026-11-16 b38: created from protobuf's post-merge regeneration script
