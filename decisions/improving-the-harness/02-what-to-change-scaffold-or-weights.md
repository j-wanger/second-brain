---
id: improving-the-harness/2
theme: improving-the-harness
question: 'What to change: scaffold or weights'
status: proposed
ideas:
- improve-scaffold-before-weights
- state-task-rules-in-the-seed
- optimize-scaffold-and-weights-together
---
**Default:** Prefer scaffold edits (prompts, memory, tools, control logic) where credit must stay traceable: they are fast and reversible; weight edits hide which change earned a gain [[improve-scaffold-before-weights]]. Write known task rules into the seed prompt, since an optimizer rarely invents one the seed does not state [[state-task-rules-in-the-seed]].
**Why:** A scaffold edit can be removed and scored on its own; a gain inside the weights cannot be measured that way [[ablation-ladder]].
**Changes when:** the work is reasoning rather than multi-step tasks. There a scaffold-only loop gave little, and the whole system scored below its base model [[scaffold-self-improvement-varies-by-task]] [[self-improving-agent-below-base-on-reasoning]]; whether weights help there, and when to switch, is not in the store. For coding agents, fine-tuning a smaller model on a few hundred trajectories from stronger models raised solve rates, per scaffold [[finetune-on-agent-trajectories]]; mixing trajectories from many datasets mostly, not always, gained [[mix-agent-training-data]] [[combined-env-datasets-mostly-gained]], and task quality limits the gain [[filtered-training-tasks-raised-resolve]]. In that branch, credit each call, not the episode [[credit-calls-not-episodes]].

## History
- 2026-11-23: extracted verbatim from themes/improving-the-harness.md section 2; ideas placed by the principles dry run (review/principles/)
- 2026-11-24: optimize-scaffold-and-weights-together placed here (new idea from web wave b183/b184)
