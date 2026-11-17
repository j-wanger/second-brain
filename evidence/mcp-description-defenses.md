---
name: "Show full tool descriptions, pin them by hash, and bound cross-server data flow"
kind: technique
attached_to:
  - {to: tool-descriptions-are-untrusted-input, as: technique}
---
Show users the full tool descriptions, pin server and tool versions with a hash, add boundaries and data-flow rules between servers, and guard the data going into and out of tools.

## Sources
- notes/items/invariantlabs-ai-blog-mcp-security-notification.md: the post's proposed fixes; they also point to the authors' own product

## History
- 2026-11-17 b69: created from Invariant Labs' MCP security post
