---
name: Hand off as a typed record claimed once
kind: technique
attached_to:
  - {to: persist-state-before-context-loss, as: technique}
---
Write a session handoff as a typed, bounded record (summary, open questions, next steps, files touched), claimed once by a guarded state flip; a newer automatic handoff expires older ones, and a still-live source session's handoff is not taken.

## Sources
- notes/items/gh-akitaonrails-ai-memory.md: ai-memory handoff tool and store transaction; 10-minute quiet period marks a live session (unmeasured)

## History
- 2026-11-16 b31: created from ai-memory
