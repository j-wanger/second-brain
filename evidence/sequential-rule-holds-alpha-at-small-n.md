---
name: The 2 sqrt(N) stop rule held alpha and kept power at small N
kind: finding
attached_to:
  - {to: many-comparisons-inflate-the-best, as: evidence+}
---
Ceil(2 sqrt(N)) held alpha 0.05 for N 5-300. At N=20 it beat a fixed sign test (power 0.50 vs 0.42 at 70/30; 0.85 vs 0.80 at 80/20, stopping after 14.3 pairs on average); from N=30 fixed was slightly stronger.

## Sources
- notes/items/evanmiller-org-sequential-ab-testing-html.md: the note author's computation, not the post's; worst alpha 0.049 at N=16; 0.85 against 0.80 at 80/20

## History
- 2026-11-16 b67: created from Evan Miller's sequential A/B testing post
- 2026-11-17 f-b67: the 14.3-pair average stop moved to the 80/20 case it belongs to (verifier b67, log 10520)
- 2026-11-17 f-fix-b71: verifier fix-b71 (log 11453): 'slightly' restored from the source's 'slightly stronger', with 'to' shortened to a dash to stay within 40 words
