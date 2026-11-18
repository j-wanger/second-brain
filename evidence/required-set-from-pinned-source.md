---
name: "A gate takes what is required from a pinned source, not from the evidence present"
kind: technique
attached_to:
  - {to: guard-fails-closed, as: technique}
---
Take the required set from a pinned source, such as the workflow file, not the evidence present. Built from what ran, a missing job drops its requirement; this needs each run's source revision recorded.

## Sources
- notes/items/arxiv-org-abs-2610-39241.md: required CI jobs come from the pinned workflow source; withdrawing records can never turn a refusal into a pass (Proposition 1)
- notes/items/arxiv-org-abs-2610-39241.md: for an experiment harness, which cells must be scored comes from the pinned config; a crashed cell is unknown and blocks promotion (inferred, unmeasured)
- notes/items/github-blog-changelog-2026-03-18-configure-copilot-coding-agents-validation-tool.md: the required check list should be read from the base commit, not the agent's tip, so a builder cannot drop a check (the note's inference, not yet seen)
- notes/items/gh-trailofbits-claude-code-config.md: a command tells the agent to read the CI workflow files first and treat CI as the source of truth for which checks to run, codegen sync included (unmeasured)

## History
- 2026-11-18 c: demoted from idea required-set-from-pinned-source: Taking 'the required set from a pinned source' so 'a missing job' cannot drop its requirement is a specific way for a gate to block 'instead of passing' when evidence is absent; it opens 'Applied to what a gate requires'.
