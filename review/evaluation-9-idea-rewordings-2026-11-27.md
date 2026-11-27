# evaluation/9: governing-idea rewordings and metadata inventory (2026-11-27)
Drafts for the reviewer's review, not applied or filed. Source: sources/owner/2026-11-27-walkthrough-evaluation-9-recovery-and-handoff.md (owner answer "Yes"). Signed ideas go through ./sb propose and owner acceptance at the evaluation theme closeout; unsigned ones are direct statement edits with History then. Signed records, all 50 live decision bundles and the agreement cache are unchanged now. Metadata fields are in review/evaluation-9-metadata-2026-11-27.json only (not repeated here).

## plant-a-fault-to-run-the-recovery-path (pattern; no direct record)
- Conflict: its statement assumes a capable agent usually passes first time and prescribes a planted fault hidden from the agent; evaluation/9 reuses adequate existing evidence, tests important rare paths as needed, allows any valid controlled condition and credits whichever component recovered.
- Current (35 words): "A capable agent usually passes on its first try, so its verify-and-fix path rarely runs. To test that path, plant a plausible fault the agent will not notice while working but the check will catch."
- Draft (36 words): "Recovery paths that ordinary runs seldom reach may need targeted tests. A controlled fault, interruption or saved state can exercise the response, stating the expected repair, retry, safe stop or escalation and crediting whichever component recovered."
- Display name: "Exercise rarely reached recovery paths under controlled conditions" (slug kept; current "Plant a fault to run the recovery path").
- Path: direct statement edit with History at the evaluation theme closeout.

## score-resumption-after-handoff (principle; no direct record)
- Conflict: its statement scores only what a successor agent must rediscover, beside uninterrupted solve rate; evaluation/9 judges useful continuation, bounded outcomes and corrected mistakes for any successor, counts continuity costs, and compares with uninterrupted runs only where that answers the claim.
- Current (37 words): "Score how much a successor agent must rediscover when it takes over a half-done task, beside the solve rate of uninterrupted runs. Real work is paused and handed over, and that cost is invisible to single-run scores."
- Draft (38 words): "When work is paused or handed over, judge whether it finishes correctly or stops appropriately, keeping useful progress and constraints and correcting earlier mistakes, and count rediscovery and handoff cost. Compare uninterrupted runs where that answers the claim."
- Display name: "Score useful continuation and its cost after a handoff" (slug kept; current "Score what a successor agent must rediscover").
- Path: direct statement edit with History at the evaluation theme closeout.

## clean-continuation-by-diff-equality (technique; no direct record)
- Conflict: its statement defines a clean takeover by an unchanged diff; evaluation/9 says an identical final diff is neither required nor proof of success, and necessary changes are not failed handoffs.
- Current (32 words): "Count a successor's takeover as a clean continuation only if validation passes, its final diff equals the diff at the handoff point, and only source files changed; record diff sizes beside it."
- Draft (34 words): "As a narrow diagnostic, record whether a successor kept the handoff diff, changed only source files and passed validation, with diff sizes. An unchanged diff is neither required for nor proof of useful continuation."
- Display name: "Record whether a takeover kept the handoff diff, as a narrow diagnostic" (slug kept; current "Count a takeover as clean only if it kept the handoff diff and passed").
- Path: direct statement edit with History at the evaluation theme closeout.

## fixed-failure-scenario-not-random-injection (technique; no direct record)
- Conflict: its statement gives fixed scenarios precedence over stochastic injection; evaluation/9 allows fixed scenarios and controlled random variation, accounting for conditions and variation, with no injection method mandatory.
- Current (40 words): "Assign each failure episode a fixed, deterministic failure scenario that takes precedence over stochastic injection, since random failures can conflate recovery-policy quality with environment luck: a transient failure that vanishes on the next call may make indiscriminate retrying look robust."
- Draft (32 words): "Fixed, deterministic failure scenarios can keep environment luck from passing for recovery-policy quality, since a vanishing transient failure can flatter retrying. Controlled random variation is also valid when conditions are accounted for."
- Display name: "Use fixed failure scenarios where luck could pass for recovery" (slug kept; current "Give each failure episode a fixed, deterministic scenario rather than random fault injection").
- Path: direct statement edit with History at the evaluation theme closeout.

## handoff-packet-excludes-later-events (technique; no direct record)
- Conflict: its statement fixes 80 events, 1200-character clipping and patch placeholders; evaluation/9 keeps the no-leakage boundary but requires no fixed summary length, event limit or full trace.
- Current (35 words): "Build the evidence packet a handoff summarizer reads in code: the last 80 events before the handoff point, each clipped to 1200 characters, patch text replaced by a placeholder, and no event after the handoff."
- Draft (32 words): "Build a handoff summarizer's packet in code from what was available at the handoff, excluding later events. Event counts, clipping and patch handling are stated choices; mark omissions and keep needed detail."
- Display name: unchanged ("Build the handoff summarizer's packet in code, bounded at the handoff").
- Path: direct statement edit with History at the evaluation theme closeout.

## score-recovery-only-where-fault-fired (technique; no direct record)
- Conflict: its statement excludes untriggered tasks so the robustness score counts only exposed runs; evaluation/9 reports untriggered, invalid and missing cases distinctly and does not let an exposed subset establish overall robustness.
- Current (33 words): "After a fault-injection run, check the trace for a fault event; if none fired, mark the task untriggered and exclude it, so the robustness score counts only runs that actually met the fault."
- Draft (31 words): "After a fault-injection run, check the trace for a fault event and mark untriggered cases. An exposed-case recovery score answers a narrower question; report untriggered cases and overall outcomes beside it."
- Display name: "Score recovery where the fault fired, reporting the rest" (slug kept; current "Score recovery only on runs where the planted fault fired").
- Path: direct statement edit with History at the evaluation theme closeout.

## handoff-points-by-observable-events (technique; no direct record)
- Conflict: its statement fixes three handoff points from one coding setting (after the first source edit, first validation result and first edit after a failure); evaluation/9 covers transfers to agents, people and new sessions, keeping the no-leakage boundary without requiring the same events.
- Current (32 words): "Pick handoff points from observable events in the run, not from the gold patch: after the first source edit, after the first validation result, and after the first edit following a failure."
- Draft (34 words): "Choose handoff points from observable events relevant to the continuity being tested, such as a source edit, validation result or attempted repair. Do not choose using a later gold patch or outcome unavailable then."
- Display name: unchanged ("Place handoff points at observable events").
- Path: direct statement edit with History at the evaluation theme closeout.

## Summary table
| Slug | Kind | Record | Current words | Draft words | Display name after |
|---|---|---|---|---|---|
| plant-a-fault-to-run-the-recovery-path | pattern | no direct record | 35 | 36 | Exercise rarely reached recovery paths under controlled conditions |
| score-resumption-after-handoff | principle | no direct record | 37 | 38 | Score useful continuation and its cost after a handoff |
| clean-continuation-by-diff-equality | technique | no direct record | 32 | 34 | Record whether a takeover kept the handoff diff, as a narrow diagnostic |
| fixed-failure-scenario-not-random-injection | technique | no direct record | 40 | 32 | Use fixed failure scenarios where luck could pass for recovery |
| handoff-packet-excludes-later-events | technique | no direct record | 35 | 32 | unchanged |
| score-recovery-only-where-fault-fired | technique | no direct record | 33 | 31 | Score recovery where the fault fired, reporting the rest |
| handoff-points-by-observable-events | technique | no direct record | 32 | 34 | unchanged |

## Scope and reconciliation
- Scope: evaluation/9's bundle holds 16 items, all read completely for this inventory: both ideas (frontmatter, relations and incoming relations; neither has an active incoming relation), nine findings and five techniques. Source notes remain historical evidence.
- Direct records: both governing ideas are unsigned, and every draft and metadata field here is a direct edit with History at the closeout; no item here carries a READ record.
- Not drafted (compatible): the nine findings, which report scoped study results, several with attributed conclusions (llm-api-fault-drops-varied-by-system states the authors' implementation reading as theirs).
- score-resumption-after-handoff's relation to share-full-traces-between-agents is compatible (it says how a trace's value shows up, not that a full trace is required) and is not queued.
- Overlap with earlier queues: no slug and field here appears in the evaluation/1 to /8 drafts or metadata, which are unchanged; cost-beside-accuracy's own statement is queued under evaluation/7, a different item from the relation field here.
- Title rename: evaluation/1, /7 and /8 each had one citation of the old evaluation/9 title, updated to the new text with a History line; their policies are unchanged.

## Bundle impacts (agreed decision records whose bundle holds a changed item)
- none

## JSON (drafts)
```json
[
 {
  "slug": "plant-a-fault-to-run-the-recovery-path",
  "draft": "Recovery paths that ordinary runs seldom reach may need targeted tests. A controlled fault, interruption or saved state can exercise the response, stating the expected repair, retry, safe stop or escalation and crediting whichever component recovered.",
  "display_name": "Exercise rarely reached recovery paths under controlled conditions"
 },
 {
  "slug": "score-resumption-after-handoff",
  "draft": "When work is paused or handed over, judge whether it finishes correctly or stops appropriately, keeping useful progress and constraints and correcting earlier mistakes, and count rediscovery and handoff cost. Compare uninterrupted runs where that answers the claim.",
  "display_name": "Score useful continuation and its cost after a handoff"
 },
 {
  "slug": "clean-continuation-by-diff-equality",
  "draft": "As a narrow diagnostic, record whether a successor kept the handoff diff, changed only source files and passed validation, with diff sizes. An unchanged diff is neither required for nor proof of useful continuation.",
  "display_name": "Record whether a takeover kept the handoff diff, as a narrow diagnostic"
 },
 {
  "slug": "fixed-failure-scenario-not-random-injection",
  "draft": "Fixed, deterministic failure scenarios can keep environment luck from passing for recovery-policy quality, since a vanishing transient failure can flatter retrying. Controlled random variation is also valid when conditions are accounted for.",
  "display_name": "Use fixed failure scenarios where luck could pass for recovery"
 },
 {
  "slug": "handoff-packet-excludes-later-events",
  "draft": "Build a handoff summarizer's packet in code from what was available at the handoff, excluding later events. Event counts, clipping and patch handling are stated choices; mark omissions and keep needed detail.",
  "display_name": null
 },
 {
  "slug": "score-recovery-only-where-fault-fired",
  "draft": "After a fault-injection run, check the trace for a fault event and mark untriggered cases. An exposed-case recovery score answers a narrower question; report untriggered cases and overall outcomes beside it.",
  "display_name": "Score recovery where the fault fired, reporting the rest"
 },
 {
  "slug": "handoff-points-by-observable-events",
  "draft": "Choose handoff points from observable events relevant to the continuity being tested, such as a source edit, validation result or attempted repair. Do not choose using a later gold patch or outcome unavailable then.",
  "display_name": null
 }
]
```

## Closeout queue (reviewer-accepted 2026-11-27 at e78c306c; review/codex-review/evaluation-9-audit-2026-11-27.md)
- Accepted as unapplied candidates: the 7 drafts above, with their display names, and the 1 typed metadata entry in review/evaluation-9-metadata-2026-11-27.json.
- Signed: none. Direct edits with History (7): plant-a-fault-to-run-the-recovery-path, score-resumption-after-handoff, clean-continuation-by-diff-equality, fixed-failure-scenario-not-random-injection, handoff-packet-excludes-later-events, score-recovery-only-where-fault-fired, handoff-points-by-observable-events.
- No bundle refresh from evaluation/9. Cumulative evaluation queue: 115 drafts and 69 queued metadata fields (68 applied; the evaluation/5 entry on the dropped own-benchmark-errors-flatter concept is excluded from the canonical closeout set), with five bundle refreshes (context-engineering/4, agent-memory/1, agent-memory/3, harness-engineering/6, map/1).
