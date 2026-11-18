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
status: dropped
demoted_to: required-set-from-pinned-source
---
Applied to what a gate requires: take the required set from a pinned source, such as the workflow file, not the evidence present. Built from what ran, a missing job drops its requirement; this needs each run's source revision recorded.

## Implementations
- notes/items/arxiv-org-abs-2610-39241.md: required CI jobs come from the pinned workflow source; withdrawing records can never turn a refusal into a pass (Proposition 1)
- notes/items/arxiv-org-abs-2610-39241.md: for an experiment harness, which cells must be scored comes from the pinned config; a crashed cell is unknown and blocks promotion (inferred, unmeasured)
- notes/items/github-blog-changelog-2026-03-18-configure-copilot-coding-agents-validation-tool.md: the required check list should be read from the base commit, not the agent's tip, so a builder cannot drop a check (the note's inference, not yet seen)
- notes/items/gh-trailofbits-claude-code-config.md: a command tells the agent to read the CI workflow files first and treat CI as the source of truth for which checks to run, codegen sync included (unmeasured)

## History
- 2026-11-16 b43: created from Omission-Safe Conditional Contracts; guard-fails-closed covers a guard that cannot read its input, not one whose list of what to check shrinks with the evidence
- 2026-11-16 f-b47: refined with the Copilot validation-tools changelog (verifier b47, log 7067: the b47 line was logged but never written); statement unchanged
- 2026-11-16 b64: refined with the Zed CI refactor study; statement unchanged
- 2026-11-17 f-b64: Zed line removed (verifier b64, log 9965): Zed's #26685 fix is already stored as the Sources line on aggregate-job-counts-skips-as-failures; statement unchanged
- 2026-11-17 b73: refined with the Trail of Bits Claude Code config study; statement unchanged
- 2026-11-18 b160: Implementations line from the trailofbits claude-code-config repo study; statement unchanged
- 2026-11-18 f-b160: verifier b160 (log 21295): sources/repos/trailofbits__claude-code-config.md line removed: the notes/items/gh-trailofbits-claude-code-config.md line already holds the read-CI-config-first command; a second study of one repository is not a second source; statement unchanged
- 2026-11-18 c: demoted to technique required-set-from-pinned-source on guard-fails-closed: Taking 'the required set from a pinned source' so 'a missing job' cannot drop its requirement is a specific way for a gate to block 'instead of passing' when evidence is absent; it opens 'Applied to what a gate requires'.
