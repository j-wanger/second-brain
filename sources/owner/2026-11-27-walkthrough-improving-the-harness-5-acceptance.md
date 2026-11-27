---
type: owner
date: 2026-11-27
decision: improving-the-harness/5
channel: guided walkthrough in chat, led by the reviewer (Codex), question asked inline; exact displayed question below (679 words; SHA-256 d24a475f7fa2cbd7ce9fb6d9c0e2af942f389849339e9e7a11475ebaaf0edb44)
atlas_event: none (to be recorded with the Improving the harness decisions and theme at theme closeout under sources/owner/2026-11-25-walkthrough-recording-authorization.md)
---
# Walkthrough, improving-the-harness/5: evidence for accepting a change

## The question put to the owner (asked inline, exactly)
**Improving the harness — decision 5 of 8: what evidence should let a proposed change be accepted?**

I recommend accepting a change when proportionate, trustworthy evidence supports its intended benefit and required behaviour, while keeping acceptance separate from permission to activate it.

- **Judge the change against the intended outcome.** Establish what it should improve, what must remain true and which tradeoffs are allowed. Quality, reliability, cost, response time or maintainability may justify a change; a higher benchmark score is not the only valid benefit. Use relevant baselines and feasible alternatives. A demonstrated defect and its corrected behaviour can justify a narrow fix without proving a general performance gain. Existing evidence may suffice when it still applies to the exact version and use being accepted.

- **Make the evidence fit the system and claim.** Check the relevant model, prompts, memory, tools, settings, hooks and interactions of the intended configuration. Safe tests or a suitable evaluation environment can establish this without running consequential actions in production. Other models, simulations, saved outputs and judges can help where valid, but do not assume they predict the changed agent's behaviour. Changing what the agent would do may require new runs; replaying old outputs cannot supply missing counterfactual actions. Check important transfer assumptions and recheck when relevant conditions change.

- **Preserve independent acceptance and honest evaluation claims.** Development feedback may guide proposals; the required independent acceptance check remains. Account for information that influenced the optimizer, candidate or selection, including repeated looks and comparisons across many candidates. A set hidden from the proposer can still be used repeatedly to select winners, so it is not automatically independent confirmation. Use suitable withheld evidence or methods that account for selection where the claim needs them. Known cases remain useful for checking a specific repair or regression; no rule demands unseen tasks for every exact check. Disclose exposure and limitations rather than relabelling evidence.

- **Handle uncertainty without making one statistical gate compulsory.** Use repeats, paired comparisons, intervals or other checks when needed for the decision. One favourable stochastic run does not by itself establish a reliable gain; failure to detect a difference does not establish equivalence. Statistical significance alone does not establish usefulness, and uncertainty is not proof that a concrete defect is harmless. Set meaningful tolerances from requirements and consequences; no fixed run count, requirement that every pair win, or confidence interval excluding zero applies to every change. Missing or inconclusive evidence stays explicit and cannot be called a pass for a required check.

- **Check what the change could break.** Cover affected behaviour, relevant earlier capabilities, important rare cases and interactions, including the final combination of separately tested edits. Track repairs, relapses and new regressions where useful; an average gain cannot erase a mandatory failure. Choose coverage and frequency by reach and consequences rather than rerunning every historical task set after every step. Compare against an appropriate stable baseline when successive apparently harmless changes could accumulate. A flat curve does not prove convergence, but stopping for cost or lack of useful progress remains valid.

- **Separate exploration from final acceptance.** A promising parent, dense proxy score, cheaper screening result or improvement on one objective may justify further investigation without meeting the final requirements. Screening can miss valuable candidates: assess relevant misses through permitted sampling, audits or other adequate evidence, and report unexamined outcomes honestly. No fixed random share or permission to execute unsafe rejected candidates is implied. Search methods and performance gates should earn their cost, including rejecting useful work; changing them cannot weaken protected controls or bypass required acceptance.

Keep the instruction-deletion rule already agreed: activating a cut to ordinary instruction text needs approval from an authorized person, with existing valid approval counting, or the required behaviour checks covering hard tasks and a weaker model, alongside applicable acceptance. Protected controls retain their separate authorized path; scores, intact rule wording and apparent redundancy cannot authorize weakening them. This replaces the draft's universal shipping-run, unseen-task, statistical-gain and every-earlier-set requirements and repairs its check. It authorizes no experiment, spending, deployment or protected-control change.

**Agree with these refinements?**

## The owner's answer, exactly
Agreed

## Scope
Adoption in chat of Improving the harness decision 5 with the displayed refinements. Acceptance uses proportionate trustworthy evidence for intended benefits and required behaviour, relevant configuration and transfer, independent checks, honest exposure/selection/uncertainty accounting, affected regressions and interactions. Search retention and screening remain distinct from final acceptance and activation. No universal shipping run, unseen task, statistical-gain threshold, fixed random share or every-earlier-set rerun. Existing ordinary-instruction-cut approval or hard-task/weaker-model checks and applicable acceptance remain; existing valid approval counts. Protected controls retain their separate authorized path. This authorizes policy/checker consistency work, not experiments, spending, deployment or protected-control changes. Later decisions remain pending. Atlas recording stays batched at theme closeout. Existing direct choices are preserved; this is not direct agreement to each bundled idea.
