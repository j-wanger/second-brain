---
name: Absorb known agent input quirks deterministically at the tool boundary
kind: technique
attached_to:
  - {to: tool-interface-is-context, as: technique}
---
Fix input errors agents are seen to make in code at the tool's boundary: trim stray whitespace, and accept a partial ID when it matches exactly one item, returning an error when it is ambiguous.

## Sources
- notes/items/gh-wedow-ticket.md: ticket_path tries the exact file, then a substring glob; whitespace trimming added because agents pass stray spaces (CHANGELOG 0.3.2)

## History
- 2026-11-17 b74: created from tk (wedow/ticket)
