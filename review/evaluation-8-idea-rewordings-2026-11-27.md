# evaluation/8: governing-idea rewordings and metadata inventory (2026-11-27)
Drafts for the reviewer's review, not applied or filed. Source: sources/owner/2026-11-27-walkthrough-evaluation-8-real-use-and-human-effort.md (owner answer "Agreed"). Signed ideas go through ./sb propose and owner acceptance at the evaluation theme closeout; unsigned ones are direct statement edits with History then. Signed records, all 50 live decision bundles and the agreement cache are unchanged now. Metadata fields are in review/evaluation-8-metadata-2026-11-27.json only (not repeated here).

## measure-oversight-in-deployment (process; no direct record)
- Conflict: its statement prescribes sampled deployed traffic, model labels and telemetry; evaluation/8 uses existing records, observation, code, human judgment or validated labels as appropriate, with no compulsory classifier, and distinguishes approvals, interventions and outcomes from proxies.
- Current (37 words): "Pre-deployment evals do not show how much autonomy people actually give agents or how they oversee them. Measure that from sampled deployed traffic, with model labels checked against human grades and plain telemetry wherever code can count."
- Draft (31 words): "Pre-deployment tests alone do not show how people delegate to or oversee agents. Measure that from relevant use, with records, observation or validated labels, distinguishing approvals, interventions and outcomes from proxies."
- Display name: unchanged ("Measure how people oversee agents in deployment, not only before it").
- Path: direct statement edit with History at the evaluation theme closeout.

## measure-tool-benefit-not-perceived (principle; no direct record)
- Conflict: its statement makes randomized timing the only measure and dismisses asking users; evaluation/8 accepts justified comparisons and existing evidence for limited conclusions, and treats reports as legitimate evidence of experience, distinct from measured savings.
- Current (36 words): "Whether an AI tool speeds up its users is measured, not asked: randomize tasks between with and without it, and time them. Users' own sense of benefit can be wrong in sign and survive the experience."
- Draft (34 words): "Whether an AI tool speeds up its users needs a credible comparison; randomized comparisons are one option, other justified comparisons another. Reports are evidence of experience, but perceived speed-ups can be wrong in sign."
- Display name: "Measure whether an AI tool helps; do not take perceived speed-ups as measured" (slug kept; current "Measure whether an AI tool helps; do not ask its users").
- Path: direct statement edit with History at the evaluation theme closeout.

## deployed-labelling-pipeline (technique; no direct record)
- Conflict: its statement presents one vendor's model-labelling, clustering and telemetry pipeline as the method; evaluation/8 requires no compulsory classifier or clustering system, and validation must cover consequential rare cases.
- Current (39 words): "A model fills a fixed form per sampled item (autonomy, risk, reversibility, human in the loop); items are clustered, small clusters dropped for privacy, labels are checked on staff-graded samples, and turn duration and approval rates come from telemetry."
- Draft (35 words): "One option for deployed traffic: a model fills a fixed form per sampled item (autonomy, risk, reversibility, human in the loop), checked against credible references including relevant important rare cases; clustering and telemetry are optional."
- Display name: "Label sampled deployed traffic and validate the labels, where labelling fits" (slug kept; current "Label sampled deployed traffic, cluster it, validate the labels").
- Path: direct statement edit with History at the evaluation theme closeout.

## randomize-per-task-with-forecast-covariate (technique; no direct record)
- Conflict: its statement prescribes per-task randomization with a log-time regression; evaluation/8 uses randomized comparisons where suitable and feasible, makes no design mandatory, and accounts for learning and carryover.
- Current (39 words): "Randomize the tool per task, so each person is their own control; before the flip, have them forecast the time without the tool, and regress log time on the treatment flag with the log forecast as a difficulty covariate."
- Draft (34 words): "Where randomizing a tool per task is suitable, each person can serve as their own control, with a pre-flip forecast of time without the tool as a difficulty covariate. Account for carryover and compliance."
- Display name: "Randomize per task where suitable, using the person's time forecast as a covariate" (slug kept; current "Randomize per task and use the person's own time forecast as a covariate").
- Path: direct statement edit with History at the evaluation theme closeout.

## transcript-time-savings-upper-bound (technique; no direct record)
- Conflict: its statement reads the transcript ratio as a soft upper bound; evaluation/8 and the preread treat it as an exploratory estimate under assumptions, not a guaranteed bound or measured causal gain.
- Current (38 words): "Bound a coding agent's time savings from real usage transcripts: an LLM judge estimates each task's time without AI, active time sums 10-minute windows holding a user-typed message, and the ratio is read as a soft upper bound."
- Draft (37 words): "One exploratory estimate of time saved from real transcripts: a model judges each task's no-AI time, with message windows as a proxy for active time. The ratio is an estimate under assumptions that can omit unlogged work."
- Display name: "Estimate a coding agent's time savings from real usage transcripts with a judged no-AI time" (slug kept; current "Bound a coding agent's time savings from real usage transcripts with a judged no-AI time").
- Path: direct statement edit with History at the evaluation theme closeout.

## llm-assist-no-gain-in-inspection (finding; no direct record)
- Conflict: its statement says the model had no effect on severity classification or duration; evaluation/8 and the preread note that failure to detect a difference, or overlapping separate intervals, does not establish equivalence.
- Current (32 words): "In a crossover experiment, novice requirement inspectors scored about 8% higher detection F1 without the model, with overlapping 95% credibility intervals; the model had no effect on severity classification or task duration."
- Draft (32 words): "In a crossover experiment, 34 novice requirement inspectors scored about 8% higher detection F1 without the model, with overlapping 95% credibility intervals; no effect on severity classification or task duration was detected."
- Display name: "Novice inspectors scored higher detection F1 without chat help in one small study" (slug kept; current "Chat-model help gave novice inspectors no detection gain").
- Path: direct statement edit with History at the evaluation theme closeout.

## Summary table
| Slug | Kind | Record | Current words | Draft words | Display name after |
|---|---|---|---|---|---|
| measure-oversight-in-deployment | process | no direct record | 37 | 31 | unchanged |
| measure-tool-benefit-not-perceived | principle | no direct record | 36 | 34 | Measure whether an AI tool helps; do not take perceived speed-ups as measured |
| deployed-labelling-pipeline | technique | no direct record | 39 | 35 | Label sampled deployed traffic and validate the labels, where labelling fits |
| randomize-per-task-with-forecast-covariate | technique | no direct record | 39 | 34 | Randomize per task where suitable, using the person's time forecast as a covariate |
| transcript-time-savings-upper-bound | technique | no direct record | 38 | 37 | Estimate a coding agent's time savings from real usage transcripts with a judged no-AI time |
| llm-assist-no-gain-in-inspection | finding | no direct record | 32 | 32 | Novice inspectors scored higher detection F1 without chat help in one small study |

## Scope and reconciliation
- Scope: evaluation/8's bundle holds 9 items, all read completely for this inventory: both ideas (frontmatter, relations, io and every incoming relation with reason text), the four findings and the three techniques. The neighbouring ideas whose reasons are queued were read for those relation fields only. Source notes remain historical evidence.
- Direct records: both governing ideas are unsigned, and every draft and metadata field here is a direct edit with History at the closeout; no item here carries a READ record.
- Not drafted (compatible): agent-only-session-share-rose and ai-allowed-issues-took-longer report scoped observations as such. review-bot-slowed-closure's statement reports an uncontrolled before-and-after observation; only its causal name is queued.
- Incoming relations: close-the-production-loop (improving-the-harness/1, pending), judge-review-surface-by-reviewer-accuracy (review-surface/5, pending) and choose-the-work-mode (map/1) carry reasons that dismiss recall or reports, make timed speed the measure, or exclude felt speed outright; their reason fields only are queued, their neighbouring policy untouched and the pending policies not approved. measure-oversight-in-deployment's io parses with a stray key (an unquoted comma split its output); it is queued as one canonical typed io object, before as parsed and after with the full intended output.
- review-surface/5: the conflict recorded in evaluation/8's Open section is resolved by explanation in both decisions' Open and History sections; review-surface/5's policy, check and frontmatter are unchanged and not approved.
- Overlap with earlier queues: no slug and field here appears in the evaluation/1 to /7 drafts or metadata, which are unchanged.
- Title rename: evaluation/6 and /7 each had one citation of the old evaluation/8 title, updated to the new text with a History line; their policies are unchanged.

## Bundle impacts (agreed decision records whose bundle holds a changed item)
- decision:map/1: choose-the-work-mode (statement unchanged; bundle refresh queued for the evaluation theme closeout)

## JSON (drafts)
```json
[
 {
  "slug": "measure-oversight-in-deployment",
  "draft": "Pre-deployment tests alone do not show how people delegate to or oversee agents. Measure that from relevant use, with records, observation or validated labels, distinguishing approvals, interventions and outcomes from proxies.",
  "display_name": null
 },
 {
  "slug": "measure-tool-benefit-not-perceived",
  "draft": "Whether an AI tool speeds up its users needs a credible comparison; randomized comparisons are one option, other justified comparisons another. Reports are evidence of experience, but perceived speed-ups can be wrong in sign.",
  "display_name": "Measure whether an AI tool helps; do not take perceived speed-ups as measured"
 },
 {
  "slug": "deployed-labelling-pipeline",
  "draft": "One option for deployed traffic: a model fills a fixed form per sampled item (autonomy, risk, reversibility, human in the loop), checked against credible references including relevant important rare cases; clustering and telemetry are optional.",
  "display_name": "Label sampled deployed traffic and validate the labels, where labelling fits"
 },
 {
  "slug": "randomize-per-task-with-forecast-covariate",
  "draft": "Where randomizing a tool per task is suitable, each person can serve as their own control, with a pre-flip forecast of time without the tool as a difficulty covariate. Account for carryover and compliance.",
  "display_name": "Randomize per task where suitable, using the person's time forecast as a covariate"
 },
 {
  "slug": "transcript-time-savings-upper-bound",
  "draft": "One exploratory estimate of time saved from real transcripts: a model judges each task's no-AI time, with message windows as a proxy for active time. The ratio is an estimate under assumptions that can omit unlogged work.",
  "display_name": "Estimate a coding agent's time savings from real usage transcripts with a judged no-AI time"
 },
 {
  "slug": "llm-assist-no-gain-in-inspection",
  "draft": "In a crossover experiment, 34 novice requirement inspectors scored about 8% higher detection F1 without the model, with overlapping 95% credibility intervals; no effect on severity classification or task duration was detected.",
  "display_name": "Novice inspectors scored higher detection F1 without chat help in one small study"
 }
]
```

## Closeout queue (reviewer-accepted 2026-11-27 at dfe54897; review/codex-review/evaluation-8-audit-2026-11-27.md)
- Accepted as unapplied candidates: the 6 drafts above, with their display names, and the 8 typed metadata entries in review/evaluation-8-metadata-2026-11-27.json (including the canonical io-object repair of measure-oversight-in-deployment).
- Signed: none. Direct edits with History (6): measure-oversight-in-deployment, measure-tool-benefit-not-perceived, deployed-labelling-pipeline, randomize-per-task-with-forecast-covariate, transcript-time-savings-upper-bound, llm-assist-no-gain-in-inspection.
- Bundle refresh from evaluation/8: decision:map/1 (choose-the-work-mode relation reason only; statement unchanged). Cumulative evaluation queue: 108 drafts, 68 unique metadata fields and five bundle refreshes (context-engineering/4, agent-memory/1, agent-memory/3, harness-engineering/6, map/1).
