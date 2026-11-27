---
name: Set response time by when the result stays useful
aliases: [repair latency budget, late fix is worthless, time to next edit]
kind: principle
parent: null
theme: harness-engineering
hubs:
  - {hub: wasted-model-calls, role: primary}
relations:
  - {to: cost-beside-accuracy, type: supports, why: "both judge an agent by more than correctness: that one by cost, this one by whether it arrives while still useful"}
---
Set an automated fix's response-time goal by when its result stays useful, including slow cases; a later result is not automatically worthless. Keep required checks under time pressure, and report delays or labelled suggestions honestly.

## Implementations
- notes/items/arxiv-org-abs-2610-07289.md: a repair agent for pre-submit test failures, budgeted against the time from failure notice to the developer's next edit
- sources/web/cognition-com-blog-swe-grep.md: Cognition holds its search subagent to a 5-second flow window, estimating the chance of breaking flow rises about 10% each second, and trains it to issue up to 8 parallel calls per turn in at most 4 turns (estimate; the window is called arbitrary)

## History
- 2026-11-16 b42: created from the low-latency test-repair agent paper; no idea covered the latency bound on an agent's value (closest wasted-model-calls)
- 2026-11-24 b183: completion-acceptance-fell-with-latency (evidence+) attached from Meta's CodeCompose paper; refined with Cognition's SWE-grep post (latency target); statement unchanged
- 2026-11-26 harness-engineering closeout: statement and name replaced per the owner's walkthrough answer on harness-engineering/6 (sources/owner/2026-11-26-walkthrough-harness-engineering-6-models-effort-and-limits.md); reviewer-accepted wording (review/harness-engineering-6-idea-rewordings-2026-11-26.md); unsigned, so a direct edit
- 2026-11-26 harness-engineering closeout: metadata aligned with the approved harness-engineering decisions (review/harness-engineering-closeout-metadata-2026-11-26.json): relation why (to cost-beside-accuracy)
