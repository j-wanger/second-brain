---
name: Harness aids expire as models change
aliases: [model-gated scaffolding, remove what the model outgrew]
kind: principle
parent: null
hubs:
  - {hub: context-budget, role: primary}
relations:
  - {to: note-is-a-bet, type: borrows_from, why: each aid is a bet on a failure; it is retired when that failure stops showing}
  - {to: ablation-ladder, type: supports, why: removing one aid at a time is a ladder run downward}
---
An aid added for one model's weakness, such as a periodic reminder or a forced tool, can constrain a stronger model. Record the failure and model each aid addresses, and remove it per model once that failure stops.

## Implementations
- notes/items/claude-com-blog-seeing-like-an-agent.md: Claude Code injected a todo reminder every 5 turns for forgetful models; later models read it as an order to stick to the list, so todo tools moved to editable tasks and were then removed on newer models behind an escape flag

- notes/items/arxiv-org-abs-2605-10039.md: rule-file compliance was 12.8 points lower on one model than another at the same config

## History
- 2026-11-16 b5: created from "Seeing like an agent"; no hub's problem fits (closest context-budget); proposal scaffolding-outlives-its-model
- 2026-11-16 b6: harness-gains-transfer-across-models (evidence-) and harness-tuning-fails-to-transfer (evidence+) attached; statement unchanged
- 2026-11-16 f5: measured support added from the factorial rule-file study (miss found by verifier b5)
