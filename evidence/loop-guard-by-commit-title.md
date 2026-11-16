---
name: Stop a self-triggering bot workflow by its own commit title
kind: technique
attached_to:
  - {to: limits-outside-the-agent, as: technique}
---
A workflow that pushes commits which re-trigger it exits when the head commit title marks a bot commit. A person's commit with that title would also skip the job (inferred).

## Sources
- notes/items/gh-protocolbuffers-protobuf-blob-main-ci-push-auto-update-sh.md: ci/push_auto_update.sh; needed because a push with a personal token triggers workflows again

## History
- 2026-11-16 b38: created from protobuf's post-merge regeneration script
