---
name: Run the paired sign test as a betting martingale
kind: technique
attached_to:
  - {to: sequential-test-trades-samples, as: technique}
---
For an anytime-valid paired comparison, keep wealth K_t = prod(1 + lambda (x_i - 1/2)), with x_i = 1 for a variant win on a discordant item and each bet set from past data only; reject when K_t >= 1/alpha.

## Sources
- notes/items/gh-gostevehoward-confseq.md: confseq's betting_mart and lambda_predmix_eb; valid at any stopping time by Ville's inequality; the note would write about 20 lines rather than take the library

## History
- 2026-11-17 b77: created from confseq
