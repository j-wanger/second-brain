# Context engineering theme: framing changes of 2026-11-26

Source: sources/owner/2026-11-26-walkthrough-context-engineering-1-what-the-agent-needs.md (owner answer "Yes" on decision 1), for the opening clause on loaded context and Strategy section 1's heading, Default, Why and Changes when.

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
      **Default:** Give each step the instructions, requirements, current state and evidence it needs, keeping recurring context focused, with clear pointers and usable tools for the rest [[keep-loaded-context-small]]; deliver what must not be missed before the relevant action. Make authority and applicability clear: code shows current behaviour, an approved spec may require different behaviour, and retrieval creates no new authority [[state-precedence-between-instruction-files]]. Give accurate task-limit and resource information when and how it helps; the limits are enforced outside the agent. Knowledge moves up into this layer as it proves useful and back down to a pointer when it stops being needed [[knowledge-moves-between-layers]]. Keep the prefix byte-stable and the history append-only, so the provider's cache keeps serving it [[stable-prefix-for-cache]].
      **Why:** This layer costs tokens every turn and its errors spread to everything the agent does; in one study the best pass rates came from files holding a few content categories, with mixed effects [[agents-md-category-subsets-flat]]. Files with no stated order leave the agent to pick either rule; one sentence naming the winner moved most choices to the code where the docs were the stale side [[code-wins-sentence-fixed-stale-docs]].
      **Changes when:** The task uses more than you loaded. Cutting tools below the set the task actually uses, or deferring all of them, hurt [[below-hot-set-tool-cuts-hurt]]. Adequate size depends on model, configuration and workload, checked in proportion on completed work, not set by a universal cutoff or the advertised window [[measure-effective-context-length]].

## Related decision changes
- context-engineering/1 replaced per its answer (principle, Default, Why, Changes when, check; audit open); question title kept; its agent-memory/1 and /6 cross-references kept.
