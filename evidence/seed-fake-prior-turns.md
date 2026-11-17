---
name: Write fabricated prior turns into the transcript to set exposure
kind: technique
attached_to:
  - {to: memory-timing-schedule, as: technique}
---
Set exactly what an agent has seen, and when, by writing assistant tool calls and tool results into the transcript before its first real turn.

## Sources
- notes/items/gh-promtengineer-context-rot-lab.md: Hist class and build() in lab.py; one variant also writes the planted state to disk

## History
- 2026-11-16 b60: created from the context-rot-lab repo study
