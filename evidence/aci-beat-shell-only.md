---
name: An agent-shaped interface beat a plain shell on the same model
kind: finding
attached_to:
  - {to: tool-interface-is-context, as: evidence+}
---
On 300 SWE-bench Lite tasks with one model, an interface designed for the agent resolved 18.0% against 11.0% for a shell-only agent; removing its demonstration gave 16.3%.

## Sources
- notes/items/arxiv-org-abs-2405-15793.md: Section 5; single runs, no significance test

## History
- 2026-11-16 b49: created from SWE-agent
