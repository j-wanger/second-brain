---
name: Say so when a command printed nothing, and when output was clipped
kind: technique
attached_to:
  - {to: tool-output-states-its-limits, as: technique}
---
When a command succeeds with no output, return an explicit message saying it ran successfully and produced no output; when long output is clipped, add a note saying so.

## Sources
- notes/items/arxiv-org-abs-2405-15793.md: config/default.yaml and agents.py templates

## History
- 2026-11-16 b49: created from SWE-agent
