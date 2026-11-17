---
name: Write fabricated prior turns into the transcript to set exposure
kind: technique
attached_to:
  - {to: memory-timing-schedule, as: technique}
---
Set exactly what an agent has seen, and when, by writing assistant tool calls and tool results into the transcript before its first real turn.

## Sources
- notes/items/gh-promtengineer-context-rot-lab.md: Hist class and build() in lab.py; one variant also writes the planted state to disk
- sources/repos/PromtEngineer__context-rot-lab.md: lab.py Hist builds a truncated doc read, a wrong self-note and the agent's own buggy write as prior turns

## History
- 2026-11-16 b60: created from the context-rot-lab repo study
- 2026-11-17 b102: Sources line from the context-rot-lab repo note (sources/repos path)
