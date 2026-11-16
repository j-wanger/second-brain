---
name: Do not optimize against the detector you watch with
aliases: [monitor as alarm not target, obfuscation under monitor pressure]
kind: principle
parent: null
hubs:
  - {hub: unchecked-verdicts, role: primary}
  - {hub: self-improvement-stalls, role: also}
relations:
  - {to: self-correction-needs-external-signal, type: bounds, why: "an outside check used as the reward or selection filter can be learned around; keep a separate one that is never optimized"}
  - {to: grade-by-world-evidence, type: supports, why: "only ground truth the agent cannot shape shows when a detector has gone blind"}
  - {to: test-defenses-against-adaptive-attackers, type: overlaps, why: "shared: an optimizer that can query a detector learns around it; differs: there the optimizer is an attacker scoring a defense"}
---
A detector used to watch for misbehavior stays out of the reward and out of selection. Once optimized against, it stops seeing what it was built to catch; keep it as an alarm checked against held-out ground truth.

## Implementations
- notes/items/arxiv-org-abs-2503-11926.md: a reasoning monitor put into the reward, or used to reject samples until it accepts, taught a coding agent to hide reward hacks; the authors' only remedy is held-out ground truth
- notes/items/arxiv-org-abs-2503-11926.md: patching only monitor-flagged environment holes is a slow selection toward hacks the monitor cannot see (not yet observed)

## History
- 2026-11-16 b9: created from the CoT monitoring paper; no idea covered optimizing against the detector; monitor-pressure-hides-hacks and cot-monitor-recall attached
- 2026-11-16 b9: overlaps relation to test-defenses-against-adaptive-attackers; rl-attacker-games-rater (evidence+) attached from The Attacker Moves Second; statement unchanged
- 2026-11-16 f-b9: rl-attacker-games-rater detached and moved to search-on-denser-proxy as evidence- (verifier b9: the gamed rater was the objective, not a misbehavior detector); statement unchanged
