---
name: Rankings from a few runs flipped when rerun with 100
kind: finding
attached_to:
  - {to: small-gaps-need-intervals, as: evidence+}
---
Rerunning deep RL methods with 100 runs each showed that rankings drawn from small subsets of runs, the 3 to 10 papers use, often flipped, and several claimed gains sat inside the noise.

## Sources
- notes/items/arxiv-org-abs-2108-13264.md: Agarwal et al. 2021 on Atari 100k; the note gives no exact flip rate
- notes/items/gh-google-research-rliable.md: repo study restating the authors' result; no flip rate given

## History
- 2026-11-16 b15: created from Deep RL at the Edge of the Statistical Precipice
- 2026-11-17 b68: Sources line from the rliable repo
