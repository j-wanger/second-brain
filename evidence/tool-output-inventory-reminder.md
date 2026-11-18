---
name: Remind the agent of its largest tool outputs at token thresholds
kind: technique
attached_to:
  - {to: learn-the-context-policy, as: technique}
---
Each time input tokens cross a new 50k bracket, append a reminder listing the top 50 tool outputs by token size (index, tool, input preview, tokens); above 250k, with tool outputs over 60% of context, demand truncation now.

## Sources
- notes/items/arxiv-org-abs-2606-19380.md: ClayBuddy Section 6.3; pairs with a truncate tool the model calls

## History
- 2026-11-17 b73: created from ClayBuddy; the model chooses what to cut from a pushed inventory
- 2026-11-18 b135: Sources line from the opencode-context-engineering repo study; statement unchanged
- 2026-11-18 f-b135: kenneth-ge__opencode-context-engineering line removed (verifier b135, log 18583): the paper-note line already records the same reminder and thresholds
