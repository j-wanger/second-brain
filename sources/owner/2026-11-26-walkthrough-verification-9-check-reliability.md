---
type: owner
date: 2026-11-26
decision: verification/9
channel: guided walkthrough in chat, led by the reviewer (Codex), question asked inline; relayed to the orchestrator by the reviewer (question file /tmp/second-brain-verification9-pending-question.md, as displayed; 611 words, SHA-256 b49a5560c87c8d4d37f7f142b981d08a55db8eb9b23b61c119aa68b3c093a19a)
atlas_event: none (to be recorded with the other verification decisions and the theme at theme closeout, under sources/owner/2026-11-25-walkthrough-recording-authorization.md)
---
# Walkthrough, verification/9: how we know a check is reliable enough for its intended use

## The question put to the owner (asked inline; as relayed by the reviewer, exactly)
**Verification — decision 9 of 11: how do we know a check is reliable enough for its intended use?**

I recommend judging a check by the decisions it supports and the mistakes it makes, with verification proportionate to the consequences:

• **Check what it accepts and rejects.** Use relevant examples of acceptable work, including legitimate alternatives, and defects it should catch. Establish the expected answers from requirements and credible evidence, independently of the check being assessed; keep disputed labels and uncertainty visible. A rejection caused by an unrelated crash does not prove the intended defect was detected. Passing one reference solution, producing repeatable answers or agreeing with another checker is insufficient by itself.

• **Check coverage of the intended behaviour.** Ask which requirements are actually tested and which remain unverified. Running a line of code does not establish that its result was checked; catching planted faults does not establish that every important failure is covered. Use coverage, deliberate faults, examples, review or other suitable methods together where helpful. This does not require a new benchmark, a fault for every requirement or a separate tracking system for every check; existing tests and records may provide adequate evidence.

• **Keep reliability claims current and honest.** Record the setup and scope the evidence supports, including relevant model, prompt, code, tools, input types and operating conditions. Re-measure reliability when the checker changes, and reassess it when its use or conditions change enough to affect validity. Reuse still-applicable evidence and focus new checks on what changed; an ordinary new input within the assessed scope need not trigger a complete benchmark. For recurring use, inspect outcomes at a frequency suited to the consequences and likelihood of drift. A small sample with no observed errors does not prove zero risk. Cases used to tune the check are development evidence; claims about unseen cases need appropriately separate evaluation or an explicit limitation.

• **Choose thresholds and error trade-offs for the actual use.** Record why a threshold exists: a measured trade-off, a requirement or a clearly labelled provisional choice. An inherited number, a source citation or a model's stated confidence is not validation. Count both missed defects and wrongly rejected work, including downstream costs. An informational label can influence consequential decisions, so calling it “advisory” does not make its errors cheap. Protected guards still fail closed; their denials, hard bans and authorization requirements cannot be traded away for an average improvement.

• **Verify shortcuts against the work they omit.** Before relying on test selection or other skipping, assess what it misses against the broader checks, using representative comparisons and historical replay where suitable. Keep broader verification and a fallback suited to the consequences, with timing that preserves required gates. Separate the selector's performance from runs that fell back to everything, and account for platforms, configuration, interactions and the checking system's own failures. A full suite is a useful comparison, not proof of correctness. If required coverage cannot be established, run the necessary broader checks or keep the affected action blocked. Savings must include selection, maintenance and recovery costs; no fixed miss rate or mandatory new selector is prescribed.

For Second Brain, these decisions' written checks would themselves need this scrutiny before we relied on them to accept work automatically. Our walkthrough reviews their wording and consistency; it does not establish their measured runtime reliability.

I would replace the draft's mandatory scored panel for every check and its assumption that informational errors cost little with these requirements. The revised check should cover legitimate successes, missed defects, false alarms, changed setups, uncertain measurements and unsafe shortcuts, with consistent grading. Existing independent acceptance and protected-control boundaries remain in force.

**Agree with these refinements?**

## The owner's answer, exactly
Yes

## Scope
Adoption in chat of the ninth of the eleven verification decisions. Existing independent acceptance and protected-control boundaries, and the approved verification/1 to /8, stay in force; verification/10 and /11 and other pending decisions are not adopted. The walkthrough reviews the written checks' wording and consistency; it establishes no measured runtime reliability. Not yet recorded in the Atlas (theme closeout).
