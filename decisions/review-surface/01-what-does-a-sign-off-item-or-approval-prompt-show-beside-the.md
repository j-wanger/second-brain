---
id: review-surface/1
theme: review-surface
question: What does a sign-off item or approval prompt show beside the agent's output?
principle: Beside agent output a person signs off on, show what makes checking it cheaper than trusting it, such as its sources, not just the agent's explanation.
check: 'Open five sign-off items and five approval prompts exactly as the reviewer sees them, and list what appears beside the output or action. Met: every one shows at least one thing the reviewer can open to confirm it (source, test output, state diff, record the agent cannot write), and every agent explanation shown either points to such an item or was kept after a recorded reviewer-accuracy test. Partial: confirmable evidence is on some items but not all, is reachable only by leaving the surface, or an explanation with no pointer and no accuracy test is shown. Gap: items or prompts show only the output or action plus the agent''s explanation or summary.'
status: proposed
ideas:
- show-checkable-evidence-not-explanations
loose: []
audit: open
---
**Default:** Beside agent output a person signs off on, show what makes checking it cheaper than trusting it, such as its sources, not just the agent's explanation. An explanation earns its place only where it makes the output cheaper to verify, for example by pointing to where it can be checked; a justification alone does not. What is shown is something the reviewer can open and confirm, such as sources, test output or records the agent cannot write ([decision: "What counts as evidence for a verdict?"]). This holds for an approval prompt as well as for finished work; what the consenting words must name follows [decision: "Which actions still get a per-action gate?"].
**Why:** In a pre-registered study (N=308) explanations raised reliance on both correct and incorrect LLM answers while sources lowered reliance on incorrect ones, another found explanations raised acceptance regardless of correctness, and a third found explanations cut overreliance only where they lowered the cost of verifying. None of these studies is on agent traces or code: question answering, text classification and a maze task, mostly crowd participants.
**Changes when:** A reviewer-accuracy test on your own surface ([decision: "How is a review surface tested?"]) shows a given explanation lowering acceptance of wrong items: keep that explanation there, as explanations that cut the cost of verifying did in the maze studies.

## Open
- Checker: Scope overreach: the default and check extend the rule to approval prompts for actions ('This holds for an approval prompt as well as for finished work'; check opens 'five approval prompts' and accept
- Checker: The why says a third study found explanations cut overreliance 'only where they lowered the cost of verifying'. That matches the idea's Notes, but arxiv-2212-06823 is softer: costs (task and explanati
- Checker: changes_when does not change the default. The default already keeps an explanation that makes checking cheaper, so 'keep that explanation there' adds nothing except the accuracy-test route, and that r
- Checker: The check has no not-applicable case for a product with no approval prompts, so a product with sign-off items only cannot score Met.
- Conflict (review-surface/2 (and review-surface/1) vs verification/2): A person is the checker for an agent's change. Under review-surface/2 that person first sees the agent's own summary, with the maker's full trace one step away, and under review-surface/1 the agent's explanation may sit beside the output. verification/2 requires the checker to derive expectations from intent, not from the maker's code, trace or conclusions, and its GAP clause scores 'the checker gets only the maker's diff and the maker's explanation'. A review surface that complies with review-surface/2 therefore feeds the human checker the maker's conclusions first. One decision has to say whether a human reviewer counts as verification/2's checker and, if so, which layer comes first.
- Cross-reference note 2026-11-26: [decision: "Who checks the work, and what are they given?"] is now owner-approved in chat (sources/owner/2026-11-26-walkthrough-verification-2-checkers-and-context.md; not yet recorded in the Atlas). It no longer bars a human checker from the maker's summary or explanation: these may help explain or locate evidence while their conclusions stay claims to check, and expected behaviour comes from the requirements. The recorded conflict note is narrowed accordingly; which layer a reviewer sees first stays this pending decision's question, and nothing here is adopted.
- Cross-reference note 2026-11-26: [decision: "What counts as evidence for a verdict?"] is now owner-approved in chat (sources/owner/2026-11-26-walkthrough-verification-4-evidence.md; not yet recorded in the Atlas). This pending decision's "records the agent cannot write" reads, under it, as the authoritative records relied on for independent assurance; agent-written notes stay inspectable attributed data. Nothing of this pending decision is adopted, and its text is unchanged.

## History
- 2026-11-24: v2 (owner shape, FRAMEWORK §8d); refuting check: open
- 2026-11-26: Open note: verification/2 now owner-approved; the review-surface conflict narrowed, nothing adopted; main text, check, frontmatter and audit unchanged.
- 2026-11-26: Open note: verification/4 now owner-approved; nothing adopted; main text, check, frontmatter and audit unchanged.
