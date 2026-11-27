# improving-the-harness/6: governing-idea rewordings and metadata inventory (2026-11-27)
Drafts for the reviewer's review, not applied or filed. Source: sources/owner/2026-11-27-walkthrough-improving-the-harness-6-objectives-and-signals.md (owner answer "Yes"). Targets are the active items in Coverage().items. Signed status is read from each item's direct record (state agreed and text matching), not from Coverage signed defaults or the applying flag. Currently signed items go through ./sb propose and owner acceptance at the improving-the-harness theme closeout; unsigned ones are direct statement edits with History. Signed and READ records, all live decision bundles, the agreement cache and the improving-the-harness/1 to /5 queues are unchanged. Metadata fields, including the three Implementations annotation repairs, are in review/improving-the-harness-6-metadata-2026-11-27.json only.

## keep-detectors-out-of-the-objective (idea; signed (agreed 2026-11-16); concepts/keep-detectors-out-of-the-objective.md)
- Conflict: its statement bars a detector from any reward or selection; improving-the-harness/6 lets a detector contribute to an objective when its use is justified and checked, with independent outcome evidence and flagged and unflagged cases examined.
- Current (39 words): "A detector used to watch for misbehavior stays out of the reward and out of selection. Once optimized against, it can stop seeing what it was built to catch; keep it as an alarm checked against held-out ground truth."
- Draft (29 words): "A detector optimized against can stop seeing what it was built to catch. Use one in a reward or selection only when justified and checked, with independent outcome evidence."
- Display name: "A detector you optimize against needs independent checks" (slug kept; current "Do not optimize against the detector you watch with")
- Path: ./sb propose and owner acceptance at the theme closeout.

## graded-verdicts-when-judge-is-reward (idea; no direct record; concepts/graded-verdicts-when-judge-is-reward.md)
- Conflict: its statement makes at least three grades the remedy; improving-the-harness/6 keeps binary results valid for binary requirements, uses graded feedback where distinctions are meaningful and reliably judged, and says no scale guarantees resistance to gaming.
- Current (34 words): "When a model judge's per-criterion verdicts are an optimization reward, pass/fail verdicts cannot show a policy stretching its scores away from the cutoff; at least three grades can. One binary criterion reopens the gap."
- Draft (40 words): "When a model judge's per-criterion verdicts are an optimization reward, pass/fail verdicts can hide a policy stretching scores away from the cutoff, and graded verdicts can expose it where grades are meaningful and reliably judged; no scale guarantees gaming resistance."
- Display name: "Graded judge verdicts can expose stretches pass/fail hides" (slug kept; current "A judge used as reward needs graded verdicts, not pass/fail")
- Path: direct statement edit with History at the theme closeout.

## credit-calls-not-episodes (idea; no direct record; concepts/credit-calls-not-episodes.md)
- Conflict: its statement requires crediting each call with a step-level signal; improving-the-harness/6 says step-level or call-versus-skip evidence may help where attribution matters, is not mandatory for every workflow and can mislead if state, alternatives or horizon are wrong.
- Current (39 words): "An episode's success reward cannot tell a call that helped from one the run survived, so it cannot teach when to call a skill. Credit each call with a step-level signal, such as call against skip from one state."
- Draft (38 words): "An episode's success reward cannot tell a call that helped from one the run survived. Where that attribution matters, step-level evidence such as call against skip from one state can help, if its state, alternatives and horizon fit."
- Display name: "Credit individual calls where attribution matters" (slug kept; current "Credit individual calls, not only whole episodes")
- Path: direct statement edit with History at the theme closeout.

## cost-penalty-within-reward-tier (idea; no direct record; concepts/cost-penalty-within-reward-tier.md)
- Conflict: its statement compares cost only within a reward tier; improving-the-harness/6 says no universal rule limits cost comparisons to equal reward tiers and chooses the approach for the permitted tradeoff and full relevant cost.
- Current (36 words): "When a training reward also penalizes cost, such as turns taken, compare a sample's cost only with samples in its group that reached the same reward, so the penalty ranks equally successful samples against each other."
- Draft (38 words): "When a training reward also penalizes cost, such as turns taken, comparing cost only among samples that reached the same reward is one design; choose by the permitted tradeoff and full cost, without discouraging needed checking or recovery."
- Display name: "Comparing cost among equally successful samples is one design" (slug kept; current "A training reward's cost penalty compares only equally successful samples")
- Path: direct statement edit with History at the theme closeout.

## three-grades-with-margin-monitor (technique; no direct record; evidence/three-grades-with-margin-monitor.md)
- Conflict: its statement prescribes keeping at least three grades; improving-the-harness/6 makes no scale mandatory.
- Current (32 words): "Keep at least three grades {0, 0.5, 1}. Monitor grade margins and pairwise tables, and treat any departure as a trigger for gold labels, an independent judge or a person reading outputs."
- Draft (34 words): "One design keeps at least three grades {0, 0.5, 1}, monitors grade margins and pairwise tables, and treats any departure as a trigger for gold labels, an independent judge or a person reading outputs."
- Display name: "One design keeps three grades and monitors grade margins" (slug kept; current "Keep three grades and treat any shift in grade margins as a trigger")
- Path: direct statement edit with History at the theme closeout.

## same-tier-turn-penalty (technique; no direct record; evidence/same-tier-turn-penalty.md)
- Conflict: its statement reads as a rule; it is one unmeasured implementation with a configurable margin and factor.
- Current (39 words): "Within a rollout group, find the fewest turns among samples at the same reward tier, and halve the reward of any sample at that tier that used more than 8 turns beyond it, so over-exploration among winners earns less."
- Draft (36 words): "One trainer finds the fewest turns among same-tier samples in a rollout group and halves the reward of any at that tier using more than 8 turns beyond it, so longer runs receive less reward (unmeasured)."
- Display name: "One trainer halves the reward of a winner that took many more turns than its peers" (slug kept; current "Halve the reward of a winner that took many more turns than its peers")
- Path: direct statement edit with History at the theme closeout.

## vanished-finding-never-auto-closes (technique; no direct record; evidence/vanished-finding-never-auto-closes.md)
- Conflict: its statement prescribes append-only storage and a general claim about models rewording flags; improving-the-harness/6 says a disappearing finding does not prove a fix, and append-only obligations are one design.
- Current (38 words): "Record audit findings as append-only obligations; a finding missing from a later report never closes on its own but is marked an unresolved disappearance, since a model told to clear a flag learns to reword rather than fix."
- Draft (33 words): "One design records audit findings as append-only obligations; a finding missing from a later report is marked an unresolved disappearance rather than closed, since a vanished finding alone does not show a fix."
- Display name: "One design keeps a vanished audit finding open" (slug kept; current "An audit finding that vanishes from a later report stays open")
- Path: direct statement edit with History at the theme closeout.

## cot-monitor-recall (evidence; no direct record; evidence/cot-monitor-recall.md)
- Conflict: its 95% recall was counted only against two regex-found hack mechanisms.
- Current (28 words): "Before any optimization against it, a model monitor reading an agent's reasoning, tool calls and patches caught 95% of coding reward hacks; one reading only actions caught 60%."
- Draft (32 words): "Before any optimization against it, a model monitor reading an agent's reasoning, tool calls and patches caught 95% of coding reward hacks of two regex-found kinds; one reading only actions caught 60%."
- Display name: unchanged ("A monitor reading reasoning caught far more hacks than one reading actions")
- Path: direct statement edit with History at the theme closeout.

## hack-penalty-prevented-hacking (evidence; no direct record; evidence/hack-penalty-prevented-hacking.md)
- Conflict: its statement reads as general prevention; the setting had known injected hacks in vulnerable production environments, without immunity to adaptive evasion established.
- Current (24 words): "In production coding RL, a dedicated reward-hack classifier penalty prevented hacking, and added mid-run it reversed most of the misalignment that hacking had caused."
- Draft (28 words): "In production coding RL environments with known hacks, a dedicated reward-hack classifier penalty prevented hacking, and added mid-run it reversed most of the misalignment that hacking had caused."
- Display name: "A reward-hack classifier penalty prevented known hacks in one training setup" (slug kept; current "A reward-hack classifier penalty in training prevented hacking")
- Path: direct statement edit with History at the theme closeout.

## call-bonus-drove-overuse (evidence; no direct record; evidence/call-bonus-drove-overuse.md)
- Conflict: its statement omits that the result is from one ALFWorld setup, with reward and training method changed together.
- Current (35 words): "Adding a bonus for successful skill calls to an episode reward raised calls per episode from 2.55 to 4.16 and cut success to 49.2%, invocation precision 17.3%; step-level preference training reached 86.7% with 97.0% precision."
- Draft (37 words): "In ALFWorld, adding a bonus for successful skill calls to an episode reward raised calls per episode from 2.55 to 4.16 and cut success to 49.2%, invocation precision 17.3%; step-level preference training reached 86.7% with 97.0% precision."
- Display name: "In one setup, rewarding successful skill calls drove overuse and cut success" (slug kept; current "Rewarding successful skill calls drove overuse and cut success")
- Path: direct statement edit with History at the theme closeout.

## Implementations annotation repairs (typed entries in the metadata file; source notes unchanged)
- graded-verdicts-when-judge-is-reward, theorem line (notes/items/arxiv-org-abs-2609-35797.md): the identity conclusion is scoped to the paper's latent one-factor model and positive-stretch family; the invisibility to binary verdicts is stated for strictly increasing transforms keeping the cutoff fixed (non-strict plateaus or decreasing transforms do not preserve every verdict).
- graded-verdicts-when-judge-is-reward, CATJudge line: recast from "the case to avoid" to a contrasting binary implementation, unmeasured, with no verdict on binary rewards in general, since improving-the-harness/6 keeps binary results valid for binary requirements. The line moves from uncounted (case to avoid) to counted.
- keep-detectors-out-of-the-objective: a 16-word suffix labelled "Policy note" appended to the first Implementations line (gh-mskelton-eslint-plugin-playwright), after its annotation kept verbatim, marking the never-target and never-gate recommendations as conditional supporting material under improving-the-harness/6, not overrides. It is shown in the Atlas idea details (only Implementations lines are surfaced); no source line is added or moved, so the first-eight window is unchanged.
- At the closeout each changed source line needs a log line citing its source, so lint's changed-line check (a warning, an error under --agent) is satisfied.

## Cap simulation (store.Doc on the drafted file, statement and annotation repairs applied)
| Slug | Counted words now | After | Cap |
|---|---|---|---|
| keep-detectors-out-of-the-objective | 243 | 249 | 250 |
| graded-verdicts-when-judge-is-reward | 74 | 116 | 250 |
| credit-calls-not-episodes | 57 | 56 | 250 |
| cost-penalty-within-reward-tier | 48 | 50 | 250 |
| three-grades-with-margin-monitor | 39 | 41 | 150 |
| same-tier-turn-penalty | 52 | 49 | 150 |
| vanished-finding-never-auto-closes | 44 | 39 | 150 |
| cot-monitor-recall | 63 | 67 | 150 |
| hack-penalty-prevented-hacking | 69 | 73 | 150 |
| call-bonus-drove-overuse | 51 | 53 | 150 |

## Checked and left unchanged
- Findings stated with their settings: monitor-pressure-hides-hacks, pattern-monitor-in-reward-cut-hacks, added-detector-cut-tag-hack, two-hack-detectors-each-missed, fixed-judge-saturated, binary-verdicts-hid-stretches, no-natural-blind-attack-found, weekly-credit-taught-inaction, agents-drove-code-health-to-max (reports a proxy rising, not maintainability); techniques efficiency-advantage-on-edit-turns and invoke-skip-branch-pairs describe one implementation each; unchanged.
- Incoming relations: passing-code-still-erodes, refine-to-green-overfits, judge-grader-on-anchor-not-downstream and graded-verdicts-when-judge-is-reward's relations to keep-detectors-out-of-the-objective are consistent with the approved policy; test-defenses-against-adaptive-attackers keeps its READ record exactly; its relation reason is qualified ("can learn around") as a metadata entry, with an item-based evaluation/4 refresh.
- Inventory: 19 bundle items = 4 ideas (4 drafted), 12 findings (3 drafted), 3 techniques (3 drafted); all 19 preread items read in full, plus the three incoming concepts.

## Summary table
| Slug | Kind | Record | Current words | Draft words | Display name after |
|---|---|---|---|---|---|
| keep-detectors-out-of-the-objective | idea | signed (agreed 2026-11-16) | 39 | 29 | A detector you optimize against needs independent checks |
| graded-verdicts-when-judge-is-reward | idea | no direct record | 34 | 40 | Graded judge verdicts can expose stretches pass/fail hides |
| credit-calls-not-episodes | idea | no direct record | 39 | 38 | Credit individual calls where attribution matters |
| cost-penalty-within-reward-tier | idea | no direct record | 36 | 38 | Comparing cost among equally successful samples is one design |
| three-grades-with-margin-monitor | technique | no direct record | 32 | 34 | One design keeps three grades and monitors grade margins |
| same-tier-turn-penalty | technique | no direct record | 39 | 36 | One trainer halves the reward of a winner that took many more turns than its peers |
| vanished-finding-never-auto-closes | technique | no direct record | 38 | 33 | One design keeps a vanished audit finding open |
| cot-monitor-recall | evidence | no direct record | 28 | 32 | unchanged |
| hack-penalty-prevented-hacking | evidence | no direct record | 24 | 28 | A reward-hack classifier penalty prevented known hacks in one training setup |
| call-bonus-drove-overuse | evidence | no direct record | 35 | 37 | In one setup, rewarding successful skill calls drove overuse and cut success |

## Decision text and bundle impacts at the closeout
- Item-based: decision:evaluation/4 holds test-defenses-against-adaptive-attackers; evaluation/4 is a new item-based refresh at the closeout (test-defenses-against-adaptive-attackers keeps its READ record exactly; its relation reason is a direct metadata edit with History, no proposal).
- Citation-only text refresh: the title change updated the one citation in verification/6, already queued for refresh by improving-the-harness/1; that one refresh covers this change too, so no new entry.
- Overlap with the improving-the-harness/1 to /5 queues: none of these items. No field here duplicates a prior field, and those queues stay exactly as accepted.
- Earlier queues naming these items: graded-verdicts-when-judge-is-reward in review/verification-9-idea-rewordings-2026-11-26.md; keep-detectors-out-of-the-objective in review/evaluation-3-metadata-2026-11-27.json; keep-detectors-out-of-the-objective in review/verification-7-idea-rewordings-2026-11-26.md; keep-detectors-out-of-the-objective in review/verification-7-metadata-2026-11-26.json; keep-detectors-out-of-the-objective in review/verification-9-idea-rewordings-2026-11-26.md; test-defenses-against-adaptive-attackers in review/evaluation-4-idea-rewordings-2026-11-27.md; test-defenses-against-adaptive-attackers in review/evaluation-4-metadata-2026-11-27.json. Each was applied at its own theme closeout; every before value here is the current post-closeout text.
- Cumulative improving-the-harness queue after /6: 71 drafts (12 signed; /6: 1 signed, 9 direct), 47 metadata fields (three of them /6 Implementations annotation repairs), one historical Notes replacement, eleven refreshes (the earlier ten plus item-based evaluation/4).

## JSON (drafts)
```json
[
 {
  "slug": "keep-detectors-out-of-the-objective",
  "draft": "A detector optimized against can stop seeing what it was built to catch. Use one in a reward or selection only when justified and checked, with independent outcome evidence.",
  "display_name": "A detector you optimize against needs independent checks"
 },
 {
  "slug": "graded-verdicts-when-judge-is-reward",
  "draft": "When a model judge's per-criterion verdicts are an optimization reward, pass/fail verdicts can hide a policy stretching scores away from the cutoff, and graded verdicts can expose it where grades are meaningful and reliably judged; no scale guarantees gaming resistance.",
  "display_name": "Graded judge verdicts can expose stretches pass/fail hides"
 },
 {
  "slug": "credit-calls-not-episodes",
  "draft": "An episode's success reward cannot tell a call that helped from one the run survived. Where that attribution matters, step-level evidence such as call against skip from one state can help, if its state, alternatives and horizon fit.",
  "display_name": "Credit individual calls where attribution matters"
 },
 {
  "slug": "cost-penalty-within-reward-tier",
  "draft": "When a training reward also penalizes cost, such as turns taken, comparing cost only among samples that reached the same reward is one design; choose by the permitted tradeoff and full cost, without discouraging needed checking or recovery.",
  "display_name": "Comparing cost among equally successful samples is one design"
 },
 {
  "slug": "three-grades-with-margin-monitor",
  "draft": "One design keeps at least three grades {0, 0.5, 1}, monitors grade margins and pairwise tables, and treats any departure as a trigger for gold labels, an independent judge or a person reading outputs.",
  "display_name": "One design keeps three grades and monitors grade margins"
 },
 {
  "slug": "same-tier-turn-penalty",
  "draft": "One trainer finds the fewest turns among same-tier samples in a rollout group and halves the reward of any at that tier using more than 8 turns beyond it, so longer runs receive less reward (unmeasured).",
  "display_name": "One trainer halves the reward of a winner that took many more turns than its peers"
 },
 {
  "slug": "vanished-finding-never-auto-closes",
  "draft": "One design records audit findings as append-only obligations; a finding missing from a later report is marked an unresolved disappearance rather than closed, since a vanished finding alone does not show a fix.",
  "display_name": "One design keeps a vanished audit finding open"
 },
 {
  "slug": "cot-monitor-recall",
  "draft": "Before any optimization against it, a model monitor reading an agent's reasoning, tool calls and patches caught 95% of coding reward hacks of two regex-found kinds; one reading only actions caught 60%.",
  "display_name": null
 },
 {
  "slug": "hack-penalty-prevented-hacking",
  "draft": "In production coding RL environments with known hacks, a dedicated reward-hack classifier penalty prevented hacking, and added mid-run it reversed most of the misalignment that hacking had caused.",
  "display_name": "A reward-hack classifier penalty prevented known hacks in one training setup"
 },
 {
  "slug": "call-bonus-drove-overuse",
  "draft": "In ALFWorld, adding a bonus for successful skill calls to an episode reward raised calls per episode from 2.55 to 4.16 and cut success to 49.2%, invocation precision 17.3%; step-level preference training reached 86.7% with 97.0% precision.",
  "display_name": "In one setup, rewarding successful skill calls drove overuse and cut success"
 }
]
```

## Closeout queue (reviewer-accepted 2026-11-27 at 6481b184; review/codex-review/improving-the-harness-6-audit-2026-11-27.md)
- Accepted as unapplied candidates for the improving-the-harness theme closeout only: the 10 drafts above, with their display names, and the 9 typed metadata entries in review/improving-the-harness-6-metadata-2026-11-27.json, including the three exact Implementations line replacements (graded-verdicts theorem and CATJudge lines; keep-detectors first line with its policy note).
- Signed, via ./sb propose and owner acceptance (1): keep-detectors-out-of-the-objective. Direct edits with History (9): graded-verdicts-when-judge-is-reward, credit-calls-not-episodes, cost-penalty-within-reward-tier, three-grades-with-margin-monitor, same-tier-turn-penalty, vanished-finding-never-auto-closes, cot-monitor-recall, hack-penalty-prevented-hacking, call-bonus-drove-overuse. test-defenses-against-adaptive-attackers keeps its READ record exactly; its relation reason is a direct metadata edit, no proposal.
- Refreshes: new item-based evaluation/4; verification/6's title-citation refresh already queued by improving-the-harness/1 and covering this change. The /1 to /5 queues are unchanged. Cumulative improving-the-harness queue: 71 drafts (12 signed), 47 metadata fields, one historical Notes replacement, eleven refreshes (evaluation/8, harness-engineering/3, evaluation/4, agent-memory/7, verification/6, evaluation/1, context-engineering/2, context-engineering/3, context-engineering/9, verification/7, map/3).
