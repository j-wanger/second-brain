---
type: owner
date: 2026-11-27
decision: evaluation/7
channel: guided walkthrough in chat, led by the reviewer (Codex), question asked inline; exact displayed question below (716 words; SHA-256 c130875a5307e3965294814b43f322a242d8b227c0ff952b455729114dcac16a)
atlas_event: none (to be recorded with the Evaluation decisions and theme at theme closeout under sources/owner/2026-11-25-walkthrough-recording-authorization.md)
---
# Walkthrough, evaluation/7: attribution and full relevant cost

## The question put to the owner (asked inline, exactly)
**Evaluation — decision 7 of 9: how do we tell what a change improved, what caused it, and whether it was worth the cost?**

I recommend matching the comparison to the claim we want to make:

- **Separate the whole change from its individual parts.** A comparison may show that a new workflow performs better without establishing which ingredient helped. Say whether we are judging the complete product, a component, a particular mechanism or a specific fix. Check the intended outcomes and requirements, including regressions and harms. A demonstrated defect and its corrected behaviour can justify a narrow fix; that does not automatically establish a general performance gain.

- **Use a fair, informative comparison.** Choose a relevant baseline and feasible alternatives, including simpler approaches where useful. Keep other material conditions comparable, account for differences or qualify the conclusion. The task, information, model, prompts, tools, resources and scoring can matter; some of them may be exactly what we intend to change. Check what was actually available and used. A dormant feature tells us little about its triggered behaviour, but non-use can still be a legitimate product result. Do not silently discard those cases or give a baseline an unnecessarily broken setup.

- **Investigate individual contributions when that knowledge matters.** Adding or removing one part, comparing combinations, or using suitable controls can help distinguish explanations. A part's value can depend on the other parts: removing a prerequisite or changing an answer format may test something different from the mechanism we meant to study. Check important interactions where justified, without requiring a full experiment over every combination or a component-by-component ladder for every change. If several things changed together, credit the package unless the evidence supports a more specific explanation.

- **Make state and replay fit the question.** Verified snapshots and separate copies can give independent comparisons a fair starting point or isolate a downstream stage. Other tests need the real sequence, including earlier mistakes, recovery and intended learning across sessions. Check relevant shared files, caches, processes and external services; copying files alone does not prove isolation. Rescoring saved outputs can test scoring changes, while evaluating a changed agent's behaviour may require new runs. State what was preserved, reset, replayed or simulated, using existing records where sufficient.

- **Treat live changes and replay differences carefully.** Consider relevant changes in task mix, users, environment, timing and measurement, as well as ordinary variation. Comparable time windows, fixed cohorts, concurrent controls or other suitable designs can help; matching one factor does not remove every competing explanation. A noisy unchanged control does not automatically clear a candidate, and a changed environment can still reveal a real product failure. Keep observed outcomes separate from uncertain causes. We may contain or fix a demonstrated problem within existing authority without first resolving every attribution question.

- **Compare benefits with the full relevant cost.** Show quality and required constraints beside the costs that matter: money, elapsed time, human planning and review, retries, failed or abandoned work, preparation and maintenance where relevant. Keep measured costs, estimates, missing costs and pricing assumptions distinct. Equal resource limits can help test efficiency, but equal actual spending is not required for every comparison; more spending can buy a worthwhile benefit. A faster component does not establish a faster complete workflow, and fewer tokens do not automatically mean a smaller bill. Include important downstream effects and realistic reuse assumptions for upfront work. Use the measures that answer the decision, without making one cost-per-success ratio or a new profiling system compulsory.

- **Locate causes and fixes without forcing a taxonomy.** Distinguish where failure appeared, what contributed to it, which control was missing or ineffective, and where a fix belongs. Several layers may contribute, and the cause may remain unknown. The boundary between one run and coordination across runs can help organize evidence; it does not by itself prove causation or require a new orchestration layer. Keep records that serve future work, human review or recovery, even if no later agent has read them yet.

I would replace the draft's mandatory component ladder, common snapshot, equal budgets and fixed before-and-after protocol with these requirements, and repair the check accordingly. Existing acceptance checks, access limits, budgets and protected controls remain binding; this does not authorize new experiments or changes to those controls.

**Agree with these refinements?**

## The owner's answer, exactly
Yes

## Scope
Adoption in chat of Evaluation decision 7 with the displayed refinements. Evaluation decisions 1 through 6 remain approved; later decisions remain pending. Existing authority, acceptance requirements and protected limits remain. This authorizes policy and checker consistency work, not new runtime experiments, extra spending, broader access or protected-control changes. Atlas recording is batched at theme closeout. Existing direct choices are preserved; this is not a direct agreement to each bundled idea.
