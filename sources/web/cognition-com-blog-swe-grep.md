---
url: https://cognition.com/blog/swe-grep
title: "Introducing SWE-grep and SWE-grep-mini: RL for Multi-Turn, Fast Context Retrieval"
publisher: "Cognition"
published: "2025-10"
fetched: 2026-11-24
source_type: engineering-blog
method: web research wave 1 (review/lenses/web/wave1.json); every quote re-fetched verbatim by an independent checker; heading claim-checked
---
Web source: Introducing SWE-grep and SWE-grep-mini: RL for Multi-Turn, Fast Context Retrieval (Cognition, 2025-10).

## Items

### 1. instance: Cognition holds its search subagent to a 5-second flow window, estimating flow-break probability rises about 10% per second, and trades serial turns for up to 8 parallel tool calls per turn
url: https://cognition.com/blog/swe-grep
> Roughly, we estimate that your P(breaking flow) geometrically increases 10% every second that passes
> with the exact threshold varying based on perceived complexity of the request.
> The arbitrary "flow window" we hold ourselves to is 5 seconds.
> Each serial turn has a big latency cost due to tool call & network overhead.
> We thus trained the SWE-grep models to natively issue up to 8 parallel tool calls per turn in a maximum of 4 turns
limits: Vendor post; the 10%/second figure is a rough estimate and the 5 s window is called arbitrary; store already holds this source's parallel-call and speed points, this item is the latency-target rationale only.
decision: harness-engineering/10 (supports): A deliberate latency target set from when the person's attention lapses, and a schedule (parallel calls, capped turns) chosen to meet it.
