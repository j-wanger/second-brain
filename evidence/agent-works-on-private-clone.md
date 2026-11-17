---
name: The agent works on a private clone of a read-only repo
kind: technique
attached_to:
  - {to: agent-output-is-hostile-at-copy-out, as: technique}
---
Mount the repository read-only and let the agent work on a private clone inside its sandbox; its changes come back to the host as a git remote to diff, not as writes into the host tree.

## Sources
- notes/items/docker-com-blog-why-microvms-the-architecture-behind-docker-sandboxes.md: Docker Sandboxes clone mode; a non-interactive copy-out loop is unverified

## History
- 2026-11-16 b54: created from Docker's microVM sandboxes post
