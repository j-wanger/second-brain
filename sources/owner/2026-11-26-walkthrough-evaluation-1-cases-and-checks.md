---
type: owner
date: 2026-11-26
decision: evaluation/1
channel: guided walkthrough in chat, led by the reviewer (Codex), question asked inline; exact displayed question below (569 words; SHA-256 abe7011db010953f1f87125dcc8eb922aacd7ddabb82d13fd3765faa4da41d01)
atlas_event: none (to be recorded with the Evaluation decisions and theme at theme closeout under sources/owner/2026-11-25-walkthrough-recording-authorization.md)
---
# Walkthrough, evaluation/1: where evaluation tasks and checks come from

## The question put to the owner (asked inline, exactly)
**Evaluation — decision 1 of 9: where should evaluation tasks and checks come from?**

I recommend starting with what the product needs to do and what we need to learn, then using real work to make the evaluation more representative:

- **Use requirements and relevant experience together.** Draw cases from the product's intended uses, agreed constraints, existing project tests, real successes and failures, user feedback and credible external examples. Important risks and new capabilities can justify tests before a production failure occurs. A new project need not wait for a hundred recorded runs or a formal failure taxonomy before it can be evaluated. Record where cases came from and which claim or requirement they test; external benchmarks are useful only within their relevant scope.

- **Read failures before turning them into rules.** Inspect enough of the actual record to establish what went wrong, what was expected and what remains uncertain. Distinguish real incidents from planted faults, synthetic examples and another agent's unconfirmed report. Group recurring patterns when that helps prioritize work, considering severity and exposure as well as frequency. Fix a clear bug when authorized; retain a useful regression check even after the bug is fixed. No fixed sample count, separate evaluator for every category or new tracking system is required.

- **Treat diagnosis as an evidence-based explanation.** The first mistake, the first visible symptom and the point beyond recovery can differ; a run may have several contributing causes. Cite the supporting events, retain recovered mistakes or near misses when useful, and allow an unknown or disputed cause. Model labels and human judgments need appropriate reliability checks before consequential reliance. A controlled replay or comparison may strengthen a causal claim where practical, but one changed outcome does not settle it when conditions or randomness also changed. No mandatory single-cause label, fixed taxonomy or replay engine.

- **Separate finding information, receiving it, using it and benefiting from it.** When information matters to the task, check the relevant stages rather than blaming every failure on retrieval. A file-open event may deliver only part of a file; information may also arrive directly in the prompt. A citation, copied identifier or activation message is a useful clue, not proof that the agent used the information correctly. Judge the resulting work too: remembered advice can be wrong, and following it can cause harm. Use existing records where adequate, and report when the evidence cannot distinguish the stages.

- **Keep useful cases and add realistic variations.** Turn confirmed failures into repeatable cases where feasible, with an expected outcome grounded in the requirements. Include representative successes, legitimate alternatives and cases that must not trigger a restriction. Keep uncertain observations as candidates rather than treating them as established failures. Synthetic cases can explore meaningful dimensions, boundaries and combinations that real records do not cover; check their realism and expected outcomes. A model can help draft them, but no mandatory two-step generation process or particular format is needed. Replaying familiar cases establishes regression protection; broader claims need suitable independent evidence.

Capture, drafting and ordinary maintenance can proceed within existing authority, access and retention rules. Replays and generated checks keep the agreed action boundaries and acceptance requirements. This does not require your approval for every case or permit test material to grant new permissions.

I would replace the draft's failure-only starting point, compulsory taxonomy and synthetic-input recipe with these requirements, and repair its check accordingly.

**Agree with these refinements?**

## The owner's answer, exactly
Yes

## Scope
Adoption in chat of Evaluation decision 1 with the displayed refinements. Existing authority, access, retention, action boundaries and acceptance requirements remain. Other Evaluation decisions remain pending. This is policy and checker consistency work, not authorization for new runtime experiments or protected-control changes. Atlas recording is batched at theme closeout.
