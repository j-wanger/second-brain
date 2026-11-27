---
type: owner
date: 2026-11-26
decision: verification/10
channel: guided walkthrough in chat, led by the reviewer (Codex), question asked inline; relayed to the orchestrator by the reviewer (question file /tmp/second-brain-verification10-pending-question.md, as displayed; 659 words, SHA-256 ce6acd8b862126fcd7f14f5d08dd761aee3515b35cb182402c1d72a66b6669a5)
atlas_event: none (to be recorded with the other verification decisions and the theme at theme closeout, under sources/owner/2026-11-25-walkthrough-recording-authorization.md)
---
# Walkthrough, verification/10: how tests stay reliable and help find the cause of failures

## The question put to the owner (asked inline; as relayed by the reviewer, exactly)
**Verification — decision 10 of 11: how should tests stay reliable and help us find the cause of failures?**

I recommend keeping tests understandable, sufficiently isolated and representative of the behaviour we promise:

• **Control the state a test depends on.** Each test or deliberate multi-step scenario should establish its relevant starting conditions and relationships. Reuse fixtures, snapshots and helpers when their contents and dependencies are known and changes cannot unexpectedly affect other tests. Shared immutable data is fine; shared mutable state needs controlled setup, reset or isolation. Include resources such as files, processes, ports, caches and recorded responses, and keep cleanup within the test's permitted scope. A fixture or schema change should carry the corresponding test updates. This does not require recreating everything for every test or introducing a fixture registry.

• **Wait for the right event, and test time when time matters.** For asynchronous work, wait for the relevant state or completion signal with a bounded deadline and useful failure information; also handle failure or early exit. Silence, a fixed sleep or a readiness signal from an earlier operation does not establish completion. Register listeners in time to catch the event. Controlled clocks or schedules can make timing logic and races reproducible. But if startup time, latency or a deadline is part of the product's promise, test that promise under appropriate conditions, including process launch or cold-start costs where relevant. Do not automatically remove timing assertions, retry synchronous assertions or increase timeouts merely to get green. An intentional delay or a corrected timeout can be valid when the test's purpose and requirements justify it.

• **Cover relevant user conditions and supported environments.** Choose checks for the operating systems, runtime versions, browsers, storage, permissions, configuration and resource conditions that can affect the promised behaviour. A local pass supports only the claim its evidence warrants. An injected failure or platform simulation can cheaply test a particular mechanism; it does not establish that the whole product works on the actual target. Use real target checks where their behaviour matters, with frequency and placement suited to the change and consequences. Faster machines, warm caches and mocks are allowed when the required conditions remain adequately covered elsewhere. No exhaustive combination or full platform matrix on every edit is mandatory, and required gates must still happen before the action they protect.

• **Make failures diagnosable without assuming a cause.** Keep the relevant version, setup, test identity, order or seed, observed result and useful failure evidence. Distinguish product defects, test defects, shared-state interference and infrastructure problems when the evidence supports it; otherwise say what remains unknown. Focused tests and dividing changes can help locate a problem, but passing pieces do not prove their combination works. Compare against a suitable baseline or reproduce the suspect condition where useful, accounting for interactions and nondeterminism. A missing result, crash or failed setup is not a successful check. Use existing records where they suffice.

• **Address flaky results according to their consequences.** Prioritize severity, recurrence, exposure, blocked work and investigation cost; an infrequent serious defect can matter more than a frequent nuisance. Mixed pass/fail outcomes may reveal a real product race. Investigate and validate the proposed repair in relevant conditions, comparing before and after where feasible. If reproduction is unavailable, retain the uncertainty and describe the evidence actually obtained. A passing rerun, merged fix or closed ticket alone does not prove the cause is fixed; distinguish repair, mitigation, quarantine and removal. Retries or quarantine must follow the agreed boundaries, preserve failure history and keep required coverage satisfied. No mandatory new tracker, ticket for every flake, fixed repeat count or requirement to fix only the busiest few tests.

I would replace the draft's blanket fixture, timing and platform rules and its four-item checklist with these requirements. Judge the result by useful defect detection, false alarms, diagnostic effort, coverage and total cost—not simply a green build or fewer tests. Existing authorization and protected controls remain unchanged.

**Agree with these refinements?**

## The owner's answer, exactly
Agreed

## Scope
Adoption in chat of the tenth of the eleven verification decisions. Existing authorization, coverage requirements and protected gates, and the approved verification/1 to /9, stay in force; verification/11 and other pending decisions are not adopted. Not yet recorded in the Atlas (theme closeout).
