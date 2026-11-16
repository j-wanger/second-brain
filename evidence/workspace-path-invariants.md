---
name: Check the agent's working path before each run
kind: technique
attached_to:
  - {to: guard-the-boundary-out-of-reach, as: technique}
---
Before running, check that the agent's working directory equals its workspace, that the path stays under the root with symlinks resolved segment by segment, and that names are sanitized, with a hash suffix whenever sanitizing changed them.

## Sources
- notes/items/gh-openai-symphony.md: SPEC 9.5, workspace.ex and path_safety.ex; the spec itself says path checks are not isolation
- notes/items/gh-microsoft-debug-gym.md: debug-gym workspace.py refuses any path outside /testbed by commonpath

## History
- 2026-11-16 b22: created from Symphony
- 2026-11-16 b28: Sources line added, from debug-gym
