---
name: Keep the mount allowlist where the agent cannot edit it
kind: technique
attached_to:
  - {to: guard-the-boundary-out-of-reach, as: technique}
---
Allow extra mounts only under roots listed in a file outside the project that the agent cannot edit, and check each path by realpath against blocked patterns such as .ssh and .aws.

## Sources
- notes/items/gh-nanocoai-nanoclaw.md: mount-security module; its own comment says the check covers only the mount root, so allowing a home directory mounts every credential below it

## History
- 2026-11-16 b22: created from a personal chat-agent repo
