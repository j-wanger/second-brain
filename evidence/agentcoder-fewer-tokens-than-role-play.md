---
name: "A three-role coder used fewer tokens than a role-play framework"
kind: finding
attached_to:
  - {to: cost-beside-accuracy, as: evidence+}
---
A programmer, blind test designer and script executor used 56.9K tokens per HumanEval run against 138.2K for MetaGPT role-play.

## Sources
- notes/items/arxiv-org-abs-2312-13010.md: Table 9, GPT-3.5

## History
- 2026-11-16 b55: created, from the AgentCoder paper note
- 2026-11-16 f-b55: 'while scoring higher' dropped (verifier b55, log 8365): the note gives MetaGPT's token count but not its accuracy
