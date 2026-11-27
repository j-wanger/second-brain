# verification/6: governing-idea rewordings and metadata inventory (2026-11-26)
Drafts for the reviewer's review, not applied or filed. Source: sources/owner/2026-11-26-walkthrough-verification-6-lasting-corrections.md (owner answer "Yes"). Reading basis: review/codex-review/verification-6-preread-2026-11-26.json (targeted: 78 of 245 items read, 2 ideas, 46 findings and 30 techniques, plus four existing local research notes); not all items, the primary studies or runtime experiments. Signed ideas go through ./sb propose and owner acceptance at the verification theme closeout; unsigned ones are direct edits with History then. The direct signature of enforce-advice-at-action-points stays intact until then.

## enforce-advice-at-action-points (signed 2026-11-16T04:11:04.492Z)
- Conflict: its statement makes every correction a check that can send work back; verification/6 makes a correction effective where it matters by the simplest approach that meets the required reliability (guidance, a reminder, a tool default, a routine or a check), adding enforcement where consequences or need justify it and keeping protected controls outside the agent.
- Current (38 words): "An agent that has a correction in memory or prompt often repeats the mistake. Attach the advice to the moments it applies (before an action, on an artifact, at delivery) as a check that can send work back."
- Draft (37 words): "Make an agreed correction effective where it applies, preserving its meaning and using the simplest means that meets the required reliability. Guidance, reminders, defaults, routines or checks may suffice; protected controls still require enforcement outside the agent."
- Display name: "Make a correction effective where it applies, not just held in context" (slug kept; current ""Advice must be checked where it applies, not just held in context"").
- Path: ./sb propose (signed rewording), owner acceptance, pull at the theme closeout.

## advise-not-gate-quality-checks (unsigned; no direct record, not covered by any agreed bundle)
- Conflict: its statement leaves every quality decision to the agent; verification/6 keeps unvalidated proxies advisory but lets a reliable check of an agreed correctness, quality or style requirement return or block work where policy calls for it, with required independent acceptance kept.
- Current (35 words): "Quality checks on an agent's changes can advise rather than block: measure, show the evidence and flag danger plainly, leaving the decision and its stated reason to the agent. Whether this beats blocking is untested."
- Draft (35 words): "Unvalidated quality signals on an agent's changes are for investigation and do not become blocking requirements; show the evidence and flag danger plainly. A reliable check of an agreed requirement may block where policy calls."
- Display name: "Quality signals can advise; checks of agreed requirements may block" (slug kept; current "Quality checks on an agent's change can advise instead of block").
- Path: direct edit with History at the theme closeout.

## Compatible, unchanged
- enforce-advice-at-action-points's relations to checks-judged-by-action, separate-retrieval-from-use and feedback-names-the-failure, and the incoming relations from checks-judged-by-action (a direct READ record), fix-the-class-at-a-shared-point, handoff-keeps-words-loses-force, keep-private-values-out-of-context, pair-guides-with-sensors, restraint-needs-a-missing-permission and steer-stalls-with-questions, are descriptive and compatible.
- Already queued once, not repeated: enforce-advice-at-action-points's relation to merge-gate-placement-by-merge-rate ("whoever can resolve it"), in review/verification-5-metadata-2026-11-26.json; it stays compatible with verification/6. No idea-and-field pair here duplicates the verification/1 to /5 inventories.

## Metadata inventory (exact before and after, each before string verified once in its file)

| idea | field | before | after |
|---|---|---|---|
| advise-not-gate-quality-checks | relation type and why (to enforce-advice-at-action-points) | type: contrasts, why: "that one attaches advice as a check that can send work back; this one only measures and reports, and the agent decides" | type: bounds, why: "that one makes a correction effective where it applies, by a check where needed; this one keeps unvalidated quality signals for investigation, never as blocking requirements" |
| advise-not-gate-quality-checks | relation why (to checks-judged-by-action) | this one sets checks to advise only | this one keeps unvalidated signals advisory |
| block-only-high-risk-actions | relation why (to advise-not-gate-quality-checks) | that one never blocks quality checks | that one keeps unvalidated quality signals advisory |
| instruction-fights-the-weights | relation why (to enforce-advice-at-action-points) | so it needs a check where it applies | so it may need a check where it applies |

## Bundle refreshes at the closeout
- decision:agent-boundaries/4: block-only-high-risk-actions
- decision:context-engineering/3: instruction-fights-the-weights
Each listed agreed bundle includes an idea whose revision these candidates would change; re-record it with an exact reviewed bundle refresh at the closeout, its policy unchanged and no new approvals invented.

## Closeout queue (reviewer-accepted 2026-11-26 at 066bd15c; review/codex-review/verification-6-audit-2026-11-26.md)
- Accepted as unapplied candidates: the two drafts above (37 and 35 words) and the four metadata entries in review/verification-6-metadata-2026-11-26.json.
- Signed (./sb propose, owner acceptance, export, pull at the closeout; direct record intact until then): enforce-advice-at-action-points. Unsigned (direct edit with History at the closeout): advise-not-gate-quality-checks.
- Bundle refreshes at the closeout: decision:agent-boundaries/4 and decision:context-engineering/3 from verification/6; eight queued in total with map/1, map/2, agent-boundaries/5, agent-memory/5, harness-engineering/4 and harness-engineering/8.
