---
url: https://engineering.atspotify.com/2026/11/when-can-you-ship-on-offline-evals-alone
title: "When Can You Ship on Offline Evals Alone?"
publisher: "Spotify Engineering"
published: "2026-11"
fetched: 2026-11-24
source_type: engineering-blog
method: web research wave 1 (review/lenses/web/wave1.json); every quote re-fetched verbatim by an independent checker; heading claim-checked
---
Web source: When Can You Ship on Offline Evals Alone? (Spotify Engineering, 2026-11).

## Items

### 1. finding: Spotify says offline evals can carry a ship decision only under strong assumptions, a large homogeneous pool of paired offline and online effects; naive estimates understated eval-online agreement (24% vs true 60% in their worked example); middle cases still go to A/B.
url: https://engineering.atspotify.com/2026/11/when-can-you-ship-on-offline-evals-alone
> In principle, yes, provided we're willing to make sufficiently strong assumptions
> a sufficiently large, homogeneous pool of paired offline eval effects and online treatment effects
> the squared correlation is only 24% in the working example of the paper, whereas the true value is 60%.
> the cases in between go to an A/B test
> It can even flip the sign, making a worse version look better.
limits: 24% and 60% come from a worked example, not a reported set of agent changes; the blog does not give the number of experiments. Sign flip refers to LLM judges whose bias depends on the treatment arm.
decision: improving-the-harness/6 (condition): Gives a stated condition under which live staging can be skipped: a validated history of paired offline/online effects for that class of change.
