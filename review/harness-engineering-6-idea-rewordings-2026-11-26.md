# Harness engineering/6: faithful rewordings of its governing ideas (drafts for review, 2026-11-26)
Source: sources/owner/2026-11-26-walkthrough-harness-engineering-6-models-effort-and-limits.md (owner answer "Yes"), which replaced the strongest-model default, mandatory fixed effort without a validated router, the successful-run percentile rule, alert-only use of estimates and the blanket claim that late work has no value. These drafts only implement that answer, for actual conflicts only (the model-mix wording follows the reviewer's correction): one signed replacement and six unsigned ones. Nothing is filed or applied: concepts/ and consumption/ are unchanged during the decision's review. Each statement is kept under the 40-word cap.

## match-compute-to-difficulty (signed; conflict: one fixed method called wasteful; per-task choice required)
- Current signed record: consumption/agreed.json, agreed 2026-11-18T14:49:57.330Z; also in every Atlas pull snapshot.
- Current statement: "The best way to spend extra inference compute (parallel samples, search against a verifier, sequential revision) depends on how hard the task is for that model. One fixed method wastes budget; estimate difficulty on unseen tasks and choose per task."
- Draft wording (40 words): "The best way to spend extra inference compute (parallel samples, verifier search, sequential revision) can depend on how hard the task is for that model. Use a fixed method or per-task choice by which earns its cost on representative work."
- Display name: "Spend inference compute by what earns its cost" (slug kept).
- Path at closeout: file with ./sb propose, publish so the page shows it, record the owner-accepted proposal decision and the idea's state (guarded by its current version), export, and pull so the statement is replaced with a History line; the old statement stays in log.jsonl, the snapshots and git history.

## size-the-step-cap (no direct record, not yet covered by any agreed bundle; conflict: successful runs only; no default allowed)
- Current statement: "Set an agent's step cap from the step counts its successful runs of the task need, not a default: a cap below that need decides the result, while one far above it mostly adds cost."
- Draft wording (40 words): "Fit an agent's step cap to the task, stakes and budget, learning from successful, failed and capped runs: a cap below the need decides the result, and one far above mostly adds cost. With sparse evidence, use a provisional cap."
- Display name: "Fit the step cap to the task, learning from all runs" (slug kept).
- Path at closeout: direct statement edit with a History line (the store's path for unsigned ideas), before the decision bundle is planned.

## deliver-before-the-human-acts (no direct record, not yet covered by any agreed bundle; conflict: value only before the person acts)
- Current statement: "An automated fix or answer for a person has value only if it arrives before they start doing the work themselves. Measure how soon they act after the trigger, and keep the agent's latency under it."
- Draft wording (35 words): "Set an automated fix's response-time goal by when its result stays useful, including slow cases; a later result is not automatically worthless. Keep required checks under time pressure, and report delays or labelled suggestions honestly."
- Display name: "Set response time by when the result stays useful" (slug kept).
- Path at closeout: direct statement edit with a History line (the store's path for unsigned ideas), before the decision bundle is planned.

## mix-models-only-of-comparable-quality (no direct record, not yet covered by any agreed bundle; conflict: mixing allowed only at comparable quality)
- Current statement: "Combine different models in one system, by aggregating their outputs or switching per step, only when they are of comparable quality; a weaker member pulls the result down, so otherwise sample the best model repeatedly."
- Draft wording (39 words): "Different models can be combined in one system, by aggregating outputs or switching per step; a weaker member can pull the result down. Judge the combination on representative work against suitable simpler alternatives, such as repeatedly sampling one model."
- Display name: "Judge a model mix as a combination" (slug kept).
- Path at closeout: direct statement edit with a History line (the store's path for unsigned ideas), before the decision bundle is planned.

## alternate-comparable-models-per-step (no direct record, not yet covered by any agreed bundle; narrow: a one-benchmark result stated as general, implying matched strength)
- Current statement: "Switching between two models of similar strength across the steps of one agent run can score above either alone; pairing models far apart in strength lands between them, in score and cost."
- Draft wording (35 words): "Switching between two models of similar strength across one agent run's steps scored above either alone on one coding benchmark; a pair far apart in strength landed between them. Judge any pairing as a combination."
- Display name: "Switching models per step can beat either alone" (slug kept).
- Path at closeout: direct statement edit with a History line (the store's path for unsigned ideas), before the decision bundle is planned.

## overlap-tool-work-with-generation (no direct record, not yet covered by any agreed bundle; conflict: harmlessness alone, without authorization)
- Current statement: "Overlap tool calls with model generation instead of making each wait for the other. Start a call the model has not yet confirmed only when running it early, wrongly or never used does no harm."
- Draft wording (37 words): "Overlap tool calls with model generation when the expected benefit justifies the total cost. Start an unconfirmed call only when it is already authorized and safe even if never used; read-only or reversible alone is not enough."
- Display name: "Overlap tool work with generation only when authorized and safe" (slug kept).
- Path at closeout: direct statement edit with a History line (the store's path for unsigned ideas), before the decision bundle is planned.

## send-pre-turn-questions-at-arrival (no direct record, not yet covered by any agreed bundle; narrow: a mandate without the benefit-versus-cost condition)
- Current statement: "When several independent model questions must be answered before an agent's turn, send them all when the message arrives and count every wait from that arrival, so the pre-turn delay is the slowest question, not the sum."
- Draft wording (38 words): "When several independent model questions must be answered before an agent's turn, sending them together on arrival can cut the delay to the slowest one; do it when the benefit justifies the cost, counting every wait from arrival."
- Display name: "Independent pre-turn questions can go out together on arrival" (slug kept).
- Path at closeout: direct statement edit with a History line (the store's path for unsigned ideas), before the decision bundle is planned.

## Compatible, unchanged
- agent-predicts-own-remaining-cost: signed 2026-11-18T16:31:28.714Z; the agent forecasts and alerts; it does not make an estimate a permission or a proof of impossibility, and the decision allows more (allocating or finishing early inside the limits) without contradicting it.
- small-model-for-narrow-helpers: a can-often claim with sizing per role; downstream checking comes from the decision.
- coverage-then-selection: matches the decision's split between generating and choosing, and its rejection of oracle picks.
- helper-family-need-not-match: matches the decision's combination rule.
- working-time-limit-needs-clock-limit: matches "working-time allowances alone do not bound elapsed time".
- learn-provider-limits-from-responses: an accepted request only raises a lower bound on the provider's limit; it is not about protected caps.
- warm-cache-only-when-it-pays: a benefit-versus-cost condition, as the decision requires.

## Closeout queue
- The reviewer accepted all seven drafts as faithful implementation (review/codex-review/harness-engineering-6-audit-2026-11-26.md); all seven are queued for the theme closeout: match-compute-to-difficulty through an owner-accepted rewording proposal and pull (signed), and size-the-step-cap, deliver-before-the-human-acts, mix-models-only-of-comparable-quality, alternate-comparable-models-per-step, overlap-tool-work-with-generation and send-pre-turn-questions-at-arrival through direct statement edits with History lines (unsigned), before final bundling. The seven compatible ideas above stay unchanged. Nothing is applied now.
