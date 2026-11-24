---
id: context-engineering/3
theme: context-engineering
question: What to hand the agent for this task
status: proposed
ideas:
- assemble-one-shot-prompt-by-part
- build-on-what-the-workspace-holds
- gather-facts-blind-to-the-goal
- give-the-located-target
- precompute-before-the-question
- tell-agent-pre-existing-failures
---
**Default:** Hand over what is already known and would otherwise be guessed: the edit's exact location and extent [[give-the-located-target]], the fixtures and helpers to build on [[build-on-what-the-workspace-holds]], and which tests failed before work began [[tell-agent-pre-existing-failures]]. When the context is known before the question, digest it in idle time [[precompute-before-the-question]]. For a single generation call, budget each part of the prompt on its own [[assemble-one-shot-prompt-by-part]].
**Why:** Agents often know what to do but miss where; a file-role list cut extra edits [[boundary-contract-cut-extra-edits]]. With no precedent to follow, agents fall back on shared defaults rather than the project's [[agents-shared-defaults-without-precedent]]. A digest built in idle time can pay: a distilled wiki beat raw search at a fraction of the cost [[distilled-wiki-beat-raw-search]].
**Changes when:** The model re-explores and ignores the location, or the target is a whole path rather than a line: then naming it did not help and often hurt [[location-answers-helped-weak-models]] [[naming-target-path-hurt-most]]. A digest must repay its build [[memory-build-pays-back-late]].

## History
- 2026-11-23: extracted verbatim from themes/context-engineering.md section 3; ideas placed by the principles dry run (review/principles/)
