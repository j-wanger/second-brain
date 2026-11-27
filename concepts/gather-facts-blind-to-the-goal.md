---
name: Fact gathering can benefit from withholding a preferred answer
aliases: [task blinding, objective research]
kind: pattern
parent: independent-verifier
theme: verification
hubs:
  - {hub: unchecked-verdicts, role: primary}
relations:
  - {to: checker-sees-intent-not-code, type: borrows_from, why: "both withhold what would bend a judgment; there expectations are grounded in requirements and justified evidence, not taken from the code alone; here a preferred answer is withheld from the researcher"}
---
Applied to gathering facts for a task: withholding a preferred answer or hypothesis from the agent gathering them can keep its findings about what is, while it still gets the scope and context it needs.

## Implementations
- notes/items/gh-humanlayer-humanlayer.md: HumanLayer's researcher reads only descriptive questions written from the ticket and is forbidden to read the ticket itself (unmeasured)
- sources/repos/Piebald-AI__claude-code-system-prompts.md: a delegation prompt warns that a sub-agent handed the caller's hypothesis tends to return it confirmed, so review is delegated with the code, not the caller's conclusion (unmeasured)

## History
- 2026-11-16 f-b57: created (verifier b57, log 8704) as a child of independent-verifier: the b57 store_gap said no idea states that fact-gathering should be blind to the goal it serves, which makes the outcome new, not an attach to review-checks-correctness-not-need
- 2026-11-17 b102: refined with the Claude Code system-prompts archive; statement unchanged
- 2026-11-26 verification closeout: statement replaced per the owner's walkthrough answer on verification/2 (sources/owner/2026-11-26-walkthrough-verification-2-checkers-and-context.md); reviewer-accepted wording (review/verification-2-idea-rewordings-2026-11-26.md); unsigned, so a direct edit; display name changed to the reviewer-accepted name
- 2026-11-26 verification closeout: metadata aligned with the approved verification/2 (review/verification-2-metadata-2026-11-26.json): relation why (to checker-sees-intent-not-code)
