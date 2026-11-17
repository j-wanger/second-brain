---
name: A gate takes what is required from a pinned source, not from the evidence present
aliases: [omission-safe gate, required jobs from source, evidence-closed qualification]
kind: principle
parent: guard-fails-closed
hubs:
  - {hub: agent-oversteps-its-limits, role: primary}
  - {hub: misleading-scores, role: also}
relations:
  - {to: obligations-before-prohibitions, type: supports, why: "a required set built from what ran lets a run that did nothing pass, the trivial pass that idea warns of"}
  - {to: preregister-runs-keep-failures, type: overlaps, why: "shared: what must be scored is fixed before results arrive; differs: this applies it at a gate, so a missing record blocks rather than drops"}
---
Applied to what a gate requires: take the required set from a pinned source, such as the workflow file, not the evidence present. Built from what ran, a missing job drops its requirement; this needs each run's source revision recorded.

## Implementations
- notes/items/arxiv-org-abs-2610-39241.md: required CI jobs come from the pinned workflow source; withdrawing records can never turn a refusal into a pass (Proposition 1)
- notes/items/arxiv-org-abs-2610-39241.md: for an experiment harness, which cells must be scored comes from the pinned config; a crashed cell is unknown and blocks promotion (inferred, unmeasured)
- notes/items/github-blog-changelog-2026-03-18-configure-copilot-coding-agents-validation-tool.md: the required check list should be read from the base commit, not the agent's tip, so a builder cannot drop a check (the note's inference, not yet seen)
- notes/items/gh-zed-industries-zed-pull-26551.md: after a skipped aggregate check read as passing, Zed's rule became that an expected job that did not run is red (unmeasured as a rule)

## History
- 2026-11-16 b43: created from Omission-Safe Conditional Contracts; guard-fails-closed covers a guard that cannot read its input, not one whose list of what to check shrinks with the evidence
- 2026-11-16 f-b47: refined with the Copilot validation-tools changelog (verifier b47, log 7067: the b47 line was logged but never written); statement unchanged
- 2026-11-16 b64: refined with the Zed CI refactor study; statement unchanged
