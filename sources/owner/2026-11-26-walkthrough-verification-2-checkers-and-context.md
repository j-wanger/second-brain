---
type: owner
date: 2026-11-26
decision: verification/2
channel: guided walkthrough in chat, led by the reviewer (Codex), question asked inline; relayed to the orchestrator by the reviewer (question file /tmp/second-brain-verification2-pending-question.md, as displayed; 560 words, SHA-256 e429ecf09f35c0de0e7d32189227c5a9c6d216463bbee0e4f8ed503f87bde203)
atlas_event: none (to be recorded with the other verification decisions and the theme at theme closeout, under sources/owner/2026-11-25-walkthrough-recording-authorization.md)
---
# Walkthrough, verification/2: who checks the work, and what information they use

## The question put to the owner (asked inline; as relayed by the reviewer, exactly)
**Verification — decision 2 of 11: who should check the work, and what information should they use?**

I recommend choosing checks that can challenge the work against its intended outcome, with enough independence and context for the consequences of being wrong.

In practice:

- Keep the independent acceptance already required by our agreed controls. The maker can run tests and review its own work during development; its own assurance does not replace a required independent check. The checker may be a person, code, a model or a combination suited to the claim. This does not require a new team or several models for every task. A fresh conversation, a different provider or a reviewer label alone does not establish independence or reliability.
- Give the checker the relevant request, agreed requirements, constraints and actual work, plus the surrounding context needed to assess it. That may include callers, related files, project decisions, test results and evidence outside the immediate change. Fit this to the role, as we agreed for memory and handoffs. A maker's summary can help explain or locate evidence, but its conclusions must remain claims to check. Do not hide necessary context merely to make the reviewer appear independent.
- Establish expected behavior from the agreed requirements and independently justified evidence. Implementation details can help a reviewer understand behavior, find missed cases or investigate failures; they do not automatically establish what the product should do. Deriving expectations before reading the implementation can reduce bias, but a blanket ban on reading code is unnecessary. Likewise, factual research may benefit from withholding a preferred answer or hypothesis, while still receiving the scope and context it needs.
- Check the tests as well as the implementation. A passing test, broad coverage or a generated expected value is not automatically a sound check. When a test fails, investigate whether the work, the test or the requirement is wrong; do not copy the observed output into the expectation merely to get a pass. Legitimate corrections remain possible with supporting evidence and the required review. Test plans, separate test writers and generation pipelines are options when useful, rather than mandatory steps for every test.
- Give reviewers clear responsibilities and useful questions. Narrow checks can improve focus, but someone must still cover relevant interactions, completeness and the overall intended outcome. A list of individually passing checks must not leave important gaps between them. Report what was checked, its evidence, limitations and unresolved uncertainty; a missing or unperformed check is not a pass.
- Judge checking arrangements by what they actually catch and miss, including wrong work they accept and correct work they reject. Keep the already agreed requirement to remeasure independent checks when they change. Add, repeat or replace reviewers when the improvement justifies the full cost, delay and false alarms, considering the consequences of each error. Neither model rank nor a raw count of findings decides this. Combine overlapping findings carefully and assess their evidence: agreement is not proof, and a demonstrated defect does not disappear because other reviewers missed it. Review votes cannot override protected guards or supply authorization.

I would repair the check to cover both legitimate information sharing and misleading influence, useful self-checks alongside required independent acceptance, incorrect test expectations, missing context, and the measured contribution of extra reviewers. Detailed acceptance-test separation remains for a later decision.

**Agree with these refinements?**

## The owner's answer, exactly
Agreed

## Scope
Adoption in chat of the second of the eleven verification decisions. Detailed acceptance-test separation stays with a later verification decision. The approved map/2 independence and remeasurement controls, harness-engineering/11's role-fit handoffs and verification/1's intent and basis stay in force. Not yet recorded in the Atlas (theme closeout).
