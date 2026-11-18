---
name: A checker perfect on its authors' corpus was often wrong on real history
status: dropped
kind: finding
attached_to:
  - {to: holdout-matches-the-claim, as: evidence+}
---
A test-weakening checker scored 100.0% on 1419 author-written cases, 691/691 legitimate ones clean; on real merged history a blind review found 80% of findings accurate, and one rule wrong in 6 of 8 sampled.

## Sources
- sources/repos/tranhuuhuy297__narc.md: docs/accuracy.md and docs/real-world.md; reviewer-found false positives were added to the corpus, so it is fit to the rules; the authors say it only shows the tool does what they expected

## History
- 2026-11-18 f-b160: created (verifier b160, log 21354): a perfect author-corpus score set against measured real-world error is a measured result, so it moved from an Implementations line on holdout-matches-the-claim into its own finding
- 2026-11-18 f-fix-b163: dropped (verifier fix-b163, log 21959): it restates the docs/real-world.md blind review (80% accurate) that weakening-checker-third-worth-a-look already states from the same repository, whose Sources line already records the 100% on 1,419 self-written cases as a training-set number; that finding now also attaches to holdout-matches-the-claim
