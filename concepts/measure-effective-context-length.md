---
name: Usable context length is measured on your workload, not read off the window
aliases: [effective context length, usable context window]
kind: principle
parent: null
theme: context-engineering
hubs:
  - {hub: context-budget, role: primary}
relations:
  - {to: keep-loaded-context-small, type: supports, why: "a measured effective length below the advertised window is the budget loaded context must stay within"}
---
A model's effective context length is the largest assembled context at which it still meets a reliability threshold on a defined workload. It belongs to the model, its configuration, the workload and the threshold, not the advertised window.

## Implementations
- sources/repos/sjarmak__engineering-reliable-coding-agents.md: the monograph defines effective context length this way and asks that a model be qualified on the target workload before its window is trusted (unmeasured)

## History
- 2026-11-18 b155: created from the engineering-reliable-coding-agents repo study; no idea covered how usable context length is judged
