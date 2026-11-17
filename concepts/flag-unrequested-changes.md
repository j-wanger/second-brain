---
name: A passing task can carry changes nobody asked for
aliases: [scope discipline, agentic noise, unrelated edits]
kind: principle
parent: null
hubs:
  - {hub: misleading-scores, role: primary}
relations:
  - {to: score-each-demand, type: overlaps, why: "both say a pass hides what the task did not satisfy; this one covers additions beyond the task, that one dropped demands"}
---
Agents make changes the task did not ask for, such as unrelated edits and reverts, and a passing task hides them. Check the diff against the files the task declares, deterministically, beside the pass result.

## Implementations
- notes/items/arxiv-org-abs-2601-19287.md: the authors call unrelated changes and reverts in agent PRs "agentic noise"; the note proposes counting diff lines outside the declared file set as a deterministic grade (inferred, untested)
- notes/items/gh-cryer-agent-eval.md: agent-eval gives a buggy fixture an 'explain, do not edit' task and asserts zero files changed, and caps how many files a change may touch (unmeasured)

## History
- 2026-11-16 b66: created from the MSR '26 study of review themes on agent-authored PRs; the store held findings on unrequested changes (production-misbehavior-prevalence, divergence-types) and a technique (flag-files-outside-target-paths) but no idea stating them
- 2026-11-16 b68: refined with agent-eval; statement unchanged
