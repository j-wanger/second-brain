---
name: Show an attended agent's state and steps, not silence until the answer
aliases: [agent progress display, intermediate feedback, avoid silence]
kind: pattern
parent: null
theme: review-surface
hubs:
  - {hub: liveness-misjudged, role: primary}
relations:
  - {to: notify-owner-only-when-needed-or-ended, type: overlaps, why: "shared: what an agent's progress tells a person; differs: that one rations pushes from an unattended agent, this one keeps an attending person shown the agent's state and steps"}
---
While a person waits on or works beside an agent, show its current state (thinking, executing, waiting for input, finished) and its steps or intermediate results, rather than silence until the final answer.

## Implementations
- sources/web/linear-app-developers-aig.md: Linear's agent guidelines say silence leads to uncertainty and agents should indicate whether they are thinking, waiting for input, executing or finished (unmeasured)
- sources/web/arxiv-2602-15569.md: an in-car voice assistant voiced its planned steps and intermediate results while the user waited, against silent operation with a final-only response

## Notes
- Support is weak: one study with perceived measures only (speed, trust, UX, task load, not errors caught) and one unmeasured vendor guideline. The study's suggestion to taper verbosity as reliability is shown has one source and is left out.

## History
- 2026-11-24 b187: created in the b187 promotion pass from two independent web sources (CHI 2026 in-car study; Linear's agent guidelines); closes holds log 23489 and 23505; the agent-disclosure clause of the Linear note is left out (one unmeasured source). Theme review-surface (owner's new theme) is not yet in the lint's theme list, so verification stands in.
