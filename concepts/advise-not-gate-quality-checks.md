---
name: Quality signals can advise; checks of agreed requirements may block
aliases: [advisory quality gate, advise rather than gate]
kind: tradeoff
parent: null
theme: verification
hubs:
  - {hub: repeated-mistakes, role: primary}
relations:
  - {to: enforce-advice-at-action-points, type: bounds, why: "that one makes a correction effective where it applies, by a check where needed; this one keeps unvalidated quality signals for investigation, never as blocking requirements"}
  - {to: checks-judged-by-action, type: overlaps, why: "shared: a finding is judged partly by what is done with it; differs: that one judges checks by their contribution with proportionate evidence, this one keeps unvalidated signals advisory"}
---
Unvalidated quality signals on an agent's changes are for investigation and do not become blocking requirements; show the evidence and flag danger plainly. A reliable check of an agreed requirement may block where policy calls.

## Implementations
- sources/repos/smixs__code-quality.md: no hook refuses a commit, push, shell command or turn end; hooks measure the changed lines, flag dangers as red flags and say why (unmeasured)
- sources/repos/winnin__farol.md: a merge-risk report runs in shadow mode: it informs the human approver and nothing it produces approves or blocks a pull request (unmeasured)

## History
- 2026-11-18 b156: created from the code-quality repo study; no idea stated the advise-only stance, which existing advisory techniques use under other ideas
- 2026-11-18 b163: refined with a second farol repo study; statement unchanged
- 2026-11-26 verification closeout: statement replaced per the owner's walkthrough answer on verification/6 (sources/owner/2026-11-26-walkthrough-verification-6-lasting-corrections.md); reviewer-accepted wording (review/verification-6-idea-rewordings-2026-11-26.md); unsigned, so a direct edit; display name changed to the reviewer-accepted name
- 2026-11-26 verification closeout: metadata aligned with the approved verification/6 (review/verification-6-metadata-2026-11-26.json): relation type and why (to enforce-advice-at-action-points)
- 2026-11-26 verification closeout: metadata aligned with the approved verification/11 (review/verification-11-metadata-2026-11-26.json, the full substitution superseding the verification/6 suffix candidate): relation why (to checks-judged-by-action)
