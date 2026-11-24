---
name: Show a signer what makes checking cheap, not the agent's explanation
aliases: [sources over explanations, checkable evidence beside sign-off, explanations raise overreliance]
kind: principle
parent: null
theme: review-surface
hubs:
  - {hub: unchecked-verdicts, role: primary}
relations:
  - {to: approval-counts-as-oversight-only-when-tested, type: supports, why: "that one says when an approval counts as a check; this one says what the item a person approves should show so that checking is cheaper than trusting"}
  - {to: grade-by-world-evidence, type: overlaps, why: "shared: a verdict rests on checkable evidence, not the maker's account; differs: that one governs model graders, this one what a human signer is shown"}
---
Beside agent output a person must sign off on, show what makes checking it cheaper than trusting it, such as its sources, not just the agent's explanation, which can raise acceptance of wrong output as well as right.

## Implementations
- sources/web/arxiv-2502-08554.md: the sources condition shows a person the material an answer rests on, which lowered reliance on incorrect answers where explanations did not

## Notes
- No study behind this is on agent traces or code: question answering, text classification and a maze task, mostly crowd participants.
- An explanation helped only where it lowered the cost of verifying the answer; a justification alone did not.

## History
- 2026-11-24 b187: created in the b187 promotion pass from three independent web sources (Princeton CHI 2025, UW/MSR CHI 2021, Stanford CSCW 2023); closes holds log 23488, 23496 and 23495 (with their f-b186 corrections 23517, 23518: the sources prescription rests on arxiv-2502-08554 and the verification-cost condition of arxiv-2212-06823). Theme review-surface (owner's new theme) is not yet in the lint's theme list, so verification stands in.
- 2026-11-24 f-b187: verifier b187 (log 23520): statement hedged to 'can raise', since arxiv-2212-06823 (now mixed) shows explanations cut overreliance when they lower the cost of verifying
