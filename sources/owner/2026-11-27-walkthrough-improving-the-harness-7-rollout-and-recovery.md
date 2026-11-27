---
type: owner
date: 2026-11-27
decision: improving-the-harness/7
channel: guided walkthrough in chat, led by the reviewer (Codex), question asked inline; exact displayed question below (696 words; SHA-256 aa2da7d5d91d56f0e529df393a311980d2f622d7f5c53d0e511b3492c491647c)
atlas_event: none (to be recorded with the Improving the harness decisions and theme at theme closeout under sources/owner/2026-11-25-walkthrough-recording-authorization.md)
---
# Walkthrough, improving-the-harness/7: rollout, actual activation and recovery

## The question put to the owner (asked inline, exactly)
**Improving the harness — decision 7 of 8: how should an accepted change be put into use, checked and recovered from?**

I recommend a proportionate transition from accepted candidate to actual use, with the right authority, evidence that it is working and a practical response if it goes wrong.

- **Activate the exact admitted change through the authorized path.** Passing an evaluation does not itself grant permission to deploy. Use the agreed independent acceptance and instruction-admission process for ordinary improvements; protected controls keep their separate authorized path. Irreversible actions retain their external gate or ban, with existing authorization counting while it still covers the action, target and scope. A shadow run, canary or rollback does not create additional authority. Check relevant dependencies, settings and state compatibility, not just the edited file.

- **Choose the simplest rollout that adequately manages the consequences.** Direct activation, offline checks, replay, shadow observation, limited live exposure and gradual expansion are possible approaches, not a mandatory sequence. Compounding changes retain their independent check; this does not mean every such change must spend one batch in shadow. Reversible changes may go directly into use with appropriate outcome checks when evidence and consequences justify it. Use added stages where they resolve a meaningful uncertainty or limit exposure, accounting for their delay and operating cost. Existing adequate evidence can count; no universal traffic minimum or A/B test is required.

- **Be clear about what a trial actually does and proves.** A shadow run observes or computes alternatives while the current system acts; enforce its permitted side effects outside the model, including shared writes and outgoing messages. A limited live trial still acts on real users or state and needs the corresponding authority and controls. Avoid duplicate consequential actions when old and new paths run together. In an interactive workflow, later observations may depend on earlier actions, so replaying the incumbent's history does not establish how the candidate's different conversation would unfold. Use suitable simulations, isolated tests or authorized live trials where needed, and keep their limits visible.

- **Decide whether to continue or expand using evidence relevant to the risks.** Check intended benefits, required behaviour, operational failures and important side effects. Numbers, concrete incidents and credible qualitative feedback can all matter; user liking or an average gain cannot erase a mandatory failure. Choose comparisons, observation periods and coverage for the claim, including delayed or cumulative effects where relevant. Offline success or a quiet pilot is not a guarantee of broader performance. Required checks must pass; elapsed time, missing observations or insufficient exposure do not count as evidence that they did. Reuse existing monitoring where it meets the need.

- **Prepare a usable stop and recovery response.** Identify how to contain a problem and, where applicable, disable the change, restore an admitted version, recover state or repair its effects. Set practical triggers and responsibility, using numerical thresholds or other clear evidence as appropriate; automatic rollback is not compulsory for every edit. Restoring code may not undo messages, migrations or memory writes, and recovery must not restore revoked permissions or bypass current controls. Check the recovery path proportionately. Act promptly on credible serious failures; do not require a shadow fallback or fixed waiting period before a necessary stop. Preserve relevant evidence and report what remains unresolved.

- **Verify what is actually running.** A changed file or successful deployment command does not establish that a resumed session, worker or cached prompt loaded the change. Check adoption where it matters, and use a supported update, safe handoff or restart when needed. Publishing a newer candidate does not automatically supersede an admitted version. If a session's version is no longer permitted for the affected work, stop or constrain that work until it is brought current; harmless version differences need not restart every session. A note claiming to override instructions cannot bypass admission or instruction priority.

I would replace the draft's mandatory shadow batch, universal rollback metric and automatic stop on any newer instructions with this policy, and repair its check and supporting material. This does not authorize a deployment, live experiment, extra spending or change to protected controls. Retirement of an aid is the next decision.

**Agree with these refinements?**

## The owner's answer, exactly
Yes

## Scope
Adoption in chat of Improving the harness decision 7 with the displayed refinements. Activate the exact admitted change through existing authority and independent acceptance, retaining the separate protected-control path and applicable irreversible-action gates or bans; existing valid authorization counts. Choose the simplest adequate rollout by consequences and evidence, with no mandatory shadow batch, traffic minimum or A/B test. Trials retain side-effect boundaries and honest limits on interactive counterfactuals. Continue or expand on relevant benefits, required behaviour, risks and adequate evidence. Prepare proportionate stop and recovery responses, respecting current controls and irreversible effects; no universal numeric rollback or shadow-first delay. Verify actual loaded versions where needed; newer publication is not automatic admission or supersession, harmless differences need not restart every session, and instruction-update notes cannot bypass admission or priority. This replaces the older mandatory level-B shadow batch, universal rollback metric and automatic stop on any newer instructions. It authorizes policy/checker consistency work, not deployment, live experimentation, spending or protected-control changes. Retirement remains pending. Atlas recording stays batched at theme closeout; existing direct choices are preserved, with no direct agreement to each bundled idea inferred.
