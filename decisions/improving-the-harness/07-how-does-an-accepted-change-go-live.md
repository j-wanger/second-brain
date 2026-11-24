---
id: improving-the-harness/7
theme: improving-the-harness
question: How does an accepted change go live?
principle: Give every live harness change a guard metric that triggers rollback, and run it in shadow first, promoting on real-session numbers, wherever its cost level requires staging.
check: 'For the last three harness changes, read the deploy records and each change''s cost level. PASS: every change has a named guard metric chosen to register its risk and a configured rollback trigger on it; every level B change ran in shadow on real sessions (its decisions logged while the old version acted) and was promoted on a recorded comparison of that metric against the prior version over a like window; level C changes that went live directly are acceptable; every level A change carries a named person''s recorded step-naming consent (its shadow stage is not graded). PARTIAL: a staged change ran in shadow but the promotion comparison or the risk-matched guard metric is missing, or a direct-live level C change has no guard metric. GAP: a level B change went straight live, a level A change went live without recorded consent or was made by an automated step, or a live change has no rollback path.'
status: proposed
ideas:
- stage-harness-change-live
loose:
- check-own-instructions-current
audit: open
---
**Default:** Give every live harness change a guard metric that triggers rollback, and run it in shadow first, promoting on real-session numbers, wherever its cost level requires staging. Cost level follows [decision: "Which controls should an agent action get, given what it costs to get it wrong?"]: under the owner policy a compounding (level B) process change, such as checker briefs, review wording or lint rules, runs one batch in shadow, both ways, before switching; a reversible (level C) change, such as tool count, wording or retrieval depth, goes live directly with outcomes measured. A level A (irreversible) change, such as a permission change, needs the person's step-naming consent under that decision, and no automated step may make it ([decision: "What wins when the automated improvement loop and a safety control disagree?"]); whether it also runs in shadow is not yet decided by the owner. Compare guard metrics such as corrections, incomplete turns and tool errors with the current version over a like window, and include one that can register the failure the change risks: user liking alone let one model update's regression through. Promotion needs enough traffic, and short windows can miss long-horizon effects.
**Why:** In shadow the current version still acts, and a guard metric watched beside the goal metric gives a rollback trigger. In one vendor incident a harness change passed weeks of internal testing and evals and regressed only for users, and one company reported rollbacks from secondary-metric regressions that offline evals missed (no counts). Shadow costs a batch of delay, so the owner policy spends it on compounding changes and lets reversible ones go live on measured outcomes; the owner policy sets no staging rule for level A.
**Changes when:** Your offline eval has been validated against a large, homogeneous pool of paired offline and online effects for this kind of change: offline evidence alone may carry promotion (Spotify's stated condition). On 183 headline experiments an illustrative gate qualified no change, and one code-completion team with an r=0.6 offline-online correlation still confirmed by live A/B, so expect few changes to qualify. The owner decides a staging rule for level A changes: apply it here.

## Open
- Checker: 'No automated step may make it' is applied to every level A (irreversible) harness change and attributed to map/3. map/3 bars the automated loop only from safety and boundary controls, so an irreversi
- Checker: The level B shadow and level C direct-live split ('under the owner policy') comes from close-the-production-loop's owner note, not from the only listed idea, stage-harness-change-live, which sets no p

## History
- 2026-11-24: v2 (owner shape, FRAMEWORK §8d); refuting check: open
