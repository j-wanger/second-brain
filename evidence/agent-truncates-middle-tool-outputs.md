---
name: A truncate tool the agent calls, cutting middle tool outputs to retrievable stubs
kind: technique
attached_to:
  - {to: learn-the-context-policy, as: technique}
---
Give the agent a context_truncate tool that by default cuts the middle 80% of tool outputs, keeping early ones (task setup) and late ones (current step); each becomes a stub with id and size, readable back by id.

## Sources
- notes/items/arxiv-org-abs-2606-19380.md: ClayBuddy context_tools.py; without retrieve the cut is permanent, and the bulk rule can drop a file still needed (the note's caution)
- sources/repos/kenneth-ge__claybuddy.md: context_tools.py default fraction 0.8, stubs naming id and token size with a retrieve call; a reminder fires past 50,000 input tokens
- sources/repos/kenneth-ge__opencode-context-engineering.md: context-truncate.ts hides the middle 80% of active outputs, keeping the first and last 10%; already-cleared outputs and the context tools themselves are skipped, so repeat calls clear newly stale output

## History
- 2026-11-17 b73: created from ClayBuddy; the model edits its own context
- 2026-11-18 b135: Sources line from the ClayBuddy repo study; statement unchanged
- 2026-11-18 b135: Sources line from the opencode-context-engineering repo study; statement unchanged
