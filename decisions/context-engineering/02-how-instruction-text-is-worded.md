---
id: context-engineering/2
theme: context-engineering
question: How instruction text is worded
status: proposed
ideas:
- better-contract-over-more-reasoning
- controlled-language-for-agent-read-text
- edit-upstream-text-only-at-exact-anchors
- examples-obey-their-rules
- instruction-fights-the-weights
- instruction-position-in-long-prompt
- match-instruction-form-to-failure
- pair-values-with-checkable-correlate
- record-why-each-instruction-exists
- remove-false-cue-before-adding-instruction
- write-skills-as-directives
---
**Default:** Pick the form by the failure: a ban for a discrete action, a recipe for a wrong output shape, a required slot for an omission [[match-instruction-form-to-failure]]. Worked examples obey the rules beside them, since agents copy examples more closely than prose [[examples-obey-their-rules]]. Remove a false cue before adding an instruction [[remove-false-cue-before-adding-instruction]]. Record why each line exists where maintainers see it [[record-why-each-instruction-exists]], and keep a person in the deletion path: a comment-driven deletion protocol emptied prompts and scored worse [[deletion-protocol-emptied-prompts]]. Code edits another component's text only at exact wording, else leaves it intact and reports [[edit-upstream-text-only-at-exact-anchors]].
**Why:** An instruction that fights the model's training fails on its own, and repetition and all-caps are the signal [[instruction-fights-the-weights]]; all-caps wording pushed agents to retry a broken tool until context ran out [[all-caps-tool-push-death-spiral]].
**Changes when:** A behavioural check measures the wording change. Removal first is the bet for when nothing measures it; with a check, an added instruction can be tested and kept on its result [[remove-false-cue-before-adding-instruction]].

## History
- 2026-11-23: extracted verbatim from themes/context-engineering.md section 2; ideas placed by the principles dry run (review/principles/)
