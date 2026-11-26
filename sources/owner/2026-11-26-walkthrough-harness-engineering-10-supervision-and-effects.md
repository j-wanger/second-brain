---
type: owner
date: 2026-11-26
decision: harness-engineering/10
channel: guided walkthrough in chat, led by the reviewer (Codex), question asked inline; relayed to the orchestrator by the reviewer (question file /tmp/second-brain-harness10-pending-question.md, as displayed)
atlas_event: none (to be recorded with the other Harness engineering decisions and the theme at theme closeout, under sources/owner/2026-11-25-walkthrough-recording-authorization.md)
---
# Walkthrough, harness-engineering/10: how we know the agent's controls and background work are actually functioning

## The question put to the owner (asked inline; as relayed by the reviewer, exactly)
**Harness engineering — decision 10 of 11: how do we know the agent’s controls and background work are actually functioning?**

I recommend making failures detectable, checking what the installed system actually does, and supervising work through its real completion or recovery.

In practice:

- Keep the agreed rule that failures must not be silent. Define when a check, health signal or progress result is expected, and make failures or missed required checks visible to the responsible supervisor. Distinguish healthy quiet operation, an intentionally inactive optional component, an unknown state and a failed component. No output is not proof of success; it is not automatically proof of failure either. Human notifications follow the messaging policy we just agreed, rather than turning every internal event into an interruption.
- Make stall detection able to run when the work it watches cannot. A monitor that depends on the same blocked loop is insufficient; account for failure of the monitoring and reporting path too. Required safety controls remain outside the agent and its workers. If a required guard cannot verify an action, block that action under the agreed failure rules; bounded recovery and safe independent work can continue. Advisory checks may remain nonblocking when designated as such, with failures reported honestly. Monitoring must not become an automatic bypass or an endless retry loop.
- Check both configuration and meaningful effects. Use code to catch malformed settings, missing components, incompatible interfaces and unexpected changes where it can. For consequential settings, verify relevant behavior in the actual supported runtime and version, including permitted and blocked cases for access controls. A valid file, installed hook, accepted request or reported setting alone does not prove the intended effect. Check relevant inheritance, wrappers and delivery paths; do not assume settings carry across models or hosts. Use proportionate checks, not a new behavioral experiment for every cosmetic setting or every run. When an effect cannot be observed, state the limit instead of claiming verification.
- Track the right work and processes. Use identities that distinguish the intended process or job from a reused identifier; a process number plus start time is one possible method. Account for descendants, shared handles and external operations when diagnosing a stall or cleaning up. Interpret markers according to their verified meaning, source and freshness: an old “started” marker does not prove current activity or completion. Code or model judgment may assess results under the checks already agreed; neither a marker nor the agent’s assertion substitutes for required acceptance.
- Manage background work and helpers deliberately. Before closing a session, account for relevant pending work: finish it, transfer responsibility, or cancel and recover it safely. Do not silently abandon work or report it complete because one turn ended. Keep resource use bounded across the work and its helpers, and clean up resources after cancellation or crashes within the permitted scope. Stop idle helpers when that meets the need; keeping or warming one can be justified by correctness, response time or total cost. A cleanup sweep or declared limit is not proof that a required cap is enforced, and cleanup must not terminate unrelated work.
- Verify failure handling as well as successful operation. Safely exercise representative missing, broken, stalled and restarted components, plus legitimate quiet operation and successful recovery. Check that detection reaches the responsible recipient and that the required block, recovery or escalation actually occurs. Recheck affected behavior after relevant configuration, runtime or model changes, using existing evidence where it remains applicable. Keep the tested version and coverage clear, including what remains untested; simulated checks do not by themselves establish live behavior. Judge missed failures, false alarms and operating cost together while preserving required controls.

I would replace the draft’s automatic “silence means failure,” universal per-setting behavior tests and mandatory idle shutdown with these requirements. This does not require a new monitoring platform or authorize disabling live safeguards.

**Agree with these refinements?**

## The owner's answer, exactly
Yes

## Scope
Adoption in chat of this decision only; harness-engineering/11 remains pending. The owner's earlier no-silent-failure rule (sources/owner/2026-11-19-cost-of-error-policy.md, answer 2) stays in force. This does not authorize disabling live safeguards. Not yet recorded in the Atlas (theme closeout).
