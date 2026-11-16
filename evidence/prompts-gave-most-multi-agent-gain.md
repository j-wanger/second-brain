---
name: Prompt optimization gave most of a multi-agent design gain
kind: finding
attached_to:
  - {to: ablation-ladder, as: evidence+}
---
Over 8 tasks on one model, a stage ablation ran base 63.5, single-agent prompts 67.4, block prompts 74.6, topology 77.6, workflow prompts 78.4: about 11 points came from prompts, 3 from topology. Selection used 50 to 60 items, untested.

## Sources
- notes/items/arxiv-org-abs-2502-02533.md: MASS section 4, Gemini 1.5 Pro; full method 78.8 against debate 70.3 and self-consistency 68.2; only a few topologies helped, on HotpotQA only debate (about 3%); short QA and code tasks

## History
- 2026-11-16 b29: created from MASS
