---
name: "Mix agent training sources where they help coverage"
aliases: [mixed agent training data, shared trajectory format]
kind: pattern
parent: null
theme: improving-the-harness
hubs:
  - {hub: self-improvement-stalls, role: primary}
relations:
  - {to: holdout-matches-the-claim, type: supports, why: "a model trained on one in-domain set can look strong only on that domain; mixing sources aims at the general claim"}
---
Mixing agent training sources can help coverage or performance; check each source's fit rather than assuming more variety helps. A shared format can cut conversion work across many sources and harnesses if it preserves meaning and earns its upkeep.

## Implementations
- notes/items/arxiv-org-abs-2510-24702.md: Agent Data Protocol converts 13 datasets once into one schema and then once per harness (OpenHands, SWE-agent, AgentLab) for fine-tuning
- notes/items/arxiv-org-abs-2510-24702.md: its successor format records numbered steps with source, message, reasoning, tool calls with ids, observations linked by source_call_id and per-step token and cost metrics, forbidding extra fields
- sources/repos/neulab__agent-data-protocol.md: conversion keeps failures, repeated actions, rewards and terminal states, and fills per-instance tool lists only when the source states them (unmeasured)
- bound: notes/items/arxiv-org-abs-2510-24702.md: the format saving comes from many datasets times many harnesses; with one producer and one consumer a middle format only adds a hop

## History
- 2026-11-17 b76: created from the Agent Data Protocol paper; no idea covered training agent models on mixed trajectory data
- 2026-11-17 f-b76: unified-trajectories-finetune-gain detached and dropped (verifier b76, log 11707); statement unchanged
- 2026-11-17 f-b100: reasoning-sft-lost-tool-calling dropped (verifier b100, log 14477); statement unchanged
- 2026-11-18 b144: refined with the Agent Data Protocol repo; statement unchanged
- 2026-11-18 f-b144: neulab__agent-data-protocol line removed (verifier b144, log 19419): the paper-note line already holds ADP's converter-in, converter-out design; a paper and its own repo, or a second study of one repository, is not a second source
- 2026-11-27 improving-the-harness closeout: statement and display name revised per improving-the-harness/2 (sources/owner/2026-11-27-walkthrough-improving-the-harness-2-scaffold-and-model.md; review/improving-the-harness-2-idea-rewordings-2026-11-27.md); Atlas recording at the improving-the-harness theme closeout.
