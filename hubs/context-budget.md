---
type: problem
name: context budget
aliases: []
status: agreed
---
When everything the agent might need competes for a fixed context window, loading too much costs tokens and accuracy, and dropping too much loses state the work needs.

## Ideas
- assemble-one-shot-prompt-by-part
- bound-durable-records
- calibrate-token-estimates-on-gated-content
- check-compaction-summary-for-gaps
- compaction-carries-the-next-action
- cut-refetchable-context-first
- dont-prescribe-the-investigation
- extension-placement-sets-its-reach
- generation-unit-size-matters
- injection-cap-depends-on-channel
- instruction-position-in-long-prompt
- keep-loaded-context-small
- knowledge-moves-between-layers
- learn-provider-limits-from-responses
- learn-the-context-policy
- measure-effective-context-length
- one-fullness-measure-for-context-actions
- one-unit-per-fresh-session
- persist-state-before-context-loss
- pull-status-not-pushed-nudges
- reset-context-to-break-fixation
- scaffolding-expires-with-the-model
- shortened-context-keeps-next-action
- small-always-loaded-layer
- stable-prefix-for-cache
- state-budget-standing-each-cycle
- stop-search-when-evidence-suffices
- summary-hides-the-gap
- type-memory-by-distortion-tolerance
- unknown-gaps-need-always-loaded-pointers
- unrequested-context-gets-tighter-budget

## Also relevant
- consolidate-tools-by-task
- model-history-changed-only-where-content-enters
- reading-is-a-stage
- record-why-each-instruction-exists
- represent-prompt-data-for-the-model
- tool-interface-is-context

## History
- 2026-11-16 s2: created in hub review v2, signed off
