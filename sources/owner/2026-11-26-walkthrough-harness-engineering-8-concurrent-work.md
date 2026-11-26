---
type: owner
date: 2026-11-26
decision: harness-engineering/8
channel: guided walkthrough in chat, led by the reviewer (Codex), question asked inline; relayed to the orchestrator by the reviewer (question file /tmp/second-brain-harness8-pending-question.md, as displayed)
atlas_event: none (to be recorded with the other Harness engineering decisions and the theme at theme closeout, under sources/owner/2026-11-25-walkthrough-recording-authorization.md)
---
# Walkthrough, harness-engineering/8: how agents work at the same time without losing or invalidating one another's work

## The question put to the owner (asked inline; as relayed by the reviewer, exactly)
**Harness engineering — decision 8 of 11: how should agents work at the same time without losing or invalidating one another’s work?**

I recommend coordinating the resources and dependencies they actually share, with clear ownership and checks on the combined result.

In practice:

- Choose isolation that fits the work. Separate working copies are useful for independent code changes, but are not mandatory for every agent; a shared workspace can work when changes are reliably coordinated. Check what remains shared, such as databases, temporary files, repository state, caches and external services. A separate branch or folder does not isolate all of these. Copy only permitted material, and serialize work when adequate coordination is unavailable.
- Track relevant dependencies and versions, including what each agent read. Two agents can edit different files yet make incompatible assumptions about an interface or shared data. Recheck affected assumptions and results when those inputs change. Reading alone does not modify the work, but a reader may still need a consistent or current view. Check the actual combined version against the intended destination and requirements; two individually passing branches or a clean text merge do not establish that it works. A later change must not inherit a stale pass.
- Bound parallel work by what the whole workflow can support, including review, integration, computing resources and service limits. Use reasonable defaults and proportionate measurements of useful completed work, quality, delay and total cost; a bottleneck is a reason to adjust, not proof of one universal formula. Queue or refuse excess work, counting active and reserved work and further delegation in the units that matter. Adjusting within existing authority is allowed; changes to protected limits still require the separate authorized path.
- Make ownership and recovery clear when an agent pauses, disappears or returns late. Expiring claims are one option, not a required service. Expiry or a missed heartbeat does not prove the old worker stopped. Where exclusive ownership is needed, reassignment must prevent the old worker from overwriting newer work, including at the point of writing. Reconcile uncertain external actions before repeating them. Loss of a coordinator may require a bounded pause and recovery; it need not force a fully distributed design.
- Give collaborators a usable, current view of relevant responsibilities, interfaces, dependencies, progress, results and blockers. Existing task records, shared artifacts or timely messages may suffice; no mandatory roster file, full conversation copy or visibility into everyone’s private data. Keep source and status clear: another agent’s output is information to check, not new authority or proof. Sharing work must preserve the access, admission and independent checks we already agreed.
- Decide whether to save generated files in version control according to reproducibility, review, deployment and recovery needs. Generated documentation or reports may legitimately be committed; other views may be rebuilt when needed. Coordinate updates and check that outputs match the relevant inputs and tool versions. Whether the consuming tool is our own or someone else’s is not the deciding rule. Neither approach should silently lose records or make required results unavailable.
- Judge collaboration by useful, checked contributions and the integrated outcome. Repetition is not independent evidence or additional progress by itself; a useful summary or synthesis can still add value. No new reward system or orchestration platform is required.

I would replace the draft’s mandatory separate working copies, blanket generated-file rules and mandatory expiring leases with these requirements. The check should cover successful isolated and coordinated shared-workspace paths, stale reads and writes, late workers, exceeded limits, interruptions and incompatible combined results. This policy does not authorize deleting existing records or changing permissions.

**Agree with these refinements?**

## The owner's answer, exactly
Agreed

## Scope
Adoption in chat of this decision only; the later Harness engineering decisions remain pending. This policy authorizes no deletion of existing records and no permission change. Not yet recorded in the Atlas (theme closeout).
