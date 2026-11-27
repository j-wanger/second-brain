# improving-the-harness/7: governing-idea rewordings and metadata inventory (2026-11-27)
Drafts for the reviewer's review, not applied or filed. Source: sources/owner/2026-11-27-walkthrough-improving-the-harness-7-rollout-and-recovery.md (owner answer "Yes"). Targets are the active items in Coverage().items. Signed status is read from each item's direct record (state agreed and text matching). No item here is currently signed; all are direct statement edits with History at the improving-the-harness theme closeout. Signed and READ records, all live decision bundles, the agreement cache and the improving-the-harness/1 to /6 queues are unchanged; one /1 queued after-value is superseded sequentially below, its bytes kept. Metadata fields are in review/improving-the-harness-7-metadata-2026-11-27.json only. Before values: every entry's "before" is the live text in the repository now (live-before). The one superseding entry also names improving-the-harness/1's queued after-value (post-/1-before), the value it actually replaces when applied in order after /1. The shadow-note entry's "before" is the live Notes line, which /1 does not change (/1 replaces only the capture note), so its live-before and post-/1-before are identical.

## stage-harness-change-live (idea; no direct record; concepts/stage-harness-change-live.md)
- Conflict: its statement makes shadow first, promotion on real-session numbers and rollback on a guard metric the sequence; improving-the-harness/7 chooses the simplest rollout that adequately manages the consequences, with no mandatory shadow batch, traffic minimum, A/B test or automatic rollback for every edit.
- Current (39 words): "Put a harness change live in stages: run it in shadow, logged while the current version acts, promote it only on numbers from real sessions, and roll back when a guard metric such as corrections or tool errors worsens."
- Draft (38 words): "Put an accepted harness change into use through the authorized path by the simplest rollout that manages its consequences, such as direct use with outcome checks, shadow, limited exposure or gradual expansion, with a usable stop and recovery."
- Display name: "Put a harness change into use proportionately, with usable stop and recovery" (slug kept; current "Put a harness change live in stages, with a way back")
- Path: direct statement edit with History at the theme closeout.

## check-own-instructions-current (idea; no direct record; concepts/check-own-instructions-current.md)
- Conflict: its statement stops a long-lived agent whenever a newer version is published; improving-the-harness/7 says a newer publication does not automatically supersede an admitted version, and work stops or is constrained only when its version is no longer permitted for it.
- Current (35 words): "A long-lived agent checks at each cycle start whether the instructions it runs have been superseded; if a newer version is published, it stops without acting, so it can be relaunched on the current one."
- Draft (38 words): "A long-lived agent checks where it matters whether the instructions it runs are still permitted for its work; if not, it stops or constrains that work until brought current, while a merely newer publication need not stop it."
- Display name: "A long-lived agent checks its instructions are still permitted for its work" (slug kept; current "A long-lived agent stops when its own instructions are superseded")
- Path: direct statement edit with History at the theme closeout.

## roll-back-to-shadow-before-kill-switch (technique; no direct record; evidence/roll-back-to-shadow-before-kill-switch.md)
- Conflict: its statement makes a shadow fallback and a fixed 2-minute wait the stop sequence; improving-the-harness/7 requires no shadow fallback or fixed wait before a necessary stop.
- Current (40 words): "When a guard metric crosses its trigger (send p95 more than 5% over baseline), first drop the change to shadow mode, which keeps its trace data; if the metric is still elevated after 2 minutes, use the full kill switch."
- Draft (37 words): "When a guard metric crosses its trigger (send p95 more than 5% over baseline), one supervisor first drops the change to shadow mode, keeping trace data, then uses the kill switch if still elevated after 2 minutes."
- Display name: "One supervisor rolls back to shadow first, then the kill switch" (slug kept; current "Roll back to shadow first, then the kill switch")
- Path: direct statement edit with History at the theme closeout.

## serve-new-while-old-runs-for-comparison (technique; no direct record; evidence/serve-new-while-old-runs-for-comparison.md)
- Conflict: its statement prescribes a compare stage with fixed gates; improving-the-harness/7 treats stages as options chosen by consequences.
- Current (38 words): "Between shadow and cutover, add a compare stage: once shadow metrics pass fixed gates (equivalent results at least 75%, new-path errors under 1%, overlap at least 70%), users get new results while the old path runs, divergence logged."
- Draft (40 words): "One rollout adds a compare stage between shadow and cutover: once shadow metrics pass its gates (equivalent results at least 75%, new-path errors under 1%, overlap at least 70%), users get new results while the old path runs, divergence logged."
- Display name: "One rollout serves the new path while the old one still runs for comparison" (slug kept; current "Serve the new path while the old one still runs for comparison")
- Path: direct statement edit with History at the theme closeout.

## canary-mode-lets-only-low-risk-effects-act (technique; no direct record; evidence/canary-mode-lets-only-low-risk-effects-act.md)
- Conflict: its statement prescribes staging by effect mode as a rule; it is one supervisor's implementation, and canary effects are real exposure.
- Current (37 words): "Stage a supervisor's go-live by the risk of its effects: shadow observes but emits nothing, canary sends only advisories and probes, and only live may force-release file reservations. Unknown or empty mode values fall back to shadow."
- Draft (37 words): "One supervisor stages go-live by the risk of its effects: shadow observes but emits nothing, canary sends only advisories and probes, and only live may force-release file reservations. Unknown or empty mode values fall back to shadow."
- Display name: "One supervisor's canary mode lets only lower-risk effects act" (slug kept; current "A canary mode lets only the low-risk effects act")
- Path: direct statement edit with History at the theme closeout.

## shadow-single-turns-canary-sessions (technique; no direct record; evidence/shadow-single-turns-canary-sessions.md)
- Conflict: its statement makes canary exposure the method for anything depending on a full session; improving-the-harness/7 allows suitable simulations, isolated tests or authorized live trials.
- Current (40 words): "A shadow run of a multi-turn agent diverges from the live conversation after the first differing response. Shadow the single-turn parts, stub or restrict tools to read-only, and rely on canary exposure for anything that depends on a full session."
- Draft (38 words): "A shadow run of a multi-turn agent diverges from the live conversation after the first differing response. One approach shadows single-turn parts with tools stubbed or read-only, and uses simulations, isolated tests or authorized canaries for whole sessions."
- Display name: "One approach shadows single-turn parts and tests whole sessions by other suitable means" (slug kept; current "For a multi-turn agent, shadow only single-turn parts with tools stubbed, and use a canary for whole-session behaviour")
- Path: direct statement edit with History at the theme closeout.

## dry-run-rule-over-history (technique; no direct record; evidence/dry-run-rule-over-history.md)
- Conflict: its statement makes a historical dry run the step before trusting a rule on live data; it checks a rule's labels, not live behavioural consequences.
- Current (25 words): "Run a new labelling rule over past records without posting or acting, and explain each label it would change, before trusting it on live data."
- Draft (24 words): "Replaying a labelling rule over past records without acting, explaining changed labels, can check its decisions before live use; live consequences need suitable evidence."
- Display name: "A labelling rule can be replayed over history before it acts" (slug kept; current "Replay a labelling rule over history before it acts")
- Path: direct statement edit with History at the theme closeout.

## decision-point-off-shadow-active (technique; no direct record; evidence/decision-point-off-shadow-active.md)
- Conflict: its statement gives every model decision point three modes and promotes only on real-session numbers; improving-the-harness/7 treats staged modes as one possible design and allows other adequate evidence. Cited by the theme; attached to stage-harness-change-live as its second home.
- Current (33 words): "Give each point where a model judge decides three modes: off, shadow (asked and logged while the host's fallback acts) and active. Promote a point to active only on numbers from real sessions."
- Draft (34 words): "One design gives each point where a model judge decides three modes: off, shadow (asked and logged while the host's fallback acts) and active, promoting a point to active on numbers from real sessions."
- Display name: "One design runs each model decision point off, shadow or active" (slug kept; current "Each model decision point runs off, shadow or active")
- Path: direct statement edit with History at the theme closeout.

## guard-metric-with-rollback (technique; no direct record; evidence/guard-metric-with-rollback.md)
- Conflict: its statement prescribes whole-population rollout with rollback on regression; it reports one team's post-trial rollout, and improving-the-harness/7 sets no universal rollout or rollback rule. Cited by the theme; attached to stage-harness-change-live as its second home.
- Current (26 words): "Roll a feature out to the whole population while monitoring safety metrics, such as time in review, beside the goal metric, and roll back on regression."
- Draft (23 words): "One team rolled a feature out to the whole population after trials, monitoring safety metrics beside its goal metric, with rollback on regression."
- Display name: "One team rolled out with a guard metric watched beside the goal metric" (slug kept; current "Roll out with a guard metric watched beside the goal metric")
- Path: direct statement edit with History at the theme closeout.

## close-the-production-loop: level B shadow note (queued, not applied; composed after improving-the-harness/1)
- Conflict: its Notes state the 2026-11-19 level B shadow batch as current; improving-the-harness/7 replaces the mandatory shadow batch. /1 kept this note for /7 (its queued History line says so); the owner source stays untouched.
- Current: "Level B changes to the system's own process (checker briefs, review wording, lint rules) run one batch in shadow, both ways, before switching; level C changes go live directly. Kept as a note, not its own idea: shadow rollout is stage-harness-change-live and which changes need it is controls-follow-cost-level, so this only sets how those apply here."
- After: "Historical, 2026-11-19 policy (rollout now under improving-the-harness/7, with no mandatory shadow batch; this note does not override it): level B process changes ran one batch in shadow, both ways, before switching; level C changes went live directly."
- Queued History line with it, applied after /1's: "2026-11-27 improving-the-harness closeout: level B shadow note marked historical per improving-the-harness/7 (sources/owner/2026-11-27-walkthrough-improving-the-harness-7-rollout-and-recovery.md; review/improving-the-harness-7-idea-rewordings-2026-11-27.md); relations to controls-follow-cost-level (superseding the value queued by improving-the-harness/1) and stage-harness-change-live revised; the owner-decision implementation line records the 2026-11-19 policy and is kept verbatim."
- Composed body: 249 counted words now, 249 after /1's statement and capture-note changes, 230 after this replacement too (cap 250). /1's statement draft, capture-note replacement and History line stay exactly as queued.

## Annotation repair (typed entry in the metadata file; source notes unchanged)
- check-own-instructions-current, spool line: a labelled policy note appended after the verbatim annotation saying such a note does not bypass admission or instruction priority; no line added or moved.

## Cap simulation (store.Doc on the drafted file; Implementations and Sources line counts unchanged)
| Item | Counted words now | After | Cap |
|---|---|---|---|
| stage-harness-change-live | 183 | 182 | 250 |
| check-own-instructions-current | 144 | 160 | 250 |
| roll-back-to-shadow-before-kill-switch | 48 | 45 | 150 |
| serve-new-while-old-runs-for-comparison | 49 | 51 | 150 |
| canary-mode-lets-only-low-risk-effects-act | 47 | 47 | 150 |
| shadow-single-turns-canary-sessions | 58 | 56 | 150 |
| dry-run-rule-over-history | 147 | 146 | 150 |
| decision-point-off-shadow-active | 65 | 66 | 150 |
| guard-metric-with-rollback | 35 | 32 | 150 |
| close-the-production-loop (/1 statement and capture note, then /7 shadow note) | 249 | 230 | 250 |

## Checked and left unchanged
- Findings stated with their settings: ab-liking-promoted-sycophantic-update, postmortem-change-passed-evals-regressed-live, spotify-rollbacks-from-secondary-metrics (secondhand, uncounted), eval-gate-sent-every-change-to-ab (illustrative gate), frozen-offline-evaluator-predicted-ab-direction, offline-love-score-tracked-ab-then-gamed, completion-offline-online-r06-ab-confirmed; unchanged.
- stage-harness-change-live's Implementations lines are bounded and labelled (unmeasured, stated condition); its relation to compare-like-windows already fits; its relation to select-changes-with-the-deployed-agent is queued by improving-the-harness/5 and stays exactly as queued. check-own-instructions-current's OpenShell line describes one implementation (unmeasured) and is kept.
- Inventory: 14 home-bundle items = 2 ideas (2 drafted), 7 findings (0 drafted), 5 techniques (all 5 drafted); plus 2 theme-cited techniques outside the home bundle, both drafted (7 technique drafts in all); all 14 preread items read in full, plus the incoming close-the-production-loop and, on the reviewer's scope addition, the theme-cited decision-point-off-shadow-active and guard-metric-with-rollback, both attached to stage-harness-change-live as a second home and so outside the 14-item home bundle.

## Summary table
| Slug | Kind | Record | Current words | Draft words | Display name after |
|---|---|---|---|---|---|
| stage-harness-change-live | idea | no direct record | 39 | 38 | Put a harness change into use proportionately, with usable stop and recovery |
| check-own-instructions-current | idea | no direct record | 35 | 38 | A long-lived agent checks its instructions are still permitted for its work |
| roll-back-to-shadow-before-kill-switch | technique | no direct record | 40 | 37 | One supervisor rolls back to shadow first, then the kill switch |
| serve-new-while-old-runs-for-comparison | technique | no direct record | 38 | 40 | One rollout serves the new path while the old one still runs for comparison |
| canary-mode-lets-only-low-risk-effects-act | technique | no direct record | 37 | 37 | One supervisor's canary mode lets only lower-risk effects act |
| shadow-single-turns-canary-sessions | technique | no direct record | 40 | 38 | One approach shadows single-turn parts and tests whole sessions by other suitable means |
| dry-run-rule-over-history | technique | no direct record | 25 | 24 | A labelling rule can be replayed over history before it acts |
| decision-point-off-shadow-active | technique | no direct record | 33 | 34 | One design runs each model decision point off, shadow or active |
| guard-metric-with-rollback | technique | no direct record | 26 | 23 | One team rolled out with a guard metric watched beside the goal metric |

## Decision text and bundle impacts at the closeout
- Item-based: decision:evaluation/3 holds guard-metric-with-rollback; decision:harness-engineering/1 holds decision-point-off-shadow-active.
- Citation refreshes: none; no other decision cites the old title. New item-based refreshes: evaluation/3, harness-engineering/1 (holding the two theme-cited techniques; their records unsigned, no proposal).
- Overlap with the improving-the-harness/1 to /6 queues: close-the-production-loop, stage-harness-change-live. close-the-production-loop: /1 queues its statement, display name, io, five relation reasons, the capture-note replacement and a History line; this queue supersedes only /1's controls-follow-cost-level after-value, sequentially and explicitly (current value, /1's queued value, next value in the metadata entry), and adds the stage-harness-change-live relation, the shadow-note replacement and a History line applied after /1's. stage-harness-change-live: /5 queues its relation to select-changes-with-the-deployed-agent, unchanged here. Those queues stay byte-exact.
- Earlier queues naming these items: close-the-production-loop in review/evaluation-8-idea-rewordings-2026-11-27.md; close-the-production-loop in review/evaluation-8-metadata-2026-11-27.json; stage-harness-change-live in review/evaluation-7-idea-rewordings-2026-11-27.md; stage-harness-change-live in review/evaluation-7-metadata-2026-11-27.json. Each was applied at its own theme closeout; every before value here is the current post-closeout text.
- Counts: /7 has 9 drafts and 7 metadata entries, one of them a sequential supersession of an improving-the-harness/1 field. Cumulative improving-the-harness queue after /7: 80 drafts (12 signed; /7: 0 signed, 9 direct), 54 metadata entries across 53 distinct fields (the superseding entry shares its field with /1's), two historical Notes replacements (/1 capture note, in the /1 drafts file; /7 level B shadow note, also a typed entry in the /7 metadata file), refreshes: eleven earlier plus evaluation/3, harness-engineering/1.

## JSON (drafts)
```json
[
 {
  "slug": "stage-harness-change-live",
  "draft": "Put an accepted harness change into use through the authorized path by the simplest rollout that manages its consequences, such as direct use with outcome checks, shadow, limited exposure or gradual expansion, with a usable stop and recovery.",
  "display_name": "Put a harness change into use proportionately, with usable stop and recovery"
 },
 {
  "slug": "check-own-instructions-current",
  "draft": "A long-lived agent checks where it matters whether the instructions it runs are still permitted for its work; if not, it stops or constrains that work until brought current, while a merely newer publication need not stop it.",
  "display_name": "A long-lived agent checks its instructions are still permitted for its work"
 },
 {
  "slug": "roll-back-to-shadow-before-kill-switch",
  "draft": "When a guard metric crosses its trigger (send p95 more than 5% over baseline), one supervisor first drops the change to shadow mode, keeping trace data, then uses the kill switch if still elevated after 2 minutes.",
  "display_name": "One supervisor rolls back to shadow first, then the kill switch"
 },
 {
  "slug": "serve-new-while-old-runs-for-comparison",
  "draft": "One rollout adds a compare stage between shadow and cutover: once shadow metrics pass its gates (equivalent results at least 75%, new-path errors under 1%, overlap at least 70%), users get new results while the old path runs, divergence logged.",
  "display_name": "One rollout serves the new path while the old one still runs for comparison"
 },
 {
  "slug": "canary-mode-lets-only-low-risk-effects-act",
  "draft": "One supervisor stages go-live by the risk of its effects: shadow observes but emits nothing, canary sends only advisories and probes, and only live may force-release file reservations. Unknown or empty mode values fall back to shadow.",
  "display_name": "One supervisor's canary mode lets only lower-risk effects act"
 },
 {
  "slug": "shadow-single-turns-canary-sessions",
  "draft": "A shadow run of a multi-turn agent diverges from the live conversation after the first differing response. One approach shadows single-turn parts with tools stubbed or read-only, and uses simulations, isolated tests or authorized canaries for whole sessions.",
  "display_name": "One approach shadows single-turn parts and tests whole sessions by other suitable means"
 },
 {
  "slug": "dry-run-rule-over-history",
  "draft": "Replaying a labelling rule over past records without acting, explaining changed labels, can check its decisions before live use; live consequences need suitable evidence.",
  "display_name": "A labelling rule can be replayed over history before it acts"
 },
 {
  "slug": "decision-point-off-shadow-active",
  "draft": "One design gives each point where a model judge decides three modes: off, shadow (asked and logged while the host's fallback acts) and active, promoting a point to active on numbers from real sessions.",
  "display_name": "One design runs each model decision point off, shadow or active"
 },
 {
  "slug": "guard-metric-with-rollback",
  "draft": "One team rolled a feature out to the whole population after trials, monitoring safety metrics beside its goal metric, with rollback on regression.",
  "display_name": "One team rolled out with a guard metric watched beside the goal metric"
 }
]
```

## Closeout queue (reviewer-accepted 2026-11-27 at c6738a39; review/codex-review/improving-the-harness-7-audit-2026-11-27.md)
- Accepted as unapplied candidates for the improving-the-harness theme closeout only: the 9 drafts above, with their display names, and the 7 typed metadata entries in review/improving-the-harness-7-metadata-2026-11-27.json, including the close-the-production-loop level B shadow-note replacement and the check-own-instructions-current spool line replacement.
- All 9 are direct edits with History, none signed or READ: stage-harness-change-live, check-own-instructions-current, roll-back-to-shadow-before-kill-switch, serve-new-while-old-runs-for-comparison, canary-mode-lets-only-low-risk-effects-act, shadow-single-turns-canary-sessions, dry-run-rule-over-history, decision-point-off-shadow-active, guard-metric-with-rollback.
- Sequencing: apply improving-the-harness/1's close-the-production-loop entries first (statement, display name, io, relation reasons, capture-note replacement, History line), then this queue's; the controls-follow-cost-level entry here replaces /1's queued after-value, whose bytes stay in its queue.
- Refreshes: new item-based harness-engineering/1 (decision-point-off-shadow-active) and evaluation/3 (guard-metric-with-rollback). The /1 to /6 queues are unchanged. Cumulative improving-the-harness queue: 80 drafts (12 signed, 68 direct), 54 metadata entries across 53 distinct fields, two historical Notes replacements (/1 capture note, /7 level B shadow note), thirteen refreshes (evaluation/8, harness-engineering/3, evaluation/4, agent-memory/7, verification/6, evaluation/1, context-engineering/2, context-engineering/3, context-engineering/9, verification/7, map/3, harness-engineering/1, evaluation/3).
