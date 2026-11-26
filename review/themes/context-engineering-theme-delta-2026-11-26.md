# Context engineering theme: framing changes of 2026-11-26

Sources: sources/owner/2026-11-26-walkthrough-context-engineering-1-what-the-agent-needs.md (owner answer "Yes" on decision 1), for the opening clause on loaded context and Strategy section 1's heading, Default, Why and Changes when; sources/owner/2026-11-26-walkthrough-context-engineering-2-editing-instructions.md (owner answer "Agreed" on decision 2), for Strategy section 2's sentences on reasons, the deletion path and exact anchors; sources/owner/2026-11-26-walkthrough-context-engineering-3-instruction-wording.md (owner answer "Yes" on decision 3), for Strategy section 2's wording, examples and Why clauses and the Tensions ordering line; sources/owner/2026-11-26-walkthrough-context-engineering-4-task-context.md (owner answer "Yes" on decision 4), for Strategy section 3's Default and Changes when.

## The previous signed record (preserved, unchanged)
- consumption/agreed.json key theme:context-engineering, state agreed, at 2026-11-22T02:37:40.015Z; statement SHA-256 592a58fefc641bcaac8c8ff7672b5e2d204a4cf4a3d18df2b9021bb1b02a8ff7, equal byte for byte to the theme body before this change.
- Live copy: review/atlas-pulls/2026-11-26-2/state/theme:context-engineering.json. Neither is edited, and no live acceptance is created.

## What changed in themes/context-engineering.md
Only the lines below; every other line of the reading is unchanged. Status goes back to proposed, as ./sb batch pull sets it for text that differs from the signed record, until the Context engineering theme closeout records the new text under the walkthrough recording authorization. ./sb propose is not used: it is not a full-theme path.

- Before:

      status: agreed

  After:

      status: proposed

- Before:

      Load little, keep it stable, fetch the rest. The always-loaded layer holds instructions, which file wins on a conflict, and pointers; facts the agent would otherwise guess are handed in; bulky material is reduced where it enters, never afterwards; tool text says what it left out. Before dropping anything, write down what must survive; restart a fixated run from a note. When information is missing, say so. Check hardest for lost constraints and confident claims; token savings are cheap.

  After:

      Load little, keep it stable, fetch the rest. Each step gets the instructions, requirements, state and evidence it needs; facts the agent would otherwise guess are handed in; bulky material is reduced where it enters, never afterwards; tool text says what it left out. Before dropping anything, write down what must survive; restart a fixated run from a note. When information is missing, say so. Check hardest for lost constraints and confident claims; token savings are cheap.

- Before:

      ### 1. What loads on every turn
      **Default:** Instructions, a stated order of precedence between instruction files, and one-line pointers to everything else [[keep-loaded-context-small]] [[state-precedence-between-instruction-files]]. Knowledge moves up into this layer as it proves useful and back down to a pointer when it stops being needed [[knowledge-moves-between-layers]]. Keep the prefix byte-stable and the history append-only, so the provider's cache keeps serving it [[stable-prefix-for-cache]].
      **Why:** This layer costs tokens every turn and its errors spread to everything the agent does; the best pass rates came from files holding a few content categories, not all of them [[agents-md-category-subsets-flat]]. Files with no stated order leave the agent to pick either rule; one sentence naming the winner moved most stale-doc choices to the code [[code-wins-sentence-fixed-stale-docs]].
      **Changes when:** The task uses more than you loaded. Cutting tools below the set the task actually uses, or deferring all of them, hurt [[below-hot-set-tool-cuts-hurt]]. How small is small depends on the model's measured effective context length on your workload, not its advertised window [[measure-effective-context-length]].

  After:

      ### 1. What each step gets, and what it fetches
      **Default:** Give each step the instructions, requirements, state and evidence it needs, with focused recurring context and pointers or tools for the rest [[keep-loaded-context-small]]; deliver must-not-miss items before the action. Make authority clear: code shows current behaviour, an approved spec may differ, and retrieval adds no authority [[state-precedence-between-instruction-files]]. Give accurate limit and resource information when it helps; limits are enforced outside the agent. Knowledge moves up into this layer as it proves useful and back down to a pointer when it stops being needed [[knowledge-moves-between-layers]]. Keep the prefix byte-stable and the history append-only, so the provider's cache keeps serving it [[stable-prefix-for-cache]].
      **Why:** This layer costs tokens every turn and its errors spread to everything the agent does; in one study the best pass rates came from files holding a few content categories, with mixed effects [[agents-md-category-subsets-flat]]. Files with no stated order leave the agent to pick either rule; one sentence naming the winner moved most choices to the code where the docs were the stale side [[code-wins-sentence-fixed-stale-docs]].
      **Changes when:** The task uses more than you loaded. Cutting tools below the set the task actually uses, or deferring all of them, hurt [[below-hot-set-tool-cuts-hurt]]. Adequate size depends on model, configuration and workload, checked in proportion on completed work, not set by a universal cutoff or the advertised window [[measure-effective-context-length]].

- Before:

      **Default:** Pick the form by the failure: a ban for a discrete action, a recipe for a wrong output shape, a required slot for an omission [[match-instruction-form-to-failure]]. Worked examples obey the rules beside them, since agents copy examples more closely than prose [[examples-obey-their-rules]]. Remove a false cue before adding an instruction [[remove-false-cue-before-adding-instruction]]. Record why each line exists where maintainers see it [[record-why-each-instruction-exists]], and keep a person in the deletion path: a comment-driven deletion protocol emptied prompts and scored worse [[deletion-protocol-emptied-prompts]]. Code edits another component's text only at exact wording, else leaves it intact and reports [[edit-upstream-text-only-at-exact-anchors]].
      **Why:** An instruction that fights the model's training fails on its own, and repetition and all-caps are the signal [[instruction-fights-the-weights]]; all-caps wording pushed agents to retry a broken tool until context ran out [[all-caps-tool-push-death-spiral]].

  After:

      **Default:** State conditions, outcome and constraints plainly and consistently, in a fitting form (rule, prohibition, field, template, procedure) [[match-instruction-form-to-failure]]. Recommended examples obey their rules; labelled bad ones may show pitfalls [[examples-obey-their-rules]]. Make guidance findable before acting and consequential factual claims checkable. Remove a false cue before adding an instruction [[remove-false-cue-before-adding-instruction]]. Keep reasons traceable [[record-why-each-instruction-exists]]. Ordinary instruction cuts need approval or hard-task, weaker-model checks; protected controls keep separate authorization; rewrites bypass neither (one protocol emptied 12.1% of prompts, against 2.4%) [[deletion-protocol-emptied-prompts]]. Bind edits by exact anchors or reliable structured locations; report drifted targets, untouched [[edit-upstream-text-only-at-exact-anchors]].
      **Why:** Evidence is model- and task-bounded. That instructions fighting the model's training fail is an unmeasured hypothesis [[instruction-fights-the-weights]]; separately, all-caps wording once pushed agents to retry a broken tool until context ran out [[all-caps-tool-push-death-spiral]].

- Before:

      **Default:** Hand over what is already known and would otherwise be guessed: the edit's exact location and extent [[give-the-located-target]], the fixtures and helpers to build on [[build-on-what-the-workspace-holds]], and which tests failed before work began [[tell-agent-pre-existing-failures]]. When the context is known before the question, digest it in idle time [[precompute-before-the-question]]. For a single generation call, budget each part of the prompt on its own [[assemble-one-shot-prompt-by-part]].

  After:

      **Default:** Start from goal, requirements, scope and criteria, gathered within authority. Give known targets, or labelled leads, at the precision needed, validated at use [[give-the-located-target]]; suitable existing work [[build-on-what-the-workspace-holds]]; and an honest baseline: passed, failed, unrun or unknown [[tell-agent-pre-existing-failures]]. When the context is known before the question, digest it in idle time [[precompute-before-the-question]]. Per-part budgets are an option for a single generation call [[assemble-one-shot-prompt-by-part]].

- Before:

      **Changes when:** The model re-explores and ignores the location, or the target is a whole path rather than a line: then naming it did not help and often hurt [[location-answers-helped-weak-models]] [[naming-target-path-hurt-most]]. A digest must repay its build [[memory-build-pays-back-late]].

  After:

      **Changes when:** Completed work shows a handoff misses requirements or adds needless changes. File-location answers helped weak models, one re-exploring and ignoring them [[location-answers-helped-weak-models]]; naming a test's execution path helped little [[naming-target-path-hurt-most]]. A digest must repay its build [[memory-build-pays-back-late]].

- Before:

      - **Ordering beyond one rule:** an instruction goes with the other instructions, before long reference text [[instruction-position-in-long-prompt]]; other ordering choices are open.

  After:

      - **Ordering:** an addendum after long policy text was ignored once [[instruction-position-in-long-prompt]]; no universal position is measured, so placement stays task-fit.

## Related decision changes
- context-engineering/1 replaced per its answer (principle, Default, Why, Changes when, check; audit open); question title kept; its agent-memory/1 and /6 cross-references kept.
- context-engineering/2 replaced per its answer (principle, Default, Why, Changes when, check; audit open); question title kept; stale Open note on the exact-anchor idea repaired. No particular cut approved.
- context-engineering/3: its check's cross-reference to /2 corrected (no per-line note required there); its remaining per-line-reason scoring flagged for its own turn, not adopted.
- context-engineering/9: its Default's cross-reference to /2 corrected (no per-line note required there); its per-edit failure-note scoring flagged for its own turn; the removal-first policy not adopted.
- context-engineering/3 replaced per its answer (principle, Default, Why, Changes when, check; audit open); question title kept; its earlier cross-reference and checker Open notes superseded.
- context-engineering/4 replaced per its answer (principle, Default, Why, Changes when, check); its 2026-11-24 audit pass reopened for the new text; question title kept.
