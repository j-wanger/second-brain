---
type: owner-decision
id: 2026-11-19-production-loop
date: 2026-11-19
---
# Owner decision: closing the production loop

Context: the theme map lists "user-level success and the production loop" as covered by no idea. Nearest ideas: measure-oversight-in-deployment, stage-harness-change-live, agent-reports-its-own-failures; learn-from-what-users-do-next was held in the promotion pass. The assistant asked how real use turns into the next changes. Builds on the owner's cost-of-error policy (2026-11-19-cost-of-error-policy) and choosing-the-work decision (2026-11-19-choosing-the-work).

## The questions and the owner's answers (answers verbatim from the question form)
1. Which signals count as a failure that feeds back. Options: rework; escaped defects; Atlas rejections (a rejected sign-off or reworded statement); an agent's action contradicting a signed idea.
   Answer: "Rework, Escaped defects, Agent ignores a signed idea" (not chosen: Atlas rejections)
2. Capture and escalation. Proposed: captured automatically only (Atlas db, git reverts, the owner's corrections in sessions), since a signal that depends on someone remembering to tag it fails silently; one occurrence becomes a project note; a second independent occurrence earns a trial, ranked by cost level x uncertainty, with level A failures first.
   Answer: "As proposed (Recommended)"
3. Process changes and reporting. Proposed: level B changes to the brain's own process (verifier briefs, lens wording, lint rules) run in shadow for one batch, both ways, before switching; level C changes go straight live; the owner hears about anomalies when they happen, plus a short weekly digest.
   Answer: "As proposed (Recommended)"
4. (Closes the open point in 2026-11-19-choosing-the-work.) With no reserved work and understanding not a success measure, is the second brain itself the owner's learning channel, separate from the work?
   Answer: "Yes, the brain is it" (option text: "You learn by reading the store and its readings; the work policy need not protect understanding.")

## What follows
- Failure signals: rework, escaped defects, and an agent's action contradicting a signed idea.
- Capture is automatic only.
- One occurrence is a project note; a second independent occurrence earns a trial, ranked by cost level x uncertainty, level A first.
- Level B process changes run one batch in shadow, both ways, before switching; level C goes live directly.
- The owner is told of anomalies as they happen, plus a short weekly digest.
- The second brain is the owner's learning channel; the work policy need not protect his understanding.

## Not yet built (noted by the assistant, not decided by the owner)
None of the capture exists yet: no automatic record of rework, escaped defects or contradicted signed ideas; detecting a contradicted signed idea needs a check per project. Until it exists, the loop itself is a silent failure under no-silent-failure.
