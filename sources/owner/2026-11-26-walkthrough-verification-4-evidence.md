---
type: owner
date: 2026-11-26
decision: verification/4
channel: guided walkthrough in chat, led by the reviewer (Codex), question asked inline; relayed to the orchestrator by the reviewer (question file /tmp/second-brain-verification4-pending-question.md, as displayed; 590 words, SHA-256 cf1342829f286801be095fa476729fdf787780cb57e90d73c48a2d1de6fd4e12)
atlas_event: none (to be recorded with the other verification decisions and the theme at theme closeout, under sources/owner/2026-11-25-walkthrough-recording-authorization.md)
---
# Walkthrough, verification/4: what counts as evidence that the work meets its requirements

## The question put to the owner (asked inline; as relayed by the reviewer, exactly)
**Verification — decision 4 of 11: what counts as evidence that the work meets its requirements?**

I recommend basing a verdict on evidence that supports the particular claim, with a clear distinction between what the agent reports, what was observed and what was verified.

In practice:

- **Check the work and its relevant effects.** A changed file, a successful command or a green test suite proves only what it actually establishes. For a working feature, inspect the relevant behavior and use execution evidence where needed; for a document, inspect its content against the requirements. Static analysis, tests, simulations and live observations can each support appropriate claims. Existing trustworthy results may suffice while they remain applicable. This does not require a production run or an unsafe action merely to verify something.
- **Treat the agent's account as a claim or a useful lead.** “I ran the tests” is not proof that they ran or passed; a request being accepted is not proof that its effect completed. Distinguish attempted, completed and verified work. The account can point a reviewer toward evidence, and can itself be the text being assessed. If the requested state already holds, that can satisfy a state-based requirement, but it does not prove the agent caused it.
- **Protect records relied on for independent assurance.** The agent being assessed must not be able to forge, alter, delete or disable the authoritative record used to judge its actions. Enforce the needed protection outside that agent, including its workers. Agent-editable work can still be inspected, and its notes or logs can remain useful attributed data; they do not become independent proof merely by being saved, hashed or labelled read-only. Check that the record captures what the claim needs. Use existing suitable records where possible; a new logging system is not automatically required.
- **Check that cited evidence actually supports the conclusion.** Keep a usable path to the relevant source and version. Code can check that a reference resolves or a quote exists; that alone does not establish its meaning or support an added claim. Accurate paraphrases are allowed, and exact quotations should be faithful. Neither a plausible citation nor agreement between reviewers replaces checking the support. Use a suitable checking method rather than requiring code to establish meaning it cannot assess.
- **Report uncertainty and failures accurately.** Distinguish a demonstrated defect from a broken check, missing evidence, a skipped check or a requirement that did not apply. Do not show these as a verified pass, silently drop them from reported coverage, or automatically blame the product for a checking-system failure. Equally, a defect caused by the product must not be excused as a setup problem. An unknown result does not erase an established failure; valid new evidence can resolve it while preserving the history. Keep retries bounded and retain the agreed treatment of required guards and advisory checks.
- **Check model judgments for irrelevant influences in proportion to the risk.** Swapping candidate order or hiding an author label can expose bias when those details should not affect correctness. Preserve information that genuinely matters, such as event order or a source's authority. Use these probes where they help assess reliability; every verdict need not be rerun in every arrangement. Stability does not prove correctness, and instability calls for investigation rather than automatically taking a majority vote.

I would replace the draft's blanket requirements for agent-unwritable evidence, code-matched citations and a swap test before every verdict with these more precise requirements, while keeping independent verification and protected controls intact.

**Agree with these refinements?**

## The owner's answer, exactly
Yes

## Scope
Adoption in chat of the fourth of the eleven verification decisions. Independent verification and protected controls stay intact; the approved verification/1 to /3 and earlier controls stay in force; pending verification/5 to /11 prescriptions are not adopted. Not yet recorded in the Atlas (theme closeout).
