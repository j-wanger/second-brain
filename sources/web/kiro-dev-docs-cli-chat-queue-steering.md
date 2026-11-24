---
url: https://kiro.dev/docs/cli/chat/queue-steering/
title: "Queue and steering (Kiro CLI)"
publisher: "Kiro (AWS)"
published: "unknown"
fetched: 2026-11-24
source_type: docs
method: web research wave 1 (review/lenses/web/wave1.json); every quote re-fetched verbatim by an independent checker; heading claim-checked
---
Web source: Queue and steering (Kiro CLI) (Kiro (AWS), unknown).

## Items

### 1. technique: Kiro CLI can steer mid-turn input to the agent at the next safe point without interrupting an action in progress, or queue it locally until the turn ends; a message that misses the turn becomes a normal prompt.
url: https://kiro.dev/docs/cli/chat/queue-steering/
> Message reaches the agent mid-turn so it can adjust course.
> is picked up at the next safe point in its work — without interrupting an action that's already in progress.
> Message buffered locally, sent after turn ends.
> Only one message slot — multiple messages concatenate with `\n\n`
> If the agent finishes before your message is queued, it becomes a normal prompt
> Your queued message is automatically sent as a new prompt.
limits: Product docs; unmeasured; does not define the safe point precisely.
decision: harness-engineering/9 (supports): Shipped implementation of steer-or-queue-never-drop, including fallback when the steer window closes and on cancel.
