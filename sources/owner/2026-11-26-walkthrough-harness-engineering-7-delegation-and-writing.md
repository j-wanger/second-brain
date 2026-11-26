---
type: owner
date: 2026-11-26
decision: harness-engineering/7
channel: guided walkthrough in chat, led by the reviewer (Codex), question asked inline; relayed to the orchestrator by the reviewer (question file /tmp/second-brain-harness7-pending-question.md, as displayed)
atlas_event: none (to be recorded with the other Harness engineering decisions and the theme at theme closeout, under sources/owner/2026-11-25-walkthrough-recording-authorization.md)
---
# Walkthrough, harness-engineering/7: when to delegate to other agents, and who may change the work

## The question put to the owner (asked inline; as relayed by the reviewer, exactly)
**Harness engineering — decision 7 of 11: when should we delegate to other agents, and who may change the work?**

I recommend delegating when another agent has a clear contribution worth its coordination cost, while keeping ownership, authority and acceptance clear.

In practice:

- Give each delegated task a concrete purpose: for example, gathering relevant evidence, investigating a different hypothesis, implementing a separable part, producing an alternative candidate or providing required independent review. Prefer a simpler arrangement when it meets the need. Neither a small task nor a large one automatically determines the agent count; more agents and elaborate role names do not establish benefit. Use existing evidence or proportionate trials rather than requiring a benchmark before every delegation. Required independent checks remain required.
- Give the worker the context it needs: the objective, relevant decisions and constraints, inputs or accessible references, expected result, dependencies and its allowed actions. An existing specification or task record can provide this; no new form or full conversation copy is mandatory. Shared dependencies can be coordinated rather than pretending every task is independent. If needed context or authority is missing, surface that gap instead of inventing it.
- Make responsibility for changes explicit. A useful default is one active writer for each shared part, with other agents researching, reviewing or preparing separate candidates. Different agents may own different parts; ownership can transfer through a clear handoff. Concurrent changes to the same part need a suitable coordination and integration mechanism that prevents unintended overwrites and stale work being accepted. File boundaries, a lock file or a clean text merge alone do not prove the combined result is correct. If coordination cannot support the work reliably, serialize it.
- Separate reviewing from applying changes where independence is required. A reviewer may produce findings or a proposed patch in its own permitted area. If it takes over fixing the shared work, make that role change explicit and preserve the required independent check of the revised result. Being the only writer does not make work accepted, and a worker’s “done” message does not prove it passed its checks.
- Scope every worker to the task and the asking person’s permitted data and actions. Delegation cannot widen authority, bypass an approval or move a protected change into another agent. Keep the shared budget and stop controls effective across workers and further delegation, and handle interruption, retries and unknown outcomes under the recovery rules we agreed. Do not launch more work than can be supervised, checked and integrated within those limits.
- Check the returned work and the combined result, preserving relevant evidence, source versions, blockers, uncertainty and incomplete coverage. Use concise results where they suffice, with a usable path to inspect supporting records; do not silently lose important details or treat a worker’s assertion as verified fact or permission. Several agents agreeing is not automatically independent evidence. Shared models, prompts, context or tests can produce shared mistakes; different models or role prompts do not guarantee independence either. Judge added reviewers by what they catch and miss, including false alarms and total cost.

I would replace the draft’s fixed list of acceptable delegation types, blanket single-writer rule and blanket rejection of default delegation on small tasks with these requirements. The check should cover useful single-agent and delegated paths, explicit handoffs, conflicting or stale changes, misleading completion reports and correlated review failures. The later decisions can address coordination and handoff mechanisms in more detail; this does not require a new orchestration service or a separate working copy for every agent.

**Agree with these refinements?**

## The owner's answer, exactly
Yes

## Scope
Adoption in chat of this decision only; the later Harness engineering decisions remain pending. Delegation grants no authority beyond the asking person's. Not yet recorded in the Atlas (theme closeout).
