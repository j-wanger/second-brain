# improving-the-harness/2: governing-idea rewordings and metadata inventory (2026-11-27)
Drafts for the reviewer's review, not applied or filed. Source: sources/owner/2026-11-27-walkthrough-improving-the-harness-2-scaffold-and-model.md (owner answer "Yes"). Targets are the active items in Coverage().items (scaffold-self-improvement-varies-by-task and unverified-trajectories-still-teach also have dropped concepts/ archives, untouched). None of the targets has a direct record; all are direct statement edits with History at the improving-the-harness theme closeout. Signed and READ records, all live decision bundles, the agreement cache and the improving-the-harness/1 queue are unchanged. Metadata fields are in review/improving-the-harness-2-metadata-2026-11-27.json only.

## improve-scaffold-before-weights (idea; no direct record; concepts/improve-scaffold-before-weights.md)
- Conflict: its statement holds scaffold edits fast, reversible and credit-preserving and weight edits credit-hiding; improving-the-harness/2 chooses by need, feasibility and total cost, says neither format guarantees easy reversal or causal understanding, and credits the whole tested change unless evidence separates contributions.
- Current (32 words): "When an agent improves itself from its own runs, scaffold edits (prompts, memory, tools, control logic) are fast and reversible and keep credit traceable; weight edits hide which change earned a gain."
- Draft (36 words): "Choose scaffold edits (prompts, memory, tools, control logic), weight training or both by need, feasibility and total cost. Neither is inherently reversible or traceable: record versions, and credit the whole tested change unless evidence separates contributions."
- Display name: "Choose scaffold or weight changes by need; neither keeps credit traceable by itself" (slug kept; current "Scaffold edits keep credit traceable; weight edits hide it")
- Path: direct statement edit with History at the theme closeout.

## mix-agent-training-data (idea; no direct record; concepts/mix-agent-training-data.md)
- Conflict: its statement prescribes many datasets over the in-domain one and a shared format; improving-the-harness/2 mixes sources where that helps coverage or performance, without requiring many datasets or assuming more variety helps, and uses a shared format where it earns its maintenance cost.
- Current (33 words): "When fine-tuning a model for agent work, mix trajectories from many datasets rather than only the in-domain one. One shared trajectory format makes mixing cost one converter per dataset plus one per harness."
- Draft (39 words): "Mixing agent training sources can help coverage or performance; check each source's fit rather than assuming more variety helps. A shared format can cut conversion work across many sources and harnesses if it preserves meaning and earns its upkeep."
- Display name: "Mix agent training sources where they help coverage" (slug kept; current "Fine-tune an agent model on many trajectory sources, not one")
- Path: direct statement edit with History at the theme closeout.

## sft-trajectory-filters (technique; no direct record; evidence/sft-trajectory-filters.md)
- Conflict: its statement prescribes submit, judge, 40-line patch and 600-token filters; improving-the-harness/2 has no compulsory patch-size filter and preserves important cases a convenient filter might discard.
- Current (40 words): "Before fine-tuning on agent trajectories, drop those that did not end in a submit, whose fix a model judge says does not address its prompt, whose patch changes more than 40 lines, or whose tool responses average over 600 tokens."
- Draft (40 words): "One pipeline dropped training trajectories that did not end in a submit, whose fix a model judge said misses its prompt, whose patch exceeded 40 lines or whose tool responses averaged over 600 tokens; such filters can drop useful cases."
- Display name: unchanged ("Filter fine-tuning trajectories by ending, judged fix and shape")
- Path: direct statement edit with History at the theme closeout.

## training-trajectory-quality-filter (technique; no direct record; evidence/training-trajectory-quality-filter.md)
- Conflict: its statement requires a thought on at least 80% of tool calls; improving-the-harness/2 has no reasoning-text quota.
- Current (28 words): "Before fine-tuning on agent trajectories, reject ones with bad tool-call formatting, require a thought on at least 80% of tool calls, and check that each conversation ends properly."
- Draft (38 words): "Before fine-tuning on agent trajectories, one pipeline rejected bad tool-call formatting, required a thought on at least 80% of tool calls and checked that each conversation ended properly; the thought quota is that pipeline's choice, not a rule."
- Display name: unchanged ("Filter training trajectories with format and completeness checks")
- Path: direct statement edit with History at the theme closeout.

## synthesize-missing-step-thoughts (technique; no direct record; evidence/synthesize-missing-step-thoughts.md)
- Conflict: its statement writes reasoning from the agent's perspective; improving-the-harness/2 treats synthetic explanations as generated teaching material, not records of the original agent's reasoning.
- Current (32 words): "For training trajectories whose tool-call steps carry no reasoning, have a small model (o4-mini) write one concise reasoning sentence from the agent's perspective, given the history truncated to 500 characters per step."
- Draft (37 words): "For training steps that carry no reasoning, one pipeline had a small model (o4-mini) write a concise reasoning sentence from the history, truncated to 500 characters per step; label it generated teaching material, not the agent's reasoning."
- Display name: "Generate labelled teaching explanations for tool-call steps that lack reasoning" (slug kept; current "Fill missing thoughts on tool-call steps with a model")
- Path: direct statement edit with History at the theme closeout.

## two-rollout-patch-recall (technique; no direct record; evidence/two-rollout-patch-recall.md)
- Conflict: its statement keeps tasks on patch agreement with no tests; improving-the-harness/2 says agreement between two patches does not establish correctness.
- Current (38 words): "One rollout writes a patch and PR description; a fresh rollout works from that description on the clean repo. Keep the task if enough changed lines of the first patch appear verbatim in the second. No tests run."
- Draft (38 words): "One rollout writes a patch and PR description; a fresh rollout works from that description on the clean repo, and the task is kept if enough first-patch lines recur verbatim. No tests run, so agreement is not correctness."
- Display name: "Keep a task on patch-line recall in a fresh second rollout (not a correctness check)" (slug kept; current "Soft-verify a task by line recall between two independent rollouts")
- Path: direct statement edit with History at the theme closeout.

## verification-threshold-no-sft-difference (evidence; no direct record; evidence/verification-threshold-no-sft-difference.md)
- Conflict: its statement reads a non-significant result as no difference; the preread limits treat p = .066 at limited SFT scale as non-rejection, not shown equality or acceptance safety.
- Current (31 words): "Training on data filtered at patch-recall thresholds 0, 0.25, 0.75 and 1 gave no significant difference (Kruskal-Wallis p = .066, up to 7,400 samples); unverified first-rollout trajectories did about as well."
- Draft (33 words): "Training on data filtered at patch-recall thresholds 0, 0.25, 0.75 and 1 showed no significant difference (Kruskal-Wallis p = .066, up to 7,400 samples); this non-detection at limited scale does not establish equivalence."
- Display name: "No significant difference detected across patch-agreement filter thresholds, at limited scale" (slug kept; current "Fine-tuning data filtered at any patch-agreement threshold trained equally well")
- Path: direct statement edit with History at the theme closeout.

## render-missing-apis-as-code-calls (technique; no direct record; evidence/render-missing-apis-as-code-calls.md)
- Conflict: its statement renders an API the target agent lacks after an argument check; improving-the-harness/2 validates the target's actual tool interfaces, and an argument check does not provide the tool.
- Current (40 words): "When converting trajectories for a target agent, render a dataset-specific API the agent lacks as a Python call inside its generic code-execution tool, after checking the arguments against the API signature; a call that fails the check is not rendered."
- Draft (37 words): "When converting trajectories, one converter rendered a dataset-specific API the target agent lacks as a Python call in its code tool after an argument check; that teaches calls the runtime cannot run unless the API exists there."
- Display name: unchanged ("Render tools the target agent lacks as calls in its code tool")
- Path: direct statement edit with History at the theme closeout.

## gepa-matched-sft-cheaper-combo-higher (evidence; no direct record; evidence/gepa-matched-sft-cheaper-combo-higher.md)
- Conflict: its statement gives the serving-cost difference as measured; the source's serving prices are estimates, on one subset and model without trials.
- Current (33 words): "With gpt-4.1 on a subset of one information-extraction benchmark, GEPA prompt optimization gained +2.1 points against +1.9 for SFT, at ~20% lower serving cost; GEPA combined with SFT performed 2.7% over SFT alone."
- Draft (35 words): "With gpt-4.1 on a subset of one information-extraction benchmark, GEPA prompt optimization gained +2.1 points against +1.9 for SFT, at an estimated ~20% lower serving cost; GEPA combined with SFT performed 2.7% over SFT alone."
- Display name: unchanged ("On one extraction benchmark subset with gpt-4.1, prompt optimization matched fine-tuning cheaper, and both together scored 2.7% over fine-tuning alone")
- Path: direct statement edit with History at the theme closeout.

## unverified-trajectories-still-teach (evidence; no direct record; evidence/unverified-trajectories-still-teach.md, active; the dropped concepts/ archive is untouched)
- Conflict: its statement says unchecked trajectories "taught about as well" without a non-equivalence or acceptance limit; the local SERA notes report observed similarity at small scale, and improving-the-harness/2 keeps unverified examples' limitations explicit and independent acceptance evidence unweakened. Same evidence limit as the threshold finding; not new policy.
- Current (39 words): "For a coding agent's fine-tuning data, trajectories kept with no check taught about as well as ones kept only when a second rollout reproduced the patch (self-agreement, not tested correctness), at small scale. Scorers that grade may differ (inferred)."
- Draft (39 words): "For a coding agent's fine-tuning data, models trained on unchecked trajectories scored similarly to those trained on ones a second rollout reproduced (self-agreement, not tested correctness), at small scale. This does not establish equivalence or replace independent acceptance evidence."
- Display name: "Unchecked trajectories trained similarly at small scale (not equivalence)" (slug kept; current "Unverified agent trajectories can still teach a fine-tuned model")
- Path: direct statement edit with History at the theme closeout.

## Checked and left unchanged (bounded observations or optional techniques)
- finetune-on-agent-trajectories and optimize-scaffold-and-weights-together: statements already bounded (gains per scaffold; the joint gain does not show which lever earned it); only their relation reasons to improve-scaffold-before-weights are queued.
- Findings stated with their settings: bootstrapped-trace-finetune-66-to-87 (informal run), combined-env-datasets-mostly-gained (runs not stated), fast-slow-training-sample-efficient, few-hundred-trajectories-lifted-32b-agent (one fork of one scaffold), filtered-training-tasks-raised-resolve, mixed-agent-data-beat-in-domain, prompts-plus-weights-beat-each-small-models, scaffold-self-improvement-varies-by-task (active evidence), self-improving-agent-below-base-on-reasoning, soft-verified-repo-specialization, synthetic-task-trajectories-lifted-32b (authors' claim), trajectory-format-churned.
- Techniques describing one implementation, optional under the decision: blank-old-axtrees-to-fit-training-limit (conditional on its stated limit, with a trim notice), condenser-sft-by-replaying-trigger, escape-call-markup-outside-call-role, tag-trajectories-with-resolved-flag (keeps failures with status), vague-bug-prompt-from-call-graph (states no bug is planted).
- Incoming: self-correction-needs-external-signal's relation to finetune-on-agent-trajectories is bounded (small scale) and unchanged.

## Summary table
| Slug | Kind | Record | Current words | Draft words | Display name after |
|---|---|---|---|---|---|
| improve-scaffold-before-weights | idea | no direct record | 32 | 36 | Choose scaffold or weight changes by need; neither keeps credit traceable by itself |
| mix-agent-training-data | idea | no direct record | 33 | 39 | Mix agent training sources where they help coverage |
| sft-trajectory-filters | technique | no direct record | 40 | 40 | unchanged |
| training-trajectory-quality-filter | technique | no direct record | 28 | 38 | unchanged |
| synthesize-missing-step-thoughts | technique | no direct record | 32 | 37 | Generate labelled teaching explanations for tool-call steps that lack reasoning |
| two-rollout-patch-recall | technique | no direct record | 38 | 38 | Keep a task on patch-line recall in a fresh second rollout (not a correctness check) |
| verification-threshold-no-sft-difference | evidence | no direct record | 31 | 33 | No significant difference detected across patch-agreement filter thresholds, at limited scale |
| render-missing-apis-as-code-calls | technique | no direct record | 40 | 37 | unchanged |
| gepa-matched-sft-cheaper-combo-higher | evidence | no direct record | 33 | 35 | unchanged |
| unverified-trajectories-still-teach | evidence | no direct record | 39 | 39 | Unchecked trajectories trained similarly at small scale (not equivalence) |

## Decision text and bundle impacts at the closeout
- Item-based: none of the changed items is in an agreed decision bundle (improving-the-harness/2 is not yet recorded); no refresh from item edits..
- Text: the title change affects no other decision (no citation of the old title); no citation refresh. improving-the-harness/2 itself is recorded at the closeout.
- Overlap with the improving-the-harness/1 queue: none of these items or fields; its 11 drafts, 11 metadata fields, Notes replacement and four refreshes stay as queued.
- Earlier queues naming these items: none.

## JSON (drafts)
```json
[
 {
  "slug": "improve-scaffold-before-weights",
  "draft": "Choose scaffold edits (prompts, memory, tools, control logic), weight training or both by need, feasibility and total cost. Neither is inherently reversible or traceable: record versions, and credit the whole tested change unless evidence separates contributions.",
  "display_name": "Choose scaffold or weight changes by need; neither keeps credit traceable by itself"
 },
 {
  "slug": "mix-agent-training-data",
  "draft": "Mixing agent training sources can help coverage or performance; check each source's fit rather than assuming more variety helps. A shared format can cut conversion work across many sources and harnesses if it preserves meaning and earns its upkeep.",
  "display_name": "Mix agent training sources where they help coverage"
 },
 {
  "slug": "sft-trajectory-filters",
  "draft": "One pipeline dropped training trajectories that did not end in a submit, whose fix a model judge said misses its prompt, whose patch exceeded 40 lines or whose tool responses averaged over 600 tokens; such filters can drop useful cases.",
  "display_name": null
 },
 {
  "slug": "training-trajectory-quality-filter",
  "draft": "Before fine-tuning on agent trajectories, one pipeline rejected bad tool-call formatting, required a thought on at least 80% of tool calls and checked that each conversation ended properly; the thought quota is that pipeline's choice, not a rule.",
  "display_name": null
 },
 {
  "slug": "synthesize-missing-step-thoughts",
  "draft": "For training steps that carry no reasoning, one pipeline had a small model (o4-mini) write a concise reasoning sentence from the history, truncated to 500 characters per step; label it generated teaching material, not the agent's reasoning.",
  "display_name": "Generate labelled teaching explanations for tool-call steps that lack reasoning"
 },
 {
  "slug": "two-rollout-patch-recall",
  "draft": "One rollout writes a patch and PR description; a fresh rollout works from that description on the clean repo, and the task is kept if enough first-patch lines recur verbatim. No tests run, so agreement is not correctness.",
  "display_name": "Keep a task on patch-line recall in a fresh second rollout (not a correctness check)"
 },
 {
  "slug": "verification-threshold-no-sft-difference",
  "draft": "Training on data filtered at patch-recall thresholds 0, 0.25, 0.75 and 1 showed no significant difference (Kruskal-Wallis p = .066, up to 7,400 samples); this non-detection at limited scale does not establish equivalence.",
  "display_name": "No significant difference detected across patch-agreement filter thresholds, at limited scale"
 },
 {
  "slug": "render-missing-apis-as-code-calls",
  "draft": "When converting trajectories, one converter rendered a dataset-specific API the target agent lacks as a Python call in its code tool after an argument check; that teaches calls the runtime cannot run unless the API exists there.",
  "display_name": null
 },
 {
  "slug": "gepa-matched-sft-cheaper-combo-higher",
  "draft": "With gpt-4.1 on a subset of one information-extraction benchmark, GEPA prompt optimization gained +2.1 points against +1.9 for SFT, at an estimated ~20% lower serving cost; GEPA combined with SFT performed 2.7% over SFT alone.",
  "display_name": null
 },
 {
  "slug": "unverified-trajectories-still-teach",
  "draft": "For a coding agent's fine-tuning data, models trained on unchecked trajectories scored similarly to those trained on ones a second rollout reproduced (self-agreement, not tested correctness), at small scale. This does not establish equivalence or replace independent acceptance evidence.",
  "display_name": "Unchecked trajectories trained similarly at small scale (not equivalence)"
 }
]
```

## Closeout queue (reviewer-accepted 2026-11-27 at cbdde17c; review/codex-review/improving-the-harness-2-audit-2026-11-27.md)
- Accepted as unapplied candidates for the improving-the-harness theme closeout only: the 10 drafts above, with their display names, and the 4 typed metadata entries in review/improving-the-harness-2-metadata-2026-11-27.json.
- Signed: none. Direct edits with History (10): improve-scaffold-before-weights, mix-agent-training-data, sft-trajectory-filters, training-trajectory-quality-filter, synthesize-missing-step-thoughts, two-rollout-patch-recall, verification-threshold-no-sft-difference, render-missing-apis-as-code-calls, gepa-matched-sft-cheaper-combo-higher, unverified-trajectories-still-teach.
- No bundle refresh from improving-the-harness/2. The improving-the-harness/1 queue (11 drafts, 11 metadata fields, the close-the-production-loop Notes replacement and four refreshes) is unchanged; cumulative improving-the-harness queue: 21 drafts, 15 metadata fields, one Notes replacement, four refreshes.
