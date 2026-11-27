---
name: Put a harness change live in stages, with a way back
aliases: [shadow rollout, staged rollout and rollback]
kind: process
parent: null
theme: improving-the-harness
io: {input: an accepted harness change, operation: "run it in shadow beside the current version, promote it on real-session numbers, watch a guard metric and roll back on regression", output: "the change active, or rolled back"}
hubs:
  - {hub: self-improvement-stalls, role: primary}
relations:
  - {to: select-changes-with-the-deployed-agent, type: overlaps, why: "shared: a change is confirmed by the deployed agent's own runs; differs: that one says whose runs pick a change, this one how an accepted change goes live and comes back out"}
  - {to: "compare-like-windows", type: "supports", why: "live numbers behind a promotion are interpreted with suitable comparisons or qualified conclusions, while required promotion checks remain binding"}
---
Put a harness change live in stages: run it in shadow, logged while the current version acts, promote it only on numbers from real sessions, and roll back when a guard metric such as corrections or tool errors worsens.

## Implementations
- notes/items/gh-icyaaaww-dsh-soul.md: an adopted change goes live as shadow, is promoted after verification on real tasks, and rolls back when corrections, incomplete turns or tool errors rise (unmeasured)
- bound: sources/repos/NousResearch__hermes-agent.md: a shipped self-improving agent writes skills live by default, background review included, with no stage; approving each skill write is opt-in, suggested for small models that misjudge what they learned and for secure environments (unmeasured)
- bound: sources/repos/sjarmak__engineering-reliable-coding-agents.md: promotion on live numbers needs enough traffic, an experiment platform and safeguards for exposed users; short or small staged windows may miss long-horizon and feedback-loop effects that grow with scale (unmeasured, directional evidence)
- bound: sources/web/engineering-atspotify-com-2026-11-when-can-you-ship-on-offline-evals-alone.md: offline evals alone can carry a ship decision under strong assumptions, a large homogeneous pool of paired offline and online effects for that kind of change; cases in between still go to an A/B test (stated condition)

## History
- 2026-11-19 b168: created by the promotion pass (theme gap: staged rollout and rollback) from unmeasured techniques filed under six ideas; no stored finding measures a rollback catching a regression
- 2026-11-23 b181: bound line from the Hermes Agent repo study (skill writes live by default, approval gate opt-in under named conditions); statement unchanged
- 2026-11-24 b182: bound line from the engineering-reliable-coding-agents repo study; spotify-rollbacks-from-secondary-metrics attached as evidence+; statement unchanged
- 2026-11-24 b183: bound line from Spotify Engineering's post on shipping on offline evals alone; ab-liking-promoted-sycophantic-update (evidence-) and postmortem-change-passed-evals-regressed-live and eval-gate-sent-every-change-to-ab (evidence+) and completion-offline-online-r06-ab-confirmed (mixed) attached; statement unchanged
- 2026-11-27 evaluation closeout: relation why (to compare-like-windows) revised per evaluation/7 (sources/owner/2026-11-27-walkthrough-evaluation-7-attribution-and-cost.md; review/evaluation-7-metadata-2026-11-27.json); Atlas recording at the evaluation theme closeout.
