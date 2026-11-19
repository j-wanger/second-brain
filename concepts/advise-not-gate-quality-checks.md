---
name: Quality checks on an agent's change can advise instead of block
aliases: [advisory quality gate, advise rather than gate]
kind: tradeoff
parent: null
theme: verification
hubs:
  - {hub: repeated-mistakes, role: primary}
relations:
  - {to: enforce-advice-at-action-points, type: contrasts, why: "that one attaches advice as a check that can send work back; this one only measures and reports, and the agent decides"}
  - {to: checks-judged-by-action, type: overlaps, why: "shared: a finding is judged by what the agent does with it; differs: that one tunes or retires checks by their acted-on rate, this one sets checks to advise only"}
---
Quality checks on an agent's changes can advise rather than block: measure, show the evidence and flag danger plainly, leaving the decision and its stated reason to the agent. Whether this beats blocking is untested.

## Implementations
- sources/repos/smixs__code-quality.md: no hook refuses a commit, push, shell command or turn end; hooks measure the changed lines, flag dangers as red flags and say why (unmeasured)
- sources/repos/winnin__farol.md: a merge-risk report runs in shadow mode: it informs the human approver and nothing it produces approves or blocks a pull request (unmeasured)

## History
- 2026-11-18 b156: created from the code-quality repo study; no idea stated the advise-only stance, which existing advisory techniques use under other ideas
- 2026-11-18 b163: refined with a second farol repo study; statement unchanged
