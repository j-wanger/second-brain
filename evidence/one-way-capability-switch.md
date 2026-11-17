---
name: Drop a risky capability partway through a session, one way only
kind: technique
attached_to:
  - {to: lethal-trifecta, as: technique}
---
A session may change which capabilities it holds, one way only: for example, start with untrusted input and outbound access to browse, then cut off outbound communication before touching internal systems.

## Sources
- notes/items/ai-meta-com-blog-practical-ai-agent-security.md: Meta's Agents Rule of Two post (2025); a design rule, unmeasured

## History
- 2026-11-17 b83: created from Meta's Agents Rule of Two post
