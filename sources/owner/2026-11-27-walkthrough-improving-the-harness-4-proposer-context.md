---
type: owner
date: 2026-11-27
decision: improving-the-harness/4
channel: guided walkthrough in chat, led by the reviewer (Codex), question asked inline; exact displayed question below (607 words; SHA-256 9d95fe0f9b2b9e54fc8b80940df16b1e2ff802bf03b08d5f9b0b10335f009e37)
atlas_event: none (to be recorded with the Improving the harness decisions and theme at theme closeout under sources/owner/2026-11-25-walkthrough-recording-authorization.md)
---
# Walkthrough, improving-the-harness/4: proposer context

## The question put to the owner (asked inline, exactly)
**Improving the harness — decision 4 of 8: what should the optimizer know about the task, the evaluation and the material it may change?**

Here, the optimizer is the agent or process proposing improvements. I recommend giving it enough legitimate context to improve the intended work, while protecting the information and controls that must remain independent.

- **Make the intended work and known requirements clear.** Provide the goal, relevant constraints, required behaviour and important tradeoffs in a form the optimizer can use. Existing specifications, project records, examples and accessible instructions may suffice; no separate seed prompt or repeated statement of every rule is mandatory. Do not rely on search to guess requirements we already know. An optimizer may discover missing information or propose a useful rule, but an inferred requirement is not automatically the owner's intent or an approved change to it.

- **Explain legitimate quality criteria without teaching exploitation.** The optimizer should understand what good work means. Relevant rubrics, performance targets, public tests, scoring weights or scoring code may be appropriate when authorized parts of the task or development process. A benchmark name or words such as “evaluation” and “score” are not automatically forbidden. If a score rewards something different from the intended outcome, identify the mismatch and use the authorized path to resolve it; do not silently replace the product goal with whatever earns points. Meeting a stated criterion can be a real improvement, but a higher rubric score alone does not establish better task performance.

- **Keep withheld information withheld.** Protect held-out cases and answers, confidential evaluation material and details whose disclosure would compromise the claimed independence or permitted access. Apply this through files, logs, retrieved memory, summaries and other agents, not just the initial prompt. Knowing how to exploit a checker does not authorize doing so. A favourable comparison cannot itself authorize disclosure or weaken a protected boundary. If information has already influenced the optimizer or candidate, account for that exposure and limit or repair the evaluation claim; do not call the resulting evidence independent by relabelling it.

- **Give useful, accurate feedback at the permitted level of detail.** Requirements, observed outcomes, relevant failures, traces and explanations can help the next proposal. An exact example or grader rationale may be useful when its disclosure is allowed; a generic message or filtered summary may be needed where details must stay protected. Choose the form for its usefulness, fidelity and boundaries, rather than requiring all raw output or suppressing every explanation. Preserve source, status and relevant omissions, distinguish a model's diagnosis from an established cause, and report when feedback is insufficient. Feedback remains evidence, not a permission grant.

- **Make the role and authority of each material clear where it matters.** Distinguish the text being optimized, task data, reference material, feedback and protected instructions or controls. Preserve their origin and scope when assembling context. Labels, separate fields or a map of components can help, but none is a universal format or proof that a boundary is enforced. A paragraph claiming authority must not acquire it merely through its label, placement or repetition. Use the existing external controls and admission paths for consequential changes.

I would replace the draft's insistence on putting rules in the seed, blanket exclusions of measurement vocabulary and information, and automatic disclosure exception after a comparison with these requirements, and repair the check. Assess whether the supplied context helps the intended work using proportionate evidence; no new context framework or compulsory comparison run is required. Later decisions address candidate acceptance and rollout. This approves a policy, not new data access, experiments, spending, deployment or changes to protected controls.

**Agree with these refinements?**

## The owner's answer, exactly
Yes

## Scope
Adoption in chat of Improving the harness decision 4 with the displayed refinements. Give the optimizer useful task requirements, legitimate quality criteria and accurate feedback at the permitted level of detail, preserving source, role and authority. Protect withheld information through every context path, account for exposure and preserve independent evaluation claims. No mandatory seed format, vocabulary blacklist, context framework or comparison run. Existing access, acceptance, instruction-admission and protected-control rules remain; later decisions remain pending. This authorizes policy and checker consistency work, not new data access, experiments, spending, deployment or protected-control changes. Atlas recording is batched at theme closeout. Existing direct choices are preserved; this is not direct agreement to each bundled idea.
