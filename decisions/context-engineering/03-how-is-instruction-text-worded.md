---
id: context-engineering/3
theme: context-engineering
question: How is instruction text worded?
principle: Match each instruction's form to its failure (ban, recipe or required slot), place it before long reference text, state it plainly, and make examples obey it.
check: 'Sample 10 instruction lines from the agent-loaded text together with their recorded reasons where kept (traceable reasons under [decision: "Who may delete or cut instruction text, and on what evidence?"], which requires no per-line note), every example, and every line the notes record as added to fix answers that fell short. Met: each sampled line''s recorded reason names its target failure and its form matches it (ban for a discrete action, recipe or output contract for an output shape, required field for an omission, checkable correlate beside a stated value); each shortfall fix added an output contract, verification step or grounding rule, and none only asks the model to reason more or harder; no line uses all-caps or restates another; must-hold rules come before long reference text; no example breaks a rule beside it. Partial: all examples comply and no shortfall fix is a reasoning request, but some sampled lines have no recorded reason (form unscored) or up to two lines miss on form, emphasis or placement. Gap:
  any example breaks its rule, a shortfall was fixed only by asking for more reasoning, or more than two scored lines miss.'
status: proposed
ideas:
- match-instruction-form-to-failure
- examples-obey-their-rules
- instruction-fights-the-weights
- instruction-position-in-long-prompt
- controlled-language-for-agent-read-text
- pair-values-with-checkable-correlate
- better-contract-over-more-reasoning
- write-skills-as-directives
loose: []
audit: open
---
**Default:** Match each instruction's form to its failure (ban, recipe or required slot), place it before long reference text, state it plainly, and make examples obey it. A ban fits a discrete action, a recipe an output shape and a required slot an omission; answers that fall short get a better contract (output contract, verification step, grounding rules), not a request to reason harder; and a value the agent could adopt wrongly is stated with a correlate it can check it against. Must-hold rules sit with the instructions before long reference text, never appended after it. Plainly means directives saying what to do, one instruction per sentence, one word per meaning, and no all-caps or restated lines. A failure caused by a false cue is handled under [decision: "When nothing measures a wording change, is a false cue removed or an instruction added?"]. A text ban on a dangerous action only supplements the mechanism under [decision: "Where do the agent's restraints, budget, stop switch and authority ceiling live?"], which takes precedence.
**Why:** Agents copy examples more closely than prose, and a ban aimed at an output-shape problem can do worse than no guidance. All-caps wording pushed agents to retry a broken tool until context ran out. An addendum appended after long policy text was ignored by a budget model, and trailing guidance pushed the current request off the prompt's recency edge (both unmeasured). Agents adopt values written in guidance almost without question, and in one planted-value study only values with an independent anchor resisted. Asking for more reasoning instead of a better contract is listed as an antipattern in vendor prompting guides (unmeasured).
**Changes when:** None known yet.

## Open
- Cross-reference changed 2026-11-26 for the owner-approved context-engineering/2 (sources/owner/2026-11-26-walkthrough-context-engineering-2-editing-instructions.md): reasons are no longer per-line maintainer notes required there. Flagged for this decision's own turn, not adopted here: its check still scores lines without a recorded reason as Partial and expects each reason to name a target failure, which context-engineering/2 no longer requires. Owner adoption of this decision's policy is still pending.
- Checker: The principle is four choices in a list (form matched to failure, placement before reference text, plain wording, examples obey), not one choice. Moving placement up from the 'plainly' definition into
- Checker: The default defines 'plainly' as directives saying what to do, one instruction per sentence and one word per meaning. The check tests none of these. It tests only all-caps, restatement and placement.
- Checker: write-skills-as-directives is only half served. Its 'test the skill on a fresh agent with a realistic task' and 'cut what it already knows' have no rule here, and they are not moved or marked loose.

## History
- 2026-11-24: v2 (owner shape, FRAMEWORK §8d); refuting check: open
- 2026-11-26: cross-reference to context-engineering/2 corrected; remaining per-line-reason scoring flagged for this decision's turn; audit stays open.
