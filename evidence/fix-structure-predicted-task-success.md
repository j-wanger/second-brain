---
status: dropped
dropped_why: "verifier b79, log 12173: the predictive features come from the gold fix, which no run-time router has, so it does not support match-compute-to-difficulty; the AUCs are folded into static-difficulty-bands' Sources"
name: Gold-fix and repository features predicted task success; issue syntax barely did
kind: finding
attached_to:
  - {to: match-compute-to-difficulty, as: evidence+}
---
Static features of the gold patch (AUC 0.846) and repository (0.839) predicted whether an agent solved a task; syntactic issue-text features reached 0.599, and adding them to patch plus repo moved AUC from 0.861 to 0.863.

## Sources
- notes/items/arxiv-org-abs-2608-18280.md: one agent, Python only; the gold patch is unseen at run time; split by task, not repository, so repo-only AUC is probably inflated (note's inference)

## History
- 2026-11-17 b79: created from the issue-resolution difficulty paper
- 2026-11-17 f-b79: dropped (verifier b79, log 12173: the predictive features come from the gold fix, which no run-time router has, so it does not support match-compute-to-difficulty; the AUCs are folded into static-difficulty-bands' Sources)
