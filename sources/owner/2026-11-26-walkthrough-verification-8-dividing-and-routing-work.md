---
type: owner
date: 2026-11-26
decision: verification/8
channel: guided walkthrough in chat, led by the reviewer (Codex), question asked inline; relayed to the orchestrator by the reviewer (question file /tmp/second-brain-verification8-pending-question.md, as displayed; 634 words, SHA-256 33005daaa59de0c82e2c8f87a1d61402ff694f1b157ec9613f5073994caed74e)
atlas_event: none (to be recorded with the other verification decisions and the theme at theme closeout, under sources/owner/2026-11-25-walkthrough-recording-authorization.md)
---
# Walkthrough, verification/8: how work is divided and routed so review can find its defects

## The question put to the owner (asked inline; as relayed by the reviewer, exactly)
**Verification — decision 8 of 11: how should work be divided and routed so review can find its defects?**

I recommend organizing changes around a clear purpose and the review they need, while keeping the combined result and any gaps visible.

In practice:

- **Choose a coherent, reviewable scope.** Keep unrelated cleanup out of a fix or feature where separating it makes the behaviour easier to understand. A necessary refactor or closely related improvement may belong with the change; existing quality requirements still apply. Size work by its dependencies, complexity, consequences and the reviewer's capacity. Line counts, file counts and risk factors can prompt a closer look, but no universal numeric limit or ban on mixed work is required. Plan useful divisions before work grows unwieldy, without forcing an extra planning document for every task. Keep clear responsibility for the overall outcome, including when several agents contribute.
- **Check the assembled result.** Passing reviews of individual pieces do not establish that their combination meets the requirements. Account for interactions, omissions, migrations and the actual version that will be used. A focused integration review and suitable checks may suffice; this need not mean rereading every unchanged line or adding another review team. Reuse earlier evidence where it still applies, as already agreed. Splitting work must not hide its total effect, evade a required gate or leave dependencies unreviewed.
- **Use automatic checks to reduce routine review where justified.** For many similar changes, establish the expected transformation, its scope and the ways it could fail. A reliable check can clear cases within its demonstrated coverage and route exceptions or uncertainty to appropriate review, where the agreed controls permit this. Check the transformation and the checking mechanism, including missed defects and changes wrongly flagged. Inspect representative accepted cases when needed to assess those limits; do not assume that matching a pattern proves correctness. Broaden review when coverage is uncertain. Reviewing every item remains a valid choice when useful; no new classifier, queue or fixed sampling rate is mandatory.
- **Keep omitted detail recoverable and its coverage clear.** A concise summary, grouped diff or collapsed generated file can help, provided the reviewer can see what changed, what was omitted, which checks cover it and how to inspect the underlying work. Generated or repetitive content is not automatically harmless. Regenerating and comparing files can establish that they match their inputs and tool version; it does not prove those inputs, the generator or the resulting behaviour are correct. Use checks suited to the actual consequences, including dependencies or executable content. Do not silently exclude an unverified area or let the agent's label make its changes exempt from review.
- **Route work to the people or agents who need to act or judge.** Give them the relevant intent, constraints, evidence, versions, dependencies and unresolved findings. Prioritize the consequential decisions while keeping related pieces understandable together. An optional proposed fix may be shown chiefly to its implementer, but a reviewer must receive it when needed to assess the result. Preserve failed checks and unresolved work with their status; reducing clutter must not make them disappear. Existing project records and review tools may suffice.
- **Keep authority separate from review efficiency.** Automatic routing does not change permissions, hard bans, required independent acceptance or protected controls. Every irreversible action retains its required gate or ban; your existing authorization still counts within its scope. Before a bulk action, inspect the concrete targets and act on that same set, as already agreed. Reducing review volume must not weaken these boundaries.

I would replace the draft's mandatory size limit, blanket separation of refactoring, exceptions-only human queue and regenerate-and-compare-only rule with these purpose-based checks. Judge the arrangement by defects caught and missed, completeness, unnecessary review and total effort—not smaller diffs or fewer approvals alone.

**Agree with these refinements?**

## The owner's answer, exactly
Yes

## Scope
Adoption in chat of the eighth of the eleven verification decisions. Existing permissions, hard bans, required independent acceptance, protected controls, bulk-target inspection and scoped authorization, and the approved verification/1 to /7, stay in force; pending decisions (including review-surface policy) and verification/9 to /11 are not adopted. Not yet recorded in the Atlas (theme closeout).
