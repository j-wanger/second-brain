# Improving the harness theme: framing changes of 2026-11-27

Source: sources/owner/2026-11-27-walkthrough-improving-the-harness-1-improvement-triggers.md (owner answer "Yes" on improving-the-harness/1), for the summary's opening sentence, the triggers-and-fix section's heading, Default, Why and Changes when, the prioritization tension (agreed policy, limited comparative evidence for particular methods) and the nana-pi readout (marked a prior assessment against the earlier text, not rechecked). sources/owner/2026-11-27-walkthrough-improving-the-harness-2-scaffold-and-model.md (owner answer "Yes" on improving-the-harness/2), for the summary's scaffold-or-model clause, the supporting-system-or-model section's heading, Default, Why and Changes when (the credit-per-call rule left to a later decision), its cost line and the training tension. Compared with themes/improving-the-harness.md at dfbce0b3; each block's Before is an exact run of lines in that file and replacing them in order rebuilds the current file byte for byte (checked). The agreed theme record consumption/agreed.json theme:improving-the-harness is unchanged and no live acceptance is created.

## Changes (7 blocks)
- Before:

      Fix a recurring failure once, at the shared point every case passes through, and prefer reversible scaffold edits to weight edits. Score candidates with the agent that will run them; search on a denser score but accept on the strict one, never inside noise, and re-score earlier tasks. Keep detectors out of the reward and safety text out of the optimizer's reach. Put changes live in stages, and retire each aid per model once its failure stops.

  After:

      Act on a real need, risk or opportunity; fix the actual mechanism at a fitting scope; choose scaffold or model changes by need. Score candidates with the agent that will run them; search on a denser score but accept on the strict one, never inside noise, and re-score earlier tasks. Keep detectors out of the reward and safety text out of the optimizer's reach. Put changes live in stages, and retire each aid per model once its failure stops.

- Before:

      ### Where to make the fix
      **Default:** When one failure class recurs across many cases, fix it once at the shared point every case passes through, such as a common helper or runner [[fix-the-class-at-a-shared-point]]. Inside a prompt or skill, locate the part behind the failure by contrasting actions in failing and passing runs, and edit only there [[localize-the-edit-site]]. Requests for change can also come from the agent: what it asks for in real sessions [[grow-the-harness-from-agent-asks]], or its own reports on set triggers [[agent-reports-its-own-failures]].
      **Why:** Failures repeat: after a session with a visible failure, the next one failed more often [[failures-repeat-across-sessions]]. Case-by-case fixes are re-derived each time, and rewrites from whole-run feedback fix one task and break others.
      **Changes when:** the failure has been seen once. One case earns a stored note, independent cases a shared rule [[lesson-reach-needs-independent-cases]] (agent memory owns single lessons). Whether the failure is the agent's at all, not the environment's or noise, is evaluation's call [[separate-environment-faults]].

  After:

      ### What triggers a change, and where to fix it
      **Default:** Start from a useful need, risk or opportunity: failures, rework, owner corrections and agent requests, but also successful approaches, new requirements and chances to simplify. Capture signals from existing records and attributed reports, automating where that helps [[close-the-production-loop]]; a report prompts investigation without proving its diagnosis. One credible irreversible or compounding failure gets prompt containment and investigation or a bounded trial; other work is weighed by consequence, and a clear correction need not wait to recur. An agent's request is evidence of a need, not a build order [[grow-the-harness-from-agent-asks]], as are its own reports on set triggers [[agent-reports-its-own-failures]]. Fix the actual mechanism at a fitting scope: a shared point where cases truly share a cause [[fix-the-class-at-a-shared-point]], otherwise local or coordinated fixes. Contrasting failing and passing runs is one way to find the part to edit [[localize-the-edit-site]], not a requirement.
      **Why:** Failures repeat: after a session with a visible failure, the next one failed more often [[failures-repeat-across-sessions]], though repetition alone does not show a shared cause. Copies of one rule drift apart [[rule-lists-in-three-places-drifted]], and in one study localized edits regressed fewer tasks than rewrites from whole-run feedback [[localized-skill-edits-fewer-regressions]].
      **Changes when:** cases only look alike: co-failure is a clue, not proof [[flaky-suite-runs-fail-together]]. For a learned lesson, one case earns a stored note and independent cases a shared rule [[lesson-reach-needs-independent-cases]] (agent memory owns single lessons). Whether the failure is the agent's at all, not the environment's or noise, is evaluation's call [[separate-environment-faults]].

- Before:

      ### What to change: scaffold or weights
      **Default:** Prefer scaffold edits (prompts, memory, tools, control logic) where credit must stay traceable: they are fast and reversible; weight edits hide which change earned a gain [[improve-scaffold-before-weights]]. Write known task rules into the seed prompt, since an optimizer rarely invents one the seed does not state [[state-task-rules-in-the-seed]].
      **Why:** A scaffold edit can be removed and scored on its own; a gain inside the weights cannot be measured that way [[ablation-ladder]].
      **Changes when:** the work is reasoning rather than multi-step tasks. There a scaffold-only loop gave little, and the whole system scored below its base model [[scaffold-self-improvement-varies-by-task]] [[self-improving-agent-below-base-on-reasoning]]; whether weights help there, and when to switch, is not in the store. For coding agents, fine-tuning a smaller model on a few hundred trajectories from stronger models raised solve rates, per scaffold [[finetune-on-agent-trajectories]]; mixing trajectories from many datasets mostly, not always, gained [[mix-agent-training-data]] [[combined-env-datasets-mostly-gained]], and task quality limits the gain [[filtered-training-tasks-raised-resolve]]. In that branch, credit each call, not the episode [[credit-calls-not-episodes]].

  After:

      ### What to change: supporting system, model or both
      **Default:** Choose by need and expected value, neither lever inherently better: clearer requirements, context, tools or workflow, a suitable existing model, training, or a combination, preferring the simplest adequate one on quality and total cost [[improve-scaffold-before-weights]]. Record model, adapter, file, data and recipe versions, and credit the whole tested change unless evidence separates contributions [[ablation-ladder]]. Write known task rules into the seed prompt, since an optimizer rarely invents one the seed does not state [[state-task-rules-in-the-seed]]. Choose and check training data for the intended work, keeping generated material labelled and preserving cases important to the objective [[mix-agent-training-data]].
      **Why:** The evidence does not establish a universal order. A scaffold-only loop gave little on reasoning, where the whole system scored below its base model [[scaffold-self-improvement-varies-by-task]] [[self-improving-agent-below-base-on-reasoning]]; a few hundred stronger-model trajectories lifted a smaller coding model, per scaffold [[finetune-on-agent-trajectories]]; joint prompt-and-weight tuning beat either alone in small-model pipelines [[optimize-scaffold-and-weights-together]].
      **Changes when:** comparisons on our work favour another lever, or costs, data or interfaces change the trade: mixing trajectory sources mostly, not always, gained [[mix-agent-training-data]] [[combined-env-datasets-mostly-gained]] and task quality limited the gain [[filtered-training-tasks-raised-resolve]]; one small-scale study did not detect a difference from weakly checked trajectories, which establishes neither equivalence nor acceptance [[unverified-trajectories-still-teach]]. Whether to credit each call rather than the episode is a later decision [[credit-calls-not-episodes]].

- Before:

      4. **Scaffold or weights.** A weight edit is slow to undo and hides its credit [[improve-scaffold-before-weights]]; decide it deliberately.

  After:

      4. **Supporting system or model.** Training costs data, compute and upkeep up front, and both trained versions and interacting scaffold edits can be hard to attribute [[improve-scaffold-before-weights]]; record versions and decide on total cost.

- Before:

      - The store cannot yet decide when to switch from scaffold to weights, supervised against reinforcement training, or how to build training environments.
      - How to rank change requests by recurrence and cost (corrections, abandoned work, expected harm) is not in the store; failures do repeat [[failures-repeat-across-sessions]] (see the map).

  After:

      - Choosing scaffold, model or both by need and total cost is agreed; the store has little comparative evidence on our work for when training pays off, supervised against reinforcement training, or how to build training environments.
      - Prioritizing change requests by consequence, recurrence, likely benefit and total cost is agreed, with no mandatory formula; comparative evidence for particular prioritization methods remains limited. Failures do repeat [[failures-repeat-across-sessions]] (see the map).

- Before:

      - **nana-pi**: project-templates meets [[fix-the-class-at-a-shared-point]]: templates/_shared is the one source of the working section and the three frontier seeds, pulled in by Jinja include, adopt-structure and nana-setup project. No other feature cites this theme.

  After:

      - **nana-pi** (a prior assessment against the earlier text, not rechecked): project-templates meets [[fix-the-class-at-a-shared-point]]: templates/_shared is the one source of the working section and the three frontier seeds, pulled in by Jinja include, adopt-structure and nana-setup project. No other feature cites this theme.

- Before:

      - 2026-11-18 p: signed off in the Atlas

  After:

      - 2026-11-18 p: signed off in the Atlas
      - 2026-11-27 (improving-the-harness/1 walkthrough): summary, the triggers-and-fix section, the ranking tension and the nana-pi readout aligned with the owner-approved decision (sources/owner/2026-11-27-walkthrough-improving-the-harness-1-improvement-triggers.md); the theme record is re-recorded at the theme closeout.
      - 2026-11-27 (improving-the-harness/2 walkthrough): summary, the supporting-system-or-model section, its cost line and the training tension aligned with the owner-approved decision (sources/owner/2026-11-27-walkthrough-improving-the-harness-2-scaffold-and-model.md); the theme record is re-recorded at the theme closeout.
