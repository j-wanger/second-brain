---
name: An agent may lock files but only the user can unlock them
kind: technique
attached_to:
  - {to: guard-the-boundary-out-of-reach, as: technique}
---
Give the agent a lock tool that sets the filesystem immutable flag on paths it was told not to touch; keep removal out of its reach (a blocked unlock command, a root-only socket), so only the user can undo it.

## Sources
- sources/repos/kenneth-ge__claybuddy.md: immutability.py; the tool description says to lock before making changes
- sources/repos/kenneth-ge__opencode-context-engineering.md: lock.ts asks a daemon over a Unix socket to set the flag; the public socket can only add or list locks, removal needs a root-only admin socket

## History
- 2026-11-18 b135: created from the ClayBuddy repo study
- 2026-11-18 b135: Sources line from the opencode-context-engineering repo study; statement widened from a blocked unlock command to any removal route out of the agent's reach, since this source keeps it behind a root-only socket
