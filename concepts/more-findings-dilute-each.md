---
name: More findings per review may dilute attention to each
aliases: [review comment dilution, finding volume]
kind: tradeoff
parent: null
theme: verification
hubs:
  - {hub: unchecked-verdicts, role: primary}
relations:
  - {to: checks-judged-by-action, type: overlaps, why: "shared: a finding counts by whether it is acted on; differs: this one says the number of findings per review can lower that share"}
---
More findings per review may dilute attention to each, so findings get weaker and resolution slower. The evidence is weak and correlational; measure the acted-on share against findings per review on your own runs.

## Implementations
- notes/items/arxiv-org-abs-2604-24450.md: a mining study of 29 review bots names the link between comment count, weaker comments and slower resolution 'dilution' (correlational, no control for PR size)

## History
- 2026-11-17 f-fix-b87: created (verifier fix-b87, log 13456): f-b84 dropped more-bot-comments-diluted-review on a 'no idea covers finding volume diluting attention' store_gap, which PROCESS resolves as new; the finding restored as evidence+ and acted-on-share-against-finding-count attached as its technique; placed in unchecked-verdicts as the closest hub
- 2026-11-17 b133: review-volume-traded-precision-for-recall (evidence+) attached from the code-review-benchmarks repo study; statement unchanged
- 2026-11-18 b149: inline-only-high-severity-findings (technique) attached from the pnpm repo study; statement unchanged
