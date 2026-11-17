---
name: "Flag hidden-instruction markers in tool and skill text"
kind: technique
attached_to:
  - {to: tool-descriptions-are-untrusted-input, as: technique}
---
Check tool or skill text deterministically for hidden-instruction markers, such as IMPORTANT blocks or long runs of spaces that push a payload off-screen.

## Sources
- notes/items/invariantlabs-ai-blog-mcp-security-notification.md: the note's proposed check, from the post's payloads; untested

## History
- 2026-11-17 b69: created from Invariant Labs' MCP security post
- 2026-11-17 f-b69: project component name dropped from the Sources line and the use moved to an applies line (verifier b69, log 10761); statement unchanged
