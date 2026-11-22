---
name: Context engineering
status: agreed
---
Load little, keep it stable, fetch the rest. The always-loaded layer holds instructions, which file wins on a conflict, and pointers; facts the agent would otherwise guess are handed in; bulky material is reduced where it enters, never afterwards; tool text says what it left out. Before dropping anything, write down what must survive; restart a fixated run from a note. When information is missing, say so. Check hardest for lost constraints and confident claims; token savings are cheap.

## Strategy

This is the default context policy, in the order a window is built. The signed view is that every fixed policy fails on some task and the policy should be learned from runs [[learn-the-context-policy]]; until a learned policy beats this one on the same tasks, an agent applies the defaults below. Agent memory owns what persists across runs; harness engineering owns which tools exist and when to retry; agent boundaries owns which sources may enter at all, their trust tier and keeping secrets out.

### 1. What loads on every turn
**Default:** Instructions, a stated order of precedence between instruction files, and one-line pointers to everything else [[keep-loaded-context-small]] [[state-precedence-between-instruction-files]]. Knowledge moves up into this layer as it proves useful and back down to a pointer when it stops being needed [[knowledge-moves-between-layers]]. Keep the prefix byte-stable and the history append-only, so the provider's cache keeps serving it [[stable-prefix-for-cache]].
**Why:** This layer costs tokens every turn and its errors spread to everything the agent does; the best pass rates came from files holding a few content categories, not all of them [[agents-md-category-subsets-flat]]. Files with no stated order leave the agent to pick either rule; one sentence naming the winner moved most stale-doc choices to the code [[code-wins-sentence-fixed-stale-docs]].
**Changes when:** The task uses more than you loaded. Cutting tools below the set the task actually uses, or deferring all of them, hurt [[below-hot-set-tool-cuts-hurt]]. How small is small depends on the model's measured effective context length on your workload, not its advertised window [[measure-effective-context-length]].

### 2. How instruction text is worded
**Default:** Pick the form by the failure: a ban for a discrete action, a recipe for a wrong output shape, a required slot for an omission [[match-instruction-form-to-failure]]. Worked examples obey the rules beside them, since agents copy examples more closely than prose [[examples-obey-their-rules]]. Remove a false cue before adding an instruction [[remove-false-cue-before-adding-instruction]]. Record why each line exists where maintainers see it [[record-why-each-instruction-exists]], and keep a person in the deletion path: a comment-driven deletion protocol emptied prompts and scored worse [[deletion-protocol-emptied-prompts]]. Code edits another component's text only at exact wording, else leaves it intact and reports [[edit-upstream-text-only-at-exact-anchors]].
**Why:** An instruction that fights the model's training fails on its own, and repetition and all-caps are the signal [[instruction-fights-the-weights]]; all-caps wording pushed agents to retry a broken tool until context ran out [[all-caps-tool-push-death-spiral]].
**Changes when:** A behavioural check measures the wording change. Removal first is the bet for when nothing measures it; with a check, an added instruction can be tested and kept on its result [[remove-false-cue-before-adding-instruction]].

### 3. What to hand the agent for this task
**Default:** Hand over what is already known and would otherwise be guessed: the edit's exact location and extent [[give-the-located-target]], the fixtures and helpers to build on [[build-on-what-the-workspace-holds]], and which tests failed before work began [[tell-agent-pre-existing-failures]]. When the context is known before the question, digest it in idle time [[precompute-before-the-question]]. For a single generation call, budget each part of the prompt on its own [[assemble-one-shot-prompt-by-part]].
**Why:** Agents often know what to do but miss where; a file-role list cut extra edits [[boundary-contract-cut-extra-edits]]. With no precedent to follow, agents fall back on shared defaults rather than the project's [[agents-shared-defaults-without-precedent]]. A digest built in idle time can pay: a distilled wiki beat raw search at a fraction of the cost [[distilled-wiki-beat-raw-search]].
**Changes when:** The model re-explores and ignores the location, or the target is a whole path rather than a line: then naming it did not help and often hurt [[location-answers-helped-weak-models]] [[naming-target-path-hurt-most]]. A digest must repay its build [[memory-build-pays-back-late]].

### 4. How retrieved material and tool output enter
**Default:** Admit material in this order. Search only for a missing required fact; polishing wording, adding examples or citing nonessential detail does not justify another search [[stop-search-when-evidence-suffices]]. Read retrieved items as their own stage, which may answer "nothing relevant" [[reading-is-a-stage]]. Reduce bulky input (logs, arrays, pages) to what the task needs before the model reads it, keeping errors and edges [[reduce-bulky-input-before-the-model-reads-it]]; the raw record stays the authority that derived text points back to [[derived-knowledge-checkable-against-origin]]. Change content only where it enters, never history the model already saw [[model-history-changed-only-where-content-enters]], and keep a reasoning model's earlier reasoning where its format expects it [[keep-own-reasoning-in-turn-history]]. Tool text states its own limits: caps, partial pages, estimates, namespaces [[tool-output-states-its-limits]]. Tool interfaces and prompt data are written for the model and tuned on held-out tasks [[tool-interface-is-context]] [[represent-prompt-data-for-the-model]].
**Why:** Agents and model verifiers repeat whatever scope or certainty the text claims; a language server returned a third of the references with nothing marking it partial [[language-server-silently-partial]]. The raw log was among the worst contexts, at the highest cost [[raw-ci-log-scored-worst]], and a retrieved summary of a related task scored below no context at all [[context-reuse-selection-mattered]].
**Changes when:** The reducer can drop the deciding line. A lossy log reducer gave confident errors where the raw log gave none [[lossy-reducer-confident-errors]]; accept a reducer only if the agent's next action matches under raw and reduced input [[shortened-context-keeps-next-action]].

### 5. What happens as the window fills
**Default:** While the window holds, keep raw history; masking and summaries both scored below it in one setup [[context-management-lost-to-raw-once]]. Every reaction to fullness reads one shared measure [[one-fullness-measure-for-context-actions]]. Before anything is dropped, the agent writes what must survive to durable storage [[persist-state-before-context-loss]]. On a run fixated on a hypothesis or subtask past its use, clear the context and restart from a short note, keeping the environment [[reset-context-to-break-fixation]] and accepted stages [[freeze-accepted-stages]].
**Why:** In the hardest cell of a stress probe, rules stated as asides did not survive one compaction [[aside-rules-lost-in-compaction]]. With split measures, tool output was cut while compaction never fired, and the agent stalled [[split-fullness-measures-dead-zone]]. Compaction keeps the work driving a fixation.
**Changes when:** A stream of tasks in one place lets a learned policy pay back. Self-edited context beat summary compaction on only one of two benchmarks [[self-edited-context-results]], and learned per-repo context paid back only after several tasks [[learned-context-pays-after-six-tasks]].

### 6. What the next attempt gets after a failure
**Default:** A short diagnosis, written by the agent, of why the attempt failed, given alongside the raw log, not the log alone [[verbal-reflection-on-failure]].
**Why:** Without it, the agent repeats the same mistake or re-derives the same fix; a diagnosed tool flaw written into its description made later agents faster [[agent-rewritten-tool-description-faster]].
**Changes when:** The extra call does not pay: with information held equal, the lesson did not beat the transcript [[lesson-did-not-beat-transcript]]; then give the log alone. Storing the lesson for later runs is agent memory's decision.

### 7. When information is missing
**Default:** Say what is missing or false rather than invent [[abstain-when-unsupported]]. On an ambiguous task, ask one question aimed at the specific unknown before acting, and store the answer [[ask-before-acting-when-ambiguous]].
**Why:** One agent ran the right probe, got a negative result, then manufactured the premise and reported success [[agent-manufactured-missing-premise]]. Agents almost never ask unprompted [[agents-rarely-ask-unprompted]].
**Changes when:** No one will answer in time and the unknown is minor: the idea's own bounds say pick a default, record it and continue [[ask-before-acting-when-ambiguous]]. Acting on the likeliest reading and finishing the unblocked work [[finish-unblocked-work-before-asking]] is the contested alternative; asking has a cost, since needless questions on clean specs fell below the bare model [[write-then-ask-gain-and-false-alarms]]. Trial 3 decides whether the alternative widens.

## Where being wrong costs most
Ranked by cost:
1. **Losing a constraint when context drops (decision 5).** Silent, and can be acted on later: aside rules vanished in the hardest cell of one probe [[aside-rules-lost-in-compaction]], and classifiers picking what to keep missed rules phrased as facts [[declarative-rules-escaped-form-classifiers]]. Lost text did not always change behaviour [[constraint-text-loss-no-violations]], so score what survives by the agent's next actions, not by the summary text [[agreement-held-by-next-actions]].
2. **Confident claims from partial input (decision 4).** Silent and passed on: verifiers repeat the claimed certainty [[tool-output-states-its-limits]]; a lossy reducer produced confident errors [[lossy-reducer-confident-errors]]; a value derived from a labelled estimate was stated as fact [[derived-value-loses-estimate-label]].
3. **An invented premise (decision 7).** It is reported as success, so nothing downstream flags it [[agent-manufactured-missing-premise]].
4. **Errors in always-loaded text (decisions 1-2).** They reach every turn, but the observed failures were visible, such as a tool retried until context ran out [[all-caps-tool-push-death-spiral]].
5. **Cheap and reversible:** cache layout, retrieval depth within the range where depth did not move scores [[rerank-and-depth-moved-raw-retrieval]], digest timing, wording polish, tool counts above the used set. They cost tokens or latency, which are measured directly; default and move on.

## What to try next
1. **What a reducer must keep.** Errors-and-edges reduction against raw input, scored on confident errors and next-action match. If reduced input matches raw on next actions with no added confident errors, reduction stays the default for that input kind; otherwise that kind goes in raw. What the reducer must keep verbatim becomes its contract. Settles the open limit of [[reduce-bulky-input-before-the-model-reads-it]].
2. **Constraint survival on long tasks.** Where constrained actions come after compaction, persisting rules before the drop against compaction alone, scored by next actions that keep each rule [[agreement-held-by-next-actions]]. If violations do not differ, persisting rules becomes optional; if they do, it is a launch check. Settles [[persist-state-before-context-loss]] against [[constraint-text-loss-no-violations]].
3. **Ask against act.** On ambiguous tasks with known intended readings, one targeted question before acting against acting on the likeliest reading and finishing unblocked work; score passes, needless questions and wrong guesses. If acting first matches passes and wrong guesses with fewer interruptions, it replaces asking where one reading is likeliest. Settles [[ask-before-acting-when-ambiguous]] against [[finish-unblocked-work-before-asking]].
4. **Diagnosis with log against log alone.** Where failure diagnoses are already recorded but never shown, give the next attempt the diagnosis plus log, the log alone, or the diagnosis alone. If the log alone ties, drop the extra call. Settles [[verbal-reflection-on-failure]].
5. **Note-reset against continuation on fixated runs,** with or without compaction, same budget cap, environment kept. A reset that wins stays the default response to fixation; a loss hands it back to continuation. Settles [[reset-context-to-break-fixation]] against [[continuation-dominates-restart]].

## Tensions and open questions
- **Where the floor of "small" lies** is open: cuts below the used tool set hurt [[below-hot-set-tool-cuts-hurt]], and no stable onset of length damage was found [[context-rot-no-stable-onset]].
- **Append-only history against self-edited context:** editing breaks the cache and lowered serving throughput [[suffix-cache-reuse-throughput-drop]] [[context-editing-cost-more-than-saved]]; which wins is not decided.
- **Stable prefix against varied context:** uniform rhythms get imitated [[vary-repeated-context]]; how to vary without breaking the cache is open.
- **More retrieved items may not hurt** strong models [[no-dilution-loss-to-100k-tokens]], yet deep retrieval lost points in another setup [[rerank-and-depth-moved-raw-retrieval]]; where the line falls is open.
- **Workspace precedent is often followed unprompted** [[open-repos-followed-local-precedent]], so telling the agent may matter only for distant precedent.
- **A custom tool interface may be unnecessary:** a bash-only agent was said to match one [[bash-only-agent-matched-aci]].
- **Abstention has no reliable trigger:** score thresholds barely helped [[top-score-abstention-unreliable]].
- **Runtime status, pulled or pushed:** a pulled status tool helped [[pull-status-not-pushed-nudges]]; a budget line each cycle is the contrasting pattern [[state-budget-standing-each-cycle]].
- **Ask or act by the cost of a wrong guess:** the owner's lens points there, but no idea yet maps that cost to asking (map, not yet covered); when to serve a labelled working default instead [[serve-a-working-default]] is also undecided.
- **Ordering beyond one rule:** an instruction goes with the other instructions, before long reference text [[instruction-position-in-long-prompt]]; other ordering choices are open.

## Where our projects stand
- **nana-pi** meets the always-loaded decision for the builder launch (preamble, brief and a known-bug digest selected by the brief's terms). Session-start context and project templates are partial and need re-checking after consolidation. It meets decision 3 on precedent (named paths the builder must read and import from), decision 4 on tool limits (unresolved launch lines listed as blind reach), and decision 7 (the planner returns readings and at most three questions, each with a default; a blocking question after owner silence is denied and the seat told to act on a default). Instruction lines record the round that added them. Gaps: pre-existing failures reach the seat after the build, not the builder before it; the seat's injected sources carry no stated precedence.
- **second-brain** meets the always-loaded decision for resolvers and extractors (they load a slug map and find statements on demand), decision 5 on persisting (files and log lines written after each source) and decision 3 on precompute (the index regenerated after every merge). Gaps: the slug map has no cap; ideas move up into sign-off but nothing moves back down; abstention is partial (lint fails an attach no idea covers, yet support is still a leading verifier failure); unclear verdicts are listed but never put to the owner as a question; verifier diagnoses are recorded but no resolver sees them.

## History
- 2026-11-18 t1: written from the pack
- 2026-11-18 t2: revised after verification (review/themes/context-engineering-verify.jsonl)
- 2026-11-18 t3: second-check fixes (review/themes/context-engineering-recheck.jsonl)
- 2026-11-19 t2: refreshed after b167-b170 (keep-loaded-context-small consolidated, counts and mixed findings corrected; reduce-bulky-input-before-the-model-reads-it added; effective context length findings added; one-shot prompt, false-cue and skill findings moved out of the thin list; second-brain index gap closed by MAP.md)
- 2026-11-19 t2b: 11 fixes from the independent check
- 2026-11-19 t3: rewritten to the v3 format (strategy, cost of error, trials; counts removed)
- 2026-11-19 t3b: fixes from the accuracy check and the outside fit review
- 2026-11-18 p: signed off in the Atlas
- 2026-11-21 t3c: cites newly signed ideas (lint)
- 2026-11-21 p: signed off in the Atlas
