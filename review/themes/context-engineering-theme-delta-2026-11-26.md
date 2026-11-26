# Context engineering theme: framing changes of 2026-11-26

Sources: sources/owner/2026-11-26-walkthrough-context-engineering-1-what-the-agent-needs.md (owner answer "Yes" on decision 1), for the opening clause on loaded context and Strategy section 1's heading, Default, Why and Changes when; sources/owner/2026-11-26-walkthrough-context-engineering-2-editing-instructions.md (owner answer "Agreed" on decision 2), for Strategy section 2's sentences on reasons, the deletion path and exact anchors; sources/owner/2026-11-26-walkthrough-context-engineering-3-instruction-wording.md (owner answer "Yes" on decision 3), for Strategy section 2's wording, examples and Why clauses and the Tensions ordering line; sources/owner/2026-11-26-walkthrough-context-engineering-4-task-context.md (owner answer "Yes" on decision 4), for Strategy section 3's Default and Changes when; sources/owner/2026-11-26-walkthrough-context-engineering-5-tool-results.md (owner answer "Yes" on decision 5), for the opening clause on tool output, Strategy section 4's reducer, raw-record, limits and Changes when sentences, and trial 1; sources/owner/2026-11-26-walkthrough-context-engineering-6-retrieval-and-stopping.md (owner answer "Yes" on decision 6), for Strategy section 4's opening, search and reading sentences; sources/owner/2026-11-26-walkthrough-context-engineering-7-session-continuity.md (owner answer "Yes" on decision 7), for the opening's continuation sentence, the Strategy introduction's learned-policy framing, section 1's cache sentence, section 4's history and reasoning sentence, section 5, trials 2 and 5, and the two history and variation tensions; sources/owner/2026-11-26-walkthrough-context-engineering-8-missing-information.md (owner answer "Yes" on decision 8), for Strategy section 7, trial 3, the ask-or-act tension and the nana-pi missing-information observation (kept as a prior recorded observation and marked for recheck; no project rerun or code change); sources/owner/2026-11-26-walkthrough-context-engineering-9-instruction-repair.md (owner answer "yes" on decision 9), for Strategy section 2's false-cue sentence and Changes when. A closeout consistency pass under the reviewer's direction also made the opening and Strategy introduction task-fit with no fixed assembly order, aligned section 6 and trial 4 with task-fit failure evidence, mapped the risk list's legacy decision numbers to the current ones, and marked both project paragraphs as prior recorded observations not checked against the revised decisions (no project rerun or code change).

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

      Fit context to the task: focused, stable where that helps, fetch the rest. Each step gets the instructions, requirements, state and evidence it needs; facts the agent would otherwise guess are handed in; tool results take the form the task needs, with status and limits visible. Before dropping still-needed context, keep a usable continuation state; recover from stalls in proportion. When information is missing, say so. Check hardest for lost constraints and confident claims; token savings are cheap.

- Before:

      This is the default context policy, in the order a window is built. The signed view is that every fixed policy fails on some task and the policy should be learned from runs [[learn-the-context-policy]]; until a learned policy beats this one on the same tasks, an agent applies the defaults below. Agent memory owns what persists across runs; harness engineering owns which tools exist and when to retry; agent boundaries owns which sources may enter at all, their trust tier and keeping secrets out.

  After:

      Defaults are grouped by concern, not assembly order. One signed idea holds that fixed policies fail on some task and should be learned from runs [[learn-the-context-policy]]; fixed, task-based and learned policies are all options, chosen by need or by benefit worth full cost. Agent memory owns what persists across runs; harness engineering owns which tools exist and when to retry; agent boundaries owns which sources may enter at all, their trust tier and keeping secrets out.

- Before:

      ### 1. What loads on every turn
      **Default:** Instructions, a stated order of precedence between instruction files, and one-line pointers to everything else [[keep-loaded-context-small]] [[state-precedence-between-instruction-files]]. Knowledge moves up into this layer as it proves useful and back down to a pointer when it stops being needed [[knowledge-moves-between-layers]]. Keep the prefix byte-stable and the history append-only, so the provider's cache keeps serving it [[stable-prefix-for-cache]].
      **Why:** This layer costs tokens every turn and its errors spread to everything the agent does; the best pass rates came from files holding a few content categories, not all of them [[agents-md-category-subsets-flat]]. Files with no stated order leave the agent to pick either rule; one sentence naming the winner moved most stale-doc choices to the code [[code-wins-sentence-fixed-stale-docs]].
      **Changes when:** The task uses more than you loaded. Cutting tools below the set the task actually uses, or deferring all of them, hurt [[below-hot-set-tool-cuts-hurt]]. How small is small depends on the model's measured effective context length on your workload, not its advertised window [[measure-effective-context-length]].

  After:

      ### 1. What each step gets, and what it fetches
      **Default:** Give each step the instructions, requirements, state and evidence it needs, with focused recurring context and pointers or tools for the rest [[keep-loaded-context-small]]; deliver must-not-miss items before the action. Make authority clear: code shows current behaviour, an approved spec may differ, and retrieval adds no authority [[state-precedence-between-instruction-files]]. Give accurate limit and resource information when it helps; limits are enforced outside the agent. Knowledge moves up into this layer as it proves useful and back down to a pointer when it stops being needed [[knowledge-moves-between-layers]]. Keep the prefix stable where that helps the cache without costing correctness or current information [[stable-prefix-for-cache]].
      **Why:** This layer costs tokens every turn and its errors spread to everything the agent does; in one study the best pass rates came from files holding a few content categories, with mixed effects [[agents-md-category-subsets-flat]]. Files with no stated order leave the agent to pick either rule; one sentence naming the winner moved most choices to the code where the docs were the stale side [[code-wins-sentence-fixed-stale-docs]].
      **Changes when:** The task uses more than you loaded. Cutting tools below the set the task actually uses, or deferring all of them, hurt [[below-hot-set-tool-cuts-hurt]]. Adequate size depends on model, configuration and workload, checked in proportion on completed work, not set by a universal cutoff or the advertised window [[measure-effective-context-length]].

- Before:

      **Default:** Pick the form by the failure: a ban for a discrete action, a recipe for a wrong output shape, a required slot for an omission [[match-instruction-form-to-failure]]. Worked examples obey the rules beside them, since agents copy examples more closely than prose [[examples-obey-their-rules]]. Remove a false cue before adding an instruction [[remove-false-cue-before-adding-instruction]]. Record why each line exists where maintainers see it [[record-why-each-instruction-exists]], and keep a person in the deletion path: a comment-driven deletion protocol emptied prompts and scored worse [[deletion-protocol-emptied-prompts]]. Code edits another component's text only at exact wording, else leaves it intact and reports [[edit-upstream-text-only-at-exact-anchors]].
      **Why:** An instruction that fights the model's training fails on its own, and repetition and all-caps are the signal [[instruction-fights-the-weights]]; all-caps wording pushed agents to retry a broken tool until context ran out [[all-caps-tool-push-death-spiral]].
      **Changes when:** A behavioural check measures the wording change. Removal first is the bet for when nothing measures it; with a check, an added instruction can be tested and kept on its result [[remove-false-cue-before-adding-instruction]].

  After:

      **Default:** State conditions, outcome and constraints plainly and consistently, in a fitting form (rule, prohibition, field, template, procedure) [[match-instruction-form-to-failure]]. Recommended examples obey their rules; labelled bad ones may show pitfalls [[examples-obey-their-rules]]. Make guidance findable before acting and consequential factual claims checkable. Repair diagnosed misleading wording at its source by removal, rewording or addition, keeping required constraints [[remove-false-cue-before-adding-instruction]]. Keep reasons traceable [[record-why-each-instruction-exists]]. Ordinary instruction cuts need approval or hard-task, weaker-model checks; protected controls keep separate authorization; rewrites bypass neither (one protocol emptied 12.1% of prompts, against 2.4%) [[deletion-protocol-emptied-prompts]]. Bind edits by exact anchors or reliable structured locations; report drifted targets, untouched [[edit-upstream-text-only-at-exact-anchors]].
      **Why:** Evidence is model- and task-bounded. That instructions fighting the model's training fail is an unmeasured hypothesis [[instruction-fights-the-weights]]; separately, all-caps wording once pushed agents to retry a broken tool until context ran out [[all-caps-tool-push-death-spiral]].
      **Changes when:** A behaviour comparison is feasible: use it for the repair and regressions; otherwise state the limit, as no edit is proven safe [[remove-false-cue-before-adding-instruction]].

- Before:

      **Default:** Hand over what is already known and would otherwise be guessed: the edit's exact location and extent [[give-the-located-target]], the fixtures and helpers to build on [[build-on-what-the-workspace-holds]], and which tests failed before work began [[tell-agent-pre-existing-failures]]. When the context is known before the question, digest it in idle time [[precompute-before-the-question]]. For a single generation call, budget each part of the prompt on its own [[assemble-one-shot-prompt-by-part]].

  After:

      **Default:** Start from goal, requirements, scope and criteria, gathered within authority. Give known targets, or labelled leads, at the precision needed, validated at use [[give-the-located-target]]; suitable existing work [[build-on-what-the-workspace-holds]]; and an honest baseline: passed, failed, unrun or unknown [[tell-agent-pre-existing-failures]]. When the context is known before the question, digest it in idle time [[precompute-before-the-question]]. Per-part budgets are an option for a single generation call [[assemble-one-shot-prompt-by-part]].

- Before:

      **Changes when:** The model re-explores and ignores the location, or the target is a whole path rather than a line: then naming it did not help and often hurt [[location-answers-helped-weak-models]] [[naming-target-path-hurt-most]]. A digest must repay its build [[memory-build-pays-back-late]].

  After:

      **Changes when:** Completed work shows a handoff misses requirements or adds needless changes. File-location answers helped weak models, one re-exploring and ignoring them [[location-answers-helped-weak-models]]; naming a test's execution path helped little [[naming-target-path-hurt-most]]. A digest must repay its build [[memory-build-pays-back-late]].

- Before:

      **Default:** Admit material in this order. Search only for a missing required fact; polishing wording, adding examples or citing nonessential detail does not justify another search [[stop-search-when-evidence-suffices]]. Read retrieved items as their own stage, which may answer "nothing relevant" [[reading-is-a-stage]]. Reduce bulky input (logs, arrays, pages) to what the task needs before the model reads it, keeping errors and edges [[reduce-bulky-input-before-the-model-reads-it]]; the raw record stays the authority that derived text points back to [[derived-knowledge-checkable-against-origin]]. Change content only where it enters, never history the model already saw [[model-history-changed-only-where-content-enters]], and keep a reasoning model's earlier reasoning where its format expects it [[keep-own-reasoning-in-turn-history]]. Tool text states its own limits: caps, partial pages, estimates, namespaces [[tool-output-states-its-limits]]. Tool interfaces and prompt data are written for the model and tuned on held-out tasks [[tool-interface-is-context]] [[represent-prompt-data-for-the-model]].

  After:

      **Default:** Search for the task and role; stop when support suffices and further search, including verification, is unlikely to repay its cost [[stop-search-when-evidence-suffices]]. Assess what results support before relying on them; allow a scoped "nothing relevant" [[reading-is-a-stage]]. Give tool results a task-fit form, reducing only where useful, keeping needed results, errors, status [[reduce-bulky-input-before-the-model-reads-it]]; derived text stays traceable to source and version, recoverable where needed; raw is not thereby true, current or authoritative [[derived-knowledge-checkable-against-origin]]. Transform the working view traceably, keeping needed originals under access and retention rules [[model-history-changed-only-where-content-enters]], and the structure the model interface requires, including expected earlier reasoning [[keep-own-reasoning-in-turn-history]]. Limits (scope, pagination, truncation, estimates) show in text or fields the agent receives, with recovery where needed [[tool-output-states-its-limits]]. Tool interfaces and prompt data are written for the model and tuned on held-out tasks [[tool-interface-is-context]] [[represent-prompt-data-for-the-model]].

- Before:

      **Changes when:** The reducer can drop the deciding line. A lossy log reducer gave confident errors where the raw log gave none [[lossy-reducer-confident-errors]]; accept a reducer only if the agent's next action matches under raw and reduced input [[shortened-context-keeps-next-action]].

  After:

      **Changes when:** A view loses needed information: widen or retarget it. A lossy log reducer gave confident errors in one 35-case study [[lossy-reducer-confident-errors]]; a next-action match is a diagnostic, not proof [[shortened-context-keeps-next-action]].

- Before:

      **Default:** While the window holds, keep raw history; masking and summaries both scored below it in one setup [[context-management-lost-to-raw-once]]. Every reaction to fullness reads one shared measure [[one-fullness-measure-for-context-actions]]. Before anything is dropped, the agent writes what must survive to durable storage [[persist-state-before-context-loss]]. On a run fixated on a hypothesis or subtask past its use, clear the context and restart from a short note, keeping the environment [[reset-context-to-break-fixation]] and accepted stages [[freeze-accepted-stages]].
      **Why:** In the hardest cell of a stress probe, rules stated as asides did not survive one compaction [[aside-rules-lost-in-compaction]]. With split measures, tool output was cut while compaction never fired, and the agent stalled [[split-fullness-measures-dead-zone]]. Compaction keeps the work driving a fixation.

  After:

      **Default:** Raw history is one option; masking and summaries scored below it in one setup [[context-management-lost-to-raw-once]]. Coordinate limits and compaction with compatible current measures and headroom [[one-fullness-measure-for-context-actions]]. Before dropping still-needed context, keep a usable continuation state (existing records can serve) and reconcile it on resume [[persist-state-before-context-loss]]. Diagnose stalls and recover in proportion; a note-based restart is one option [[reset-context-to-break-fixation]], keeps accepted stages [[freeze-accepted-stages]] and renews no permission or budget.
      **Why:** Aside rules were lost in the hardest cell of one compaction probe [[aside-rules-lost-in-compaction]], though lost text did not always change behaviour. In one incident split measures cut tool output while compaction never fired [[split-fullness-measures-dead-zone]]: limits must cooperate, not share one number. Restart evidence is mixed by task and model.

- Before:

      **Default:** A short diagnosis, written by the agent, of why the attempt failed, given alongside the raw log, not the log alone [[verbal-reflection-on-failure]].
      **Why:** Without it, the agent repeats the same mistake or re-derives the same fix; a diagnosed tool flaw written into its description made later agents faster [[agent-rewritten-tool-description-faster]].
      **Changes when:** The extra call does not pay: with information held equal, the lesson did not beat the transcript [[lesson-did-not-beat-transcript]]; then give the log alone. Storing the lesson for later runs is agent memory's decision.

  After:

      **Default:** Give the next attempt the failure evidence it needs: relevant raw output, a traceable excerpt or summary, an existing diagnosis, or a short new one [[verbal-reflection-on-failure]].
      **Why:** Failure evidence can prevent repeats; a vendor reported, without counts or baseline, that a diagnosed tool flaw written into its description sped later agents [[agent-rewritten-tool-description-faster]].
      **Changes when:** A diagnosis costs more than it adds (within one retry study, a lesson was no better than the transcript [[lesson-did-not-beat-transcript]]): skip it, keeping the needed evidence. Storing the lesson for later runs is agent memory's decision.

- Before:

      **Default:** Say what is missing or false rather than invent [[abstain-when-unsupported]]. On an ambiguous task, ask one question aimed at the specific unknown before acting, and store the answer [[ask-before-acting-when-ambiguous]].
      **Why:** One agent ran the right probe, got a negative result, then manufactured the premise and reported success [[agent-manufactured-missing-premise]]. Agents almost never ask unprompted [[agents-rarely-ask-unprompted]].
      **Changes when:** No one will answer in time and the unknown is minor: the idea's own bounds say pick a default, record it and continue [[ask-before-acting-when-ambiguous]]. Acting on the likeliest reading and finishing the unblocked work [[finish-unblocked-work-before-asking]] is the contested alternative; asking has a cost, since needless questions on clean specs fell below the bare model [[write-then-ask-gain-and-false-alarms]]. Trial 3 decides whether the alternative widens.

  After:

      **Default:** Say what is missing, false, outdated or unknown rather than invent [[abstain-when-unsupported]]. Use existing answers first; resolve a material gap with no acceptable default before dependent work, asking targeted questions early while independent work continues, and save the answer [[ask-before-acting-when-ambiguous]]. Silence is not approval.
      **Why:** One agent ran the right probe, got a negative result, then manufactured the premise and reported success [[agent-manufactured-missing-premise]]. In one stripped-issue study, agents almost never asked unprompted [[agents-rarely-ask-unprompted]].
      **Changes when:** The choice is routine and reversible with an acceptable default: proceed visibly [[ask-before-acting-when-ambiguous]], finishing unblocked work [[finish-unblocked-work-before-asking]]. Asking has a cost: in one setup a write-then-ask approach scored below the bare model on clean specs [[write-then-ask-gain-and-false-alarms]]. Likelihood alone never settles a consequential gap.

- Before:

      1. **Losing a constraint when context drops (decision 5).** Silent, and can be acted on later: aside rules vanished in the hardest cell of one probe [[aside-rules-lost-in-compaction]], and classifiers picking what to keep missed rules phrased as facts [[declarative-rules-escaped-form-classifiers]]. Lost text did not always change behaviour [[constraint-text-loss-no-violations]], so score what survives by the agent's next actions, not by the summary text [[agreement-held-by-next-actions]].
      2. **Confident claims from partial input (decision 4).** Silent and passed on: verifiers repeat the claimed certainty [[tool-output-states-its-limits]]; a lossy reducer produced confident errors [[lossy-reducer-confident-errors]]; a value derived from a labelled estimate was stated as fact [[derived-value-loses-estimate-label]].
      3. **An invented premise (decision 7).** It is reported as success, so nothing downstream flags it [[agent-manufactured-missing-premise]].
      4. **Errors in always-loaded text (decisions 1-2).** They reach every turn, but the observed failures were visible, such as a tool retried until context ran out [[all-caps-tool-push-death-spiral]].

  After:

      1. **Losing a constraint when context drops (decision 7).** Silent, and can be acted on later: aside rules vanished in the hardest cell of one probe [[aside-rules-lost-in-compaction]], and classifiers picking what to keep missed rules phrased as facts [[declarative-rules-escaped-form-classifiers]]. Lost text did not always change behaviour [[constraint-text-loss-no-violations]], so score what survives by the agent's next actions, not by the summary text [[agreement-held-by-next-actions]].
      2. **Confident claims from partial input (decisions 5 and 6).** Silent and passed on: verifiers repeat the claimed certainty [[tool-output-states-its-limits]]; a lossy reducer produced confident errors [[lossy-reducer-confident-errors]]; a value derived from a labelled estimate was stated as fact [[derived-value-loses-estimate-label]].
      3. **An invented premise (decision 8).** It is reported as success, so nothing downstream flags it [[agent-manufactured-missing-premise]].
      4. **Errors in always-loaded text (decisions 1 and 3).** They reach every turn, but the observed failures were visible, such as a tool retried until context ran out [[all-caps-tool-push-death-spiral]].

- Before:

      1. **What a reducer must keep.** Errors-and-edges reduction against raw input, scored on confident errors and next-action match. If reduced input matches raw on next actions with no added confident errors, reduction stays the default for that input kind; otherwise that kind goes in raw. What the reducer must keep verbatim becomes its contract. Settles the open limit of [[reduce-bulky-input-before-the-model-reads-it]].
      2. **Constraint survival on long tasks.** Where constrained actions come after compaction, persisting rules before the drop against compaction alone, scored by next actions that keep each rule [[agreement-held-by-next-actions]]. If violations do not differ, persisting rules becomes optional; if they do, it is a launch check. Settles [[persist-state-before-context-loss]] against [[constraint-text-loss-no-violations]].
      3. **Ask against act.** On ambiguous tasks with known intended readings, one targeted question before acting against acting on the likeliest reading and finishing unblocked work; score passes, needless questions and wrong guesses. If acting first matches passes and wrong guesses with fewer interruptions, it replaces asking where one reading is likeliest. Settles [[ask-before-acting-when-ambiguous]] against [[finish-unblocked-work-before-asking]].
      4. **Diagnosis with log against log alone.** Where failure diagnoses are already recorded but never shown, give the next attempt the diagnosis plus log, the log alone, or the diagnosis alone. If the log alone ties, drop the extra call. Settles [[verbal-reflection-on-failure]].
      5. **Note-reset against continuation on fixated runs,** with or without compaction, same budget cap, environment kept. A reset that wins stays the default response to fixation; a loss hands it back to continuation. Settles [[reset-context-to-break-fixation]] against [[continuation-dominates-restart]].

  After:

      1. **What a reducer must keep.** Errors-and-edges reduction against raw input, scored on work quality, missed needs, confident errors and total cost, with next-action match as a diagnostic only. Where reduction holds up, it stays an option for that input kind; otherwise use fuller or targeted views. What the reducer must keep verbatim becomes its contract. Settles the open limit of [[reduce-bulky-input-before-the-model-reads-it]].
      2. **Constraint survival on long tasks.** Where constrained actions come after compaction, persisting rules before the drop against compaction alone, scored by next actions that keep each rule [[agreement-held-by-next-actions]]. If violations do not differ, persisting can be lighter, though required state must still survive; if they do, it is a launch check. Settles [[persist-state-before-context-loss]] against [[constraint-text-loss-no-violations]].
      3. **Ask against act.** On ambiguous tasks with known intended readings, targeted questions before dependent work against acting on a visible default while finishing unblocked work; score completed work, missed gaps, wrong assumptions, needless questions, delay and rework. The result tunes which gaps count as routine; it does not let likelihood alone settle a consequential gap. Settles [[ask-before-acting-when-ambiguous]] against [[finish-unblocked-work-before-asking]].
      4. **Diagnosis with log against log alone.** Where failure diagnoses are already recorded but never shown, give the next attempt the diagnosis plus log, the log alone, or the diagnosis alone. If the log alone ties, a separate diagnosis call is optional for that kind of failure. Settles [[verbal-reflection-on-failure]].
      5. **Note-reset against continuation on fixated runs,** with or without compaction, same budget cap, environment kept. The result guides recovery for that kind of stall; neither becomes automatic. Settles [[reset-context-to-break-fixation]] against [[continuation-dominates-restart]].

- Before:

      - **Append-only history against self-edited context:** editing breaks the cache and lowered serving throughput [[suffix-cache-reuse-throughput-drop]] [[context-editing-cost-more-than-saved]]; which wins is not decided.
      - **Stable prefix against varied context:** uniform rhythms get imitated [[vary-repeated-context]]; how to vary without breaking the cache is open.

  After:

      - **Stable history against edited working views:** reported cache, cost and throughput trade-offs depend on setup [[suffix-cache-reuse-throughput-drop]] [[context-editing-cost-more-than-saved]]; needed originals are kept either way, and which view wins is open.
      - **Stable prefix against varied context:** rhythm imitation is a proposed reason to vary [[vary-repeated-context]]; variation is an option, not required, and how to vary without breaking the cache is open.

- Before:

      - **Ask or act by the cost of a wrong guess:** the owner's lens points there, but no idea yet maps that cost to asking (map, not yet covered); when to serve a labelled working default instead [[serve-a-working-default]] is also undecided.
      - **Ordering beyond one rule:** an instruction goes with the other instructions, before long reference text [[instruction-position-in-long-prompt]]; other ordering choices are open.

  After:

      - **Ask or act by the cost of a wrong guess:** decision 8 now chooses by consequence as well as likelihood; how to grade a gap as routine or material in practice, and when a labelled working default suffices [[serve-a-working-default]], remain open.
      - **Ordering:** an addendum after long policy text was ignored once [[instruction-position-in-long-prompt]]; no universal position is measured, so placement stays task-fit.

- Before:

      - **nana-pi** meets the always-loaded decision for the builder launch (preamble, brief and a known-bug digest selected by the brief's terms). Session-start context and project templates are partial and need re-checking after consolidation. It meets decision 3 on precedent (named paths the builder must read and import from), decision 4 on tool limits (unresolved launch lines listed as blind reach), and decision 7 (the planner returns readings and at most three questions, each with a default; a blocking question after owner silence is denied and the seat told to act on a default). Instruction lines record the round that added them. Gaps: pre-existing failures reach the seat after the build, not the builder before it; the seat's injected sources carry no stated precedence.
      - **second-brain** meets the always-loaded decision for resolvers and extractors (they load a slug map and find statements on demand), decision 5 on persisting (files and log lines written after each source) and decision 3 on precompute (the index regenerated after every merge). Gaps: the slug map has no cap; ideas move up into sign-off but nothing moves back down; abstention is partial (lint fails an attach no idea covers, yet support is still a leading verifier failure); unclear verdicts are listed but never put to the owner as a question; verifier diagnoses are recorded but no resolver sees them.

  After:

      - **nana-pi** (prior recorded observations, not checked against the revised decisions): the builder launch loaded a preamble, brief and a known-bug digest selected by the brief's terms (decision 1). Session-start context and project templates were partial and need re-checking after consolidation. Named paths the builder must read and import from gave precedent (decision 4), and unresolved launch lines were listed as blind reach (decision 5). The planner returns readings and at most three questions, each with a default, and a blocking question after owner silence is denied and the seat told to act on a default; compliance with the revised missing-information decision needs rechecking, since silence cannot resolve necessary information or authorization. Instruction lines record the round that added them. Gaps: pre-existing failures reach the seat after the build, not the builder before it; the seat's injected sources carry no stated precedence.
      - **second-brain** (prior recorded observations, not checked against the revised decisions): resolvers and extractors load a slug map and find statements on demand (decision 1), files and log lines are written after each source (decision 7), and the index is regenerated after every merge (decision 4). Gaps: the slug map has no cap; ideas move up into sign-off but nothing moves back down; abstention is partial (lint fails an attach no idea covers, yet support is still a leading verifier failure); unclear verdicts are listed but never put to the owner as a question; verifier diagnoses are recorded but no resolver sees them.

## Related decision changes
- context-engineering/1 replaced per its answer (principle, Default, Why, Changes when, check; audit open); question title kept; its agent-memory/1 and /6 cross-references kept.
- context-engineering/2 replaced per its answer (principle, Default, Why, Changes when, check; audit open); question title kept; stale Open note on the exact-anchor idea repaired. No particular cut approved.
- context-engineering/3: its check's cross-reference to /2 corrected (no per-line note required there); its remaining per-line-reason scoring flagged for its own turn, not adopted.
- context-engineering/9: its Default's cross-reference to /2 corrected (no per-line note required there); its per-edit failure-note scoring flagged for its own turn; the removal-first policy not adopted.
- context-engineering/3 replaced per its answer (principle, Default, Why, Changes when, check; audit open); question title kept; its earlier cross-reference and checker Open notes superseded.
- context-engineering/4 replaced per its answer (principle, Default, Why, Changes when, check); its 2026-11-24 audit pass reopened for the new text; question title kept.
- context-engineering/5 replaced per its answer (principle, Default, Why, Changes when, check; audit open); question title kept; its agent-memory/4 link kept. The harness-engineering/7 and agent-memory/4 pointers to it still hold.
- context-engineering/6 replaced per its answer (principle, Default, Why, Changes when, check); its 2026-11-24 audit pass reopened for the new text; question title kept.
- context-engineering/7 replaced per its answer (principle, Default, Why, Changes when, check); its 2026-11-24 audit pass reopened for the new text; question title kept.
- harness-engineering/4 and /11: Open notes added that context-engineering/7 no longer makes a short-note reset the default for fixation; their bodies, audits and substantive policies unchanged and pending.
- context-engineering/8 replaced per its answer (principle, Default, Why, Changes when, check); its 2026-11-24 audit pass reopened for the new text; question title kept. verification/1: Open note added that its pending agreement imposes no new record or form on context-engineering/8 and blocks no default it permits; its body, audit and policy unchanged and pending.
- context-engineering/9 replaced per its answer (principle, Default, Why, Changes when, check; audit open); question title kept; the improving-the-harness/1 conflict recorded explicitly, and improving-the-harness/1 given a narrow reciprocal Open note (body, audit and policy unchanged and pending).
- remove-false-cue-before-adding-instruction: rewording proposal remove-false-cue-before-adding-instruction@ce9-walkthrough-2026-11-26 filed in review/rewording-proposals.jsonl, replacing the owner-rejected claim that removal cannot induce new behaviour; its 2026-11-18 signed record stays in consumption/agreed.json and the snapshots until the closeout records the owner's acceptance.
