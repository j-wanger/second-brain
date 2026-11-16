---
name: Use one parser for the retry decision and the verdict
kind: technique
attached_to:
  - {to: answers-code-reads-go-through-typed-tools, as: technique}
---
Let the retry decision and the final verdict read an agent's output through the same parser; a second, looser reader can accept output the verdict reader cannot read.

## Sources
- notes/items/arxiv-org-abs-2608-02464.md: checks reuse the monitor's parser; the looser-reader failure is the note's inference about one watchdog

## History
- 2026-11-16 b33: created from Real-Time Detection and Repair of LLM Agent Failures
