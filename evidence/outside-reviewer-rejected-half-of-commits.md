---
name: An outside reviewer rejected about half of agent commits, more for large ones
kind: finding
attached_to:
  - {to: independent-verifier, as: evidence+}
---
Over 3,877 gated agent commits and about 7,600 reviews by a cheaper model from another family, about half were rejected at least once: 23% under 50 lines, 72% over 1,000. Coders disputed 3 of 693 rejections in one month.

## Sources
- notes/items/gh-rladr-org-reviewer-agent.md: README figures, unverified, no dataset ships; no same-family reviewer was run, and coder agreement may be deference

## History
- 2026-11-16 b47: created from the reviewer-agent study
- 2026-11-16 f-b47: statement: 'in one month' added to the 3 of 693 disputes (verifier b47, log 6968), so it does not read as the whole period
- 2026-11-18 b153: Sources line from the second reviewer-agent repo study; statement unchanged
- 2026-11-18 f-b153: verifier b153 (log 20347): a second study of one repository is not a second source (verifier precedent, f-b144); the store already holds these README figures from notes/items/gh-rladr-org-reviewer-agent.md; rladr-org__reviewer-agent line removed; statement unchanged
