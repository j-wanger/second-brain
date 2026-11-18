---
name: An outside reviewer rejected about half of agent commits, more for large ones
kind: finding
attached_to:
  - {to: independent-verifier, as: evidence+}
---
Over 3,877 gated agent commits and about 7,600 reviews by a cheaper model from another family, about half were rejected at least once: 23% under 50 lines, 72% over 1,000. Coders disputed 3 of 693 rejections in one month.

## Sources
- notes/items/gh-rladr-org-reviewer-agent.md: README figures, unverified, no dataset ships; no same-family reviewer was run, and coder agreement may be deference
- sources/repos/rladr-org__reviewer-agent.md: same README figures (four months, reviewer usually a GPT Luna model, coder Fable or Opus); self-reported, no control

## History
- 2026-11-16 b47: created from the reviewer-agent study
- 2026-11-16 f-b47: statement: 'in one month' added to the 3 of 693 disputes (verifier b47, log 6968), so it does not read as the whole period
- 2026-11-18 b153: Sources line from the second reviewer-agent repo study; statement unchanged
