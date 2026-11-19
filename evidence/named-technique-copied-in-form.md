---
name: Agents told to use a verification technique copy its form, not its function
aliases: [technique theatre]
kind: finding
attached_to:
  - {to: enforce-advice-at-action-points, as: evidence+}
  - {to: grade-by-world-evidence, as: evidence+}
---
Naming a technique in the prompt did not beat the default. In 135 of 160 differential-testing runs no agent built two independent implementations; 159 of 160 TLA+ runs wrote a model, none changed code; proofs were vacuous.

## Sources
- notes/items/danluu-com-agentic-testing.md: 26 prompt addenda on a hidden-test Rust decoder task, about 80 runs per cell; transcripts read and behaviours counted
- conflicts with: pbt-prompt-doubled-bug-recall

## History
- 2026-11-16 b4: created from Dan Luu's agentic testing post
- 2026-11-16 b26: conflict with pbt-prompt-doubled-bug-recall listed; statement unchanged
- 2026-11-19 b168: attached to checker-kind-follows-the-spec-form as evidence- (promotion pass): agents asked for a checker kind copied its form, so naming the kind does not build the check
- 2026-11-19 f-owner: owner ruling 2026-11-19; verifier b168 (log 22463): detached from checker-kind-follows-the-spec-form: it is about following a named instruction, not which checker kind fits a spec; kept on enforce-advice-at-action-points and grade-by-world-evidence
