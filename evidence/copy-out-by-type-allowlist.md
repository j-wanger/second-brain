---
name: Copy agent state out by file-type allowlist, never the tree
kind: technique
attached_to:
  - {to: agent-writable-state-is-attack-surface, as: technique}
---
Copying an agent container's state to the host, copy only an allowlisted file type, skip symlinked directories, namespace every destination and ask for confirmation, so the container cannot plant files a host agent loads, such as memory notes.

## Sources
- notes/items/gh-trailofbits-claude-code-devcontainer.md: install.sh sync_one_container copies only *.jsonl; unmeasured
- sources/repos/trailofbits__claude-code-devcontainer.md: install.sh copies only *.jsonl logs under a -devcontainer-<project> key after a prompt, since copying all would plant memory files the host loads

## History
- 2026-11-16 b24: created from Trail of Bits' devcontainer
- 2026-11-18 b160: Sources line from the trailofbits claude-code-devcontainer repo study; statement unchanged
