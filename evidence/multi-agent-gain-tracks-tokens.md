---
name: A multi-agent research gain came with token use that explained most score variance
kind: finding
attached_to:
  - {to: cost-beside-accuracy, as: evidence+}
  - {to: ablation-ladder, as: evidence+}
---
A multi-agent research setup beat a single agent by 90.2% on one internal eval; on BrowseComp, token usage alone explained 80% of score variance, and tokens, tool-call count and model choice together explained 95%.

## Sources
- notes/items/anthropic-com-engineering-multi-agent-research-system.md: vendor's internal evals, no published method; the note warns against reading 90.2% as transferable

## History
- 2026-11-16 b41: created from Anthropic's multi-agent research system post
