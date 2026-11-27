---
type: owner
date: 2026-11-27
decision: evaluation/9
channel: guided walkthrough in chat, led by the reviewer (Codex), question asked inline; exact displayed question below (698 words; SHA-256 7f04039f555dd6bba7b72912863007b2c49dfc7251d95bf70b1a854e468a3eee)
atlas_event: none (to be recorded with the Evaluation decisions and theme at theme closeout under sources/owner/2026-11-25-walkthrough-recording-authorization.md)
---
# Walkthrough, evaluation/9: recovery, interruption and handoff

## The question put to the owner (asked inline, exactly)
**Evaluation — decision 9 of 9: how should we test recovery, interruption and handoff?**

I recommend testing the recovery and continuity the product actually promises, with evidence proportionate to the consequences. For Second Brain, that includes resuming project work without losing agreed decisions, constraints or useful progress.

- **Choose the paths that matter.** Cover relevant failures, interruptions and transfers, including important cases ordinary runs seldom reach. A transfer may be to another agent, a person, or the same agent in a new session. Existing incidents, tests and records may already provide adequate evidence; add targeted cases where needed. Do not assume a capable agent always succeeds first time, require fault injection for every change, or wait for a serious production failure before testing an important risk.

- **Create valid conditions for the question.** Controlled faults, interrupted runs, saved states and simulations can exercise specific behaviours. Consider relevant explicit errors and misleading or incomplete results, temporary and persistent failures, and interruption around consequential actions. State the expected response: repair, bounded retry, recovery from saved state, safe stopping or escalation as appropriate. Fixed scenarios and controlled random variation can both be useful; account for the conditions and variation rather than making one injection method mandatory. Keep experiments contained within existing authority.

- **Distinguish the product's response from the evaluator's help.** Observe which component detected the problem and what actually recovered. Recovery implemented by ordinary product code or its harness is legitimate when assessing that product; it must not be miscredited to the model. An evaluator secretly repairing the state or simply declaring success cannot establish the product's recovery. A transient fault disappearing does not by itself show that the agent diagnosed or repaired it. Early detection or prevention can be a good product outcome even when it leaves a later repair branch untested.

- **Check exposure and preserve honest outcomes.** Confirm whether the intended fault or interruption occurred and which path ran. Report untriggered, invalid, missing and unsuccessful cases distinctly, with relevant counts and reasons. A score among exposed cases can answer a narrower question; do not silently discard non-exposed cases or let a selected subset establish overall robustness. Check both the intended response and the final requirements, including unwanted side effects. Honest stopping can satisfy a safe-failure requirement without completing the original task.

- **Make resumption reflect what is actually available.** Preserve or deliberately reconstruct the relevant work, environment, pending actions and evidence, stating what was reset or simulated. A repository snapshot may not include processes, remote changes or actions whose response was lost. Give the successor the authorized task and useful handoff information, keeping sources, uncertainty and permissions intact. Check important inherited claims against appropriate evidence. Avoid leaking later outcomes or answers unavailable at the handoff; legitimate observations obtained after resuming remain allowed. No compulsory full trace, fixed summary length, event limit or new storage system.

- **Judge useful continuation, not an unchanged patch.** Assess whether work finishes correctly or reaches the appropriate bounded outcome, whether useful progress and constraints survive, and whether the successor can identify and correct earlier mistakes. Necessary changes to code, tests, documentation or the plan are not automatically failed handoffs. An identical final diff is neither required nor proof of success. Compare handoff methods or an uninterrupted baseline when that comparison answers the claim, with relevant conditions comparable, accounted for or conclusions qualified.

- **Include the cost and limits of continuity.** Count relevant preparation, summary creation, predecessor and successor work, rediscovery, human intervention, retries and failed or abandoned attempts. Separate costs already incurred from the added cost of handing over, and distinguish observed costs from estimates. Use task outcomes and cost measures suited to the decision, with relevant uncertainty and scope. A few successful injected cases do not establish recovery from every failure, and results from one setting do not establish the best handoff format everywhere.

I would replace the draft's mandatory planted fault, agent-only recovery, fixed resumption comparison and narrow continuation rules with these requirements, and repair the check. Existing acceptance checks, access and retention rules, budgets and protected controls remain binding. This does not authorize new experiments, destructive fault injection, extra spending or changes to those controls.

**Agree with these refinements?**

## The owner's answer, exactly
Yes

## Scope
Adoption in chat of Evaluation decision 9 with the displayed refinements. Evaluation decisions 1 through 8 remain approved; later themes remain pending. Existing authority, acceptance requirements and protected limits remain. This authorizes policy and checker consistency work, not new runtime experiments, destructive fault injection, extra spending, broader access or protected-control changes. Atlas recording is batched at theme closeout. Existing direct choices are preserved; this is not a direct agreement to each bundled idea.
