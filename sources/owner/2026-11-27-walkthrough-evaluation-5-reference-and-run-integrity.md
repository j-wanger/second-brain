---
type: owner
date: 2026-11-27
decision: evaluation/5
channel: guided walkthrough in chat, led by the reviewer (Codex), question asked inline; exact displayed question below (666 words; SHA-256 5e07a45b7270df3b67efc45b199fe1d038f8f0973444a637f8df33b3d0116857)
atlas_event: none (to be recorded with the Evaluation decisions and theme at theme closeout under sources/owner/2026-11-25-walkthrough-recording-authorization.md)
---
# Walkthrough, evaluation/5: reference answers, scoring and run integrity

## The question put to the owner (asked inline, exactly)
**Evaluation — decision 5 of 9: how do we know the reference answers, scoring tools and run records are trustworthy?**

I recommend checking the whole measurement process, in proportion to the claim and the consequences of getting it wrong:

- **Establish credible reference answers without treating them as infallible.** Use the task's requirements and relevant evidence to check what counts as correct. People, tools and models—including a system being compared—may suggest candidates; their output must not validate itself. Check for bias toward the sources that supplied the examples, and allow genuinely correct answers or findings missing from the reference set. Preserve uncertain labels and acceptable alternatives. For consequential or ambiguous human judgments, use suitable independent checks, such as people separately labelling an overlapping sample and resolving disagreements. Agreement alone does not prove correctness; no mandatory panel for every obvious answer.

- **Match the reference to the situation being tested.** For changing facts, establish the relevant time and retain enough evidence to check the answer—a snapshot, dated record or stable reference where suitable. A task about the current world must not fail a correct answer merely because its old answer key became stale. Planted facts, defects and controlled scenarios can help, but are optional: verify the intended condition and that the check detects the relevant behaviour. Matching a location or identifier alone does not prove understanding, and an undetectable or wrongly described planted defect is not a fair miss. Claims about real use need suitable real-use evidence.

- **Check that the measurement actually works.** Exercise the relevant grading, parsing, logging, replay and resource-counting paths with meaningful correct, incorrect and missing-result cases. Catch empty work getting credit, checks that never ran, lost or misassigned records, omitted child-agent work and double-counted costs where applicable. Legitimate refusal or no action can still be correct. Reuse reliable existing checks and reassess changes that could invalidate them. No requirement to run every conceivable invariant or a full replay at every scoring, and no new monitoring platform by default.

- **Keep an honest account of the attempts.** For a planned comparison or acceptance claim, establish the relevant cases, measures, treatment of failures, exclusions and stopping rules before inspecting the results; a documented adaptive plan can be valid. Exploratory and retrospective analysis remain useful when identified as such. Keep successful, failed, unfinished, skipped and retried attempts visible, with reasons and costs where relevant. Do not silently replace an inconvenient failure with a lucky retry or hide exclusions in the denominator. Separate missing measurement from observed bad work, and outcome from cause: infrastructure, agent actions, both or an unknown cause may explain failure. Environment problems can still count against a product expected to handle them.

- **Make comparisons traceable and fair.** Record the relevant effective model, harness, prompts, tools, data, limits and scoring conditions, using existing records where sufficient. Distinguish a requested setting from what was observed, and mark what is unknown. Comparing different models or harness versions is legitimate; hold other relevant conditions comparable or qualify the conclusion. Use common scoring, establish that different scoring is comparable, or keep results separate. A second judge or sampled human review can help when it resolves meaningful uncertainty; neither is compulsory for every headline gain, and agreement between judges is not proof of truth.

- **Correct errors without rewriting history.** Retain the evidence needed to explain and check a result under the agreed access and retention rules. Record material changes to answers, scoring or analysis, and apply corrections fairly to affected comparisons. Rescoring stored outputs may suffice; distinguish it from new agent runs, and check replay fidelity where replay is used. Answers may legitimately be established after an event, and new valid alternatives may be discovered after scoring. Disclose that timing and validate the correction instead of freezing a known mistake or quietly changing the result.

I would replace the draft's blanket advance-registration, prewritten-answer, same-version and second-judge requirements with these safeguards, and repair the check accordingly. Existing authorization and protected controls remain unchanged.

**Agree with these refinements?**

## The owner's answer, exactly
Yes

## Scope
Adoption in chat of Evaluation decision 5 with the displayed refinements. Evaluation decisions 1 through 4 remain approved; later decisions remain pending. Existing authority, acceptance requirements and protected limits remain. This authorizes policy and checker consistency work, not new runtime experiments, broader access or protected-control changes. Atlas recording is batched at theme closeout. Existing direct choices are preserved; this is not a direct agreement to each bundled idea.
