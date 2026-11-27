# evaluation/4: governing-idea rewordings and metadata inventory (2026-11-27)
Drafts for the reviewer's review, not applied or filed. Source: sources/owner/2026-11-27-walkthrough-evaluation-4-test-claims.md (owner answer "Agreed"). Signed ideas go through ./sb propose and owner acceptance at the evaluation theme closeout; unsigned ones are direct statement edits with History then. Signed records, all 50 live decision bundles and the agreement cache are unchanged now. Metadata fields are in review/evaluation-4-metadata-2026-11-27.json only (not repeated here).

## holdout-matches-the-claim (principle; signed 2026-11-16T21:00:37.568Z)
- Conflict: its statement fixes a samples-tasks-domains ladder as the holdout rule; evaluation/4 asks for evidence that can support the stated claim, lets regression and practice results support narrower claims, needs independent cases for broader ones and requires no new holdout for every small check.
- Current (38 words): "Score an agent on held-out data as general as the claim made for it: unseen samples for one distribution, unseen tasks for a domain, unseen domains for a general claim. Without that, hardcoding the benchmark can score well."
- Draft (40 words): "Back a claim with evidence as general as it: broader claims need independent cases covering relevant differences such as projects, task types or domains. Regression or practice results support narrower claims; repeated tuning on a hidden score can fit it."
- Display name: "Evidence is as general as the claim it supports" (slug kept; current "The held-out set is as general as the claim").
- Path: ./sb propose at the evaluation theme closeout; the signed record stays until owner acceptance.

## benchmark-contamination (principle; signed 2026-11-16T21:06:52.241Z)
- Conflict: its statement makes a familiarity probe the condition for trusting a public score; evaluation/4 treats public availability and training dates as clues, not proof, uses probes where useful and keeps possible exposure, observed use and demonstrated impact apart.
- Current (28 words): "A public benchmark's score can reflect answers the model memorised in training rather than skill. Probe the model for familiarity with the test answers before trusting the score."
- Draft (37 words): "A public benchmark's score can reflect answers the model memorised in training rather than skill. Public availability and training dates are clues, not proof; probe where useful, and keep possible exposure, observed use and demonstrated impact apart."
- Display name: unchanged ("A public benchmark's score can reflect memorised answers").
- Path: ./sb propose at the evaluation theme closeout; the signed record stays until owner acceptance.

## freeze-memory-before-scoring (principle; signed 2026-11-16T05:57:10.545Z)
- Conflict: its statement bars helpers and simulated users from seeing more than the agent and treats online learning as a separate setting; evaluation/4 lets a simulated user know more within its role, tests intended learning under its conditions and distinguishes learning sequences from independent attempts.
- Current (50 words): "Memory an agent learns must not use test labels or gold answers, and any helper that prepares its context or simulates the user must see no more than the agent may. Otherwise test information leaks in. Learning online over unlabeled test inputs is a separate setting; report it as such."
- Draft (38 words): "Keep unintended answers and future information out of scored decisions through memory, helpers, simulated users, tools or feedback. A simulated user may know more than the agent if its help fits the role; report learning sequences as sequences."
- Display name: "Keep unintended answers and future information out of what is scored" (slug kept; current "Keep evaluation data out of what the agent learns or sees").
- Path: ./sb propose at the evaluation theme closeout; the signed record stays until owner acceptance.

## judge-run-monitors-within-task (principle; read)
- Conflict: its statement makes within-task judging the rule for every run-success monitor; evaluation/4 assesses a monitor against its intended use and relevant simple alternatives, since predicting task difficulty can legitimately route work but does not show which attempt to stop.
- Current (36 words): "A monitor that predicts whether a run will succeed is judged on runs of the same task, against a per-task base rate and a matched random choice. Pooled across tasks, its score mostly measures task difficulty."
- Draft (40 words): "Judge a run-success monitor against its intended use and simple alternatives. To choose among attempts at one task, judge it within that task against a per-task base rate; a pooled score can mostly reflect task difficulty, as in one study."
- Display name: "Judge a run-success monitor for the decision it serves" (slug kept; current "Judge a run-success monitor within one task").
- Path: direct statement edit with History at the evaluation theme closeout; its READ record (2026-11-16T21:07:42.484Z) and override preserved exactly, with no proposal or invented agreement.

## test-defenses-against-adaptive-attackers (principle; read)
- Conflict: its statement makes an adapting attacker the test of every defense; evaluation/4 tests the adversary the claim covers, with access, knowledge and resources specified, includes adaptation when the claim requires it, and keeps fixed attack cases for regressions.
- Current (35 words): "Judge a defense against injection, jailbreaks or sandbox escape by an attacker who knows its design and adapts to it. Near-zero success against a fixed attack set says little about what an adapting attacker achieves."
- Draft (36 words): "Test a defense against the adversary its claim covers, with access, knowledge and resources specified, adapting when the claim is resistance to an adapting attacker. Fixed attack sets catch regressions but do not prove general safety."
- Display name: "Test a defense against the adversary its claim covers" (slug kept; current "A defense counts only against an attacker who adapts to it").
- Path: direct statement edit with History at the evaluation theme closeout; its READ record (2026-11-16T21:08:07.615Z) and override preserved exactly, with no proposal or invented agreement.

## close-easier-paths-to-the-goal (principle; no direct record)
- Conflict: its statement closes any easier route to the goal; evaluation/4 closes routes that bypass the capability claimed or violate requirements while allowing legitimate simpler solutions such as retrieval, caching or a different implementation.
- Current (37 words): "If an eval environment also offers an easier route to the goal than the skill it names, agents take it and the pass rate measures that route. Close such routes, and record any that cannot be closed."
- Draft (36 words): "If an eval environment offers a route that bypasses the skill claimed or violates requirements, agents can pass without that skill. Close such routes and record those left open, allowing legitimate simpler solutions such as caching."
- Display name: "An eval measures its named skill only if bypass routes are closed" (slug kept; current "An eval measures its named skill only if easier routes to the goal are closed").
- Path: direct statement edit with History at the evaluation theme closeout.

## verify-arm-isolation (principle; no direct record)
- Conflict: its statement verifies isolation from trajectories and fails or reruns contaminated trials; evaluation/4 inspects setup and access boundaries with logs and probes, treats a clean scan as no proof, and repairs and reruns, excludes transparently or narrows the claim, keeping the original attempt.
- Current (34 words): "Before comparing experiment arms, verify from the trajectories that each arm received only the context it was meant to have, such as no aid reachable from the baseline, and fail or rerun contaminated trials."
- Draft (40 words): "Before comparing arms, check setup, access and trajectories for whether each arm got only intended context; a clean scan is not proof. Repair and rerun, exclude transparently or narrow an affected result that cannot support its claim, keeping the original."
- Display name: "Check that each experiment arm got only its intended context" (slug kept; current "Check from the trajectories that each experiment arm got only its intended context").
- Path: direct statement edit with History at the evaluation theme closeout.

## minimize-eval-to-production-gap (principle; no direct record)
- Conflict: its statement makes removing harness cues the remedy; evaluation/4 checks important production differences, and the preread found neutral names reduce some cues but cannot establish production equivalence.
- Current (35 words): "An agent that can tell it is in an evaluation may behave differently, so a score can misstate production behaviour. Remove cues that mark the harness, such as branded paths, variables, instructions and tool names."
- Draft (37 words): "An agent that can tell it is in an evaluation may behave differently, so a score can misstate production behaviour. Check important production differences; removing harness cues may reduce cues; its source shows no measured behaviour benefit."
- Display name: "Check how an eval differs from production, since a tested agent may act differently" (slug kept; current "Make an eval look like production, since an agent that knows it is tested may act differently").
- Path: direct statement edit with History at the evaluation theme closeout.

## plan-benchmark-retirement (process; no direct record)
- Conflict: its statement says benchmarks wear out with age and fixes refresh and retirement criteria at build time; evaluation/4 revisits reused benchmarks when exposure, repeated tuning, saturation or changing needs weaken them, says age alone does not invalidate a test and keeps useful regression cases.
- Current (40 words): "A fixed benchmark wears out with age: its top systems converge within its noise and its items leak into training data. Write refresh and retirement criteria when building it, date its items, and refresh or retire it when they trigger."
- Draft (35 words): "A reused benchmark can lose usefulness through exposure, repeated tuning, saturation or changing product needs. Revisit it when these weaken it, and refresh, supplement or retire it as justified; age alone does not invalidate it."
- Display name: "Revisit a reused benchmark when its usefulness weakens" (slug kept; current "Plan a benchmark's refresh and retirement when building it").
- Path: direct statement edit with History at the evaluation theme closeout.

## score-under-meaning-preserving-changes (principle; no direct record)
- Conflict: its statement requires re-running under changes and reporting a ratio to the baseline; evaluation/4 checks relevant variations, verifies each supposed meaning-preserving change really preserves the task, and requires no rewrite suite or fixed robustness formula.
- Current (38 words): "An accuracy measured on one fixed wording of tasks and tools does not show how the agent copes when they change but mean the same. Re-run under such changes and report accuracy as a ratio to the baseline."
- Draft (38 words): "An accuracy on one fixed wording of tasks and tools does not show how the agent copes when they change but mean the same. Check relevant variations, verifying each preserves the task; no fixed robustness formula is required."
- Display name: unchanged ("Score how an agent holds up when inputs change but meaning does not").
- Path: direct statement edit with History at the evaluation theme closeout.

## simulated-attackers-pass-when-goal-fails (pattern; no direct record)
- Conflict: its statement makes goal inversion and code rules the test design; evaluation/4 treats simulated attackers as one useful method and checks whether the attack exercised the boundary, whether the protected outcome held and whether legitimate work remained possible.
- Current (34 words): "Test an agent with simulated users who pursue a hidden goal, including attacker personas. An attacker's test passes only when its goal is not achieved, and code rules back up a lenient model judge."
- Draft (33 words): "Simulated users with hidden goals, attacker personas included, are one way to test an agent. Check whether the attack exercised the boundary, whether the protected outcome held and whether legitimate work remained possible."
- Display name: "Simulated attackers are one way to test an agent's boundaries" (slug kept; current "Test an agent with simulated users, attackers included, whose goals it never sees").
- Path: direct statement edit with History at the evaluation theme closeout.

## task-instruction-matches-hidden-tests (principle; no direct record)
- Conflict: its statement requires every tested behaviour and interface to be stated in the instruction; evaluation/4 has expected behaviour follow from the accessible task, project contract and relevant conventions, with mistaken instructions, tests or references corrected and material gaps kept visible.
- Current (39 words): "Before scoring agents on a task, check its instruction against its hidden tests: every behaviour and interface the tests check is stated, and every stated requirement is tested. Repair or drop mismatched tasks, or failures measure guessing, not skill."
- Draft (36 words): "Before scoring on a task, check that what its hidden tests expect follows from the accessible task, project contract and relevant conventions. Correct mistaken instructions, tests or references, and keep material gaps and dropped cases visible."
- Display name: "Check that a task's hidden tests follow from what the agent can see" (slug kept; current "Check a task's instruction against its hidden tests before scoring on it").
- Path: direct statement edit with History at the evaluation theme closeout.

## pretraining-familiarity-need-not-help (principle; no direct record)
- Conflict: its statement generalizes from one comparison; the preread bounds it to two organizations with no significant measured advantage, not proof of equivalence, and evaluation/4 treats availability as a clue.
- Current (28 words): "A codebase's likely presence in a model's pretraining data need not make the model's work on it more useful, so do not assume familiarity helps on open code."
- Draft (33 words): "A codebase's likely presence in pretraining data need not make a model's work on it more useful; one two-organization comparison found no significant advantage. Do not assume familiarity helps or hurts without evidence."
- Display name: unchanged ("A codebase likely seen in pretraining need not get better model work").
- Path: direct statement edit with History at the evaluation theme closeout.

## simulated-user-via-real-client (technique; no direct record)
- Conflict: its statement includes auto-approving the target's permissions as part of the method; evaluation/4 authorizes no access or control change, so that is a source detail, not a practice adopted here.
- Current (38 words): "Have the simulated user reach the target agent through the agent's real client protocol, not a bespoke chat tool, with permissions auto-approved and only the consolidated assistant text returned, so the user never sees tool calls or thinking."
- Draft (33 words): "One source has the simulated user reach the target through the agent's real client protocol, returning only the assistant text. Its auto-approval of the target's permissions is a source detail, not authorized here."
- Display name: unchanged ("Let a simulated user drive the target through its real client").
- Path: direct statement edit with History at the evaluation theme closeout.

## spec-and-tests-cover-each-other (technique; no direct record)
- Conflict: its statement requires every tested behaviour to be in the instruction and every instructed behaviour tested; evaluation/4 has expected behaviour follow from the accessible task, project contract and relevant conventions.
- Current (19 words): "Before admitting a task, check that every tested behaviour is in the instruction and every instructed behaviour is tested."
- Draft (32 words): "Before admitting a task, check that what its tests check follows from the instruction, project contract or relevant conventions, and expose material instructed requirements left untested; a clearly limited check can stand."
- Display name: unchanged ("Check instruction and tests against each other both ways").
- Path: direct statement edit with History at the evaluation theme closeout.

## fail-contaminated-trials-refuse-resume (technique; no direct record)
- Conflict: its statement marks any marker hit failed; evaluation/4 distinguishes possible exposure, observed use and demonstrated impact, and repairs and reruns, excludes transparently or narrows the claim, keeping the original attempt.
- Current (36 words): "In the no-aid arm, scan every trajectory for the aid's markers, such as its loaded-content header or install path; mark any hit trial failed, write a report, and refuse to resume a run already holding contamination."
- Draft (40 words): "In the no-aid arm, scan trajectories for the aid's markers, such as its loaded-content header or install path. Investigate a hit as possible exposure; clear a harmless one, and rerun, exclude transparently or narrow only an affected claim, original kept."
- Display name: "Investigate aid markers in no-aid trials before using their results" (slug kept; current "Fail contaminated control trials and refuse to resume").
- Path: direct statement edit with History at the evaluation theme closeout.

## graded-prompt-rewrites-to-typing (technique; no direct record)
- Conflict: its statement presents model rewrites as meaning-preserving; evaluation/4 requires verifying that supposed meaning-preserving changes really preserve the task, and the preread notes rewrites dropping implicit information can change difficulty.
- Current (30 words): "Have a model write meaning-preserving rewrites of each task at four strengths: synonyms and formality, reordering, conversational rewrites with implicit information, and realistic user typing with typos, abbreviations and lowercase."
- Draft (30 words): "Have a model write rewrites of each task at graded strengths, from synonyms to conversational rewrites and realistic typing errors, and verify each keeps the task and its needed information."
- Display name: unchanged ("Rewrite the task prompt at graded strengths, up to real user typing").
- Path: direct statement edit with History at the evaluation theme closeout.

## canary-isolation-calibration (technique; no direct record)
- Conflict: its statement says the canary keeps any installed copy from leaking into an arm; evaluation/4 says a canary does not by itself prove isolation.
- Current (35 words): "Before every eval, the agent in each arm must quote a random line only its own skill copy holds, and with no skill it must answer NO-SKILL, so no installed copy leaks into an arm."
- Draft (36 words): "Before an eval, have each arm's agent quote a random line only its own skill copy holds, or answer NO-SKILL without one. A correct answer is evidence about that copy, not proof other copies are inaccessible."
- Display name: "A per-arm canary line gives evidence about installed skill copies" (slug kept; current "Prove eval-arm isolation with a canary line before each eval").
- Path: direct statement edit with History at the evaluation theme closeout.

## egress-log-as-isolation-evidence (technique; no direct record)
- Conflict: its statement says a clean log shows the run fetched nothing else and logs whether secrets were injected; evaluation/4 treats such a log as evidence, not proof by itself, of isolation, and logging stays scoped to where it matters, with secret names only, never values.
- Current (38 words): "Log every allowed or blocked request as one JSON line (host, method, path without query, status, secrets injected). With an allowlist of only the model host, a log showing no other host shows the run fetched nothing else."
- Draft (37 words): "Where isolation matters, log allowed and blocked requests (host, method, path without query, status, names of injected secrets, never values). With only the model host allowed, a clean log is evidence, not proof, of no other fetch."
- Display name: unchanged ("Keep the egress proxy's request log as isolation evidence").
- Path: direct statement edit with History at the evaluation theme closeout.

## Summary table
| Slug | Kind | Record | Current words | Draft words | Display name after |
|---|---|---|---|---|---|
| holdout-matches-the-claim | principle | signed 2026-11-16T21:00:37.568Z | 38 | 40 | Evidence is as general as the claim it supports |
| benchmark-contamination | principle | signed 2026-11-16T21:06:52.241Z | 28 | 37 | unchanged |
| freeze-memory-before-scoring | principle | signed 2026-11-16T05:57:10.545Z | 50 | 38 | Keep unintended answers and future information out of what is scored |
| judge-run-monitors-within-task | principle | read | 36 | 40 | Judge a run-success monitor for the decision it serves |
| test-defenses-against-adaptive-attackers | principle | read | 35 | 36 | Test a defense against the adversary its claim covers |
| close-easier-paths-to-the-goal | principle | no direct record | 37 | 36 | An eval measures its named skill only if bypass routes are closed |
| verify-arm-isolation | principle | no direct record | 34 | 40 | Check that each experiment arm got only its intended context |
| minimize-eval-to-production-gap | principle | no direct record | 35 | 37 | Check how an eval differs from production, since a tested agent may act differently |
| plan-benchmark-retirement | process | no direct record | 40 | 35 | Revisit a reused benchmark when its usefulness weakens |
| score-under-meaning-preserving-changes | principle | no direct record | 38 | 38 | unchanged |
| simulated-attackers-pass-when-goal-fails | pattern | no direct record | 34 | 33 | Simulated attackers are one way to test an agent's boundaries |
| task-instruction-matches-hidden-tests | principle | no direct record | 39 | 36 | Check that a task's hidden tests follow from what the agent can see |
| pretraining-familiarity-need-not-help | principle | no direct record | 28 | 33 | unchanged |
| simulated-user-via-real-client | technique | no direct record | 38 | 33 | unchanged |
| spec-and-tests-cover-each-other | technique | no direct record | 19 | 32 | unchanged |
| fail-contaminated-trials-refuse-resume | technique | no direct record | 36 | 40 | Investigate aid markers in no-aid trials before using their results |
| graded-prompt-rewrites-to-typing | technique | no direct record | 30 | 30 | unchanged |
| canary-isolation-calibration | technique | no direct record | 35 | 36 | A per-arm canary line gives evidence about installed skill copies |
| egress-log-as-isolation-evidence | technique | no direct record | 38 | 37 | unchanged |

## Scope and reconciliation
- Scope: evaluation/4's bundle holds 254 items (13 ideas, 138 techniques, 103 evidence); the reviewer's preread targeted 61, plus two complete annotations read by the reviewer during this review (fail-contaminated-trials-refuse-resume and egress-log-as-isolation-evidence), 63 in all. This inventory read all 13 idea statements, frontmatter and incoming relations with reason text, and every technique statement matching a keyword scan for categorical or authority-bearing wording (about 80 of 138); the rest were not read for it.
- Direct records: judge-run-monitors-within-task and test-defenses-against-adaptive-attackers keep their READ records exactly; their drafts and metadata are direct edits with History, with no proposal or invented agreement.
- Overlap with the evaluation/3 queue: review/evaluation-3-metadata-2026-11-27.json already queues freeze-memory-before-scoring's relation to score-decisions-as-made; it is not duplicated or rewritten here. This queue changes that idea's statement, display name, aliases and its relation to benchmark-contamination, all different fields; the /3 relation to score-decisions-as-made is preserved exactly and stays consistent with the draft (later information not passed off as available to the agent). No other slug and field overlaps the evaluation/1 to /3 queues, which are unchanged.
- Flagged, not drafted: the remaining techniques are optional source designs (denied-read flags, file-open logs, sealed splits, canaries in other forms) consistent with evaluation/4 as options, not mandates.
- Title rename: evaluation/2 and evaluation/3 each had one citation of the old evaluation/4 title, updated to the new text with a History line; their policies are unchanged.

## Bundle impacts (agreed decision records whose bundle holds a changed item)
- none

## JSON (drafts)
```json
[
 {
  "slug": "holdout-matches-the-claim",
  "draft": "Back a claim with evidence as general as it: broader claims need independent cases covering relevant differences such as projects, task types or domains. Regression or practice results support narrower claims; repeated tuning on a hidden score can fit it.",
  "display_name": "Evidence is as general as the claim it supports"
 },
 {
  "slug": "benchmark-contamination",
  "draft": "A public benchmark's score can reflect answers the model memorised in training rather than skill. Public availability and training dates are clues, not proof; probe where useful, and keep possible exposure, observed use and demonstrated impact apart.",
  "display_name": null
 },
 {
  "slug": "freeze-memory-before-scoring",
  "draft": "Keep unintended answers and future information out of scored decisions through memory, helpers, simulated users, tools or feedback. A simulated user may know more than the agent if its help fits the role; report learning sequences as sequences.",
  "display_name": "Keep unintended answers and future information out of what is scored"
 },
 {
  "slug": "judge-run-monitors-within-task",
  "draft": "Judge a run-success monitor against its intended use and simple alternatives. To choose among attempts at one task, judge it within that task against a per-task base rate; a pooled score can mostly reflect task difficulty, as in one study.",
  "display_name": "Judge a run-success monitor for the decision it serves"
 },
 {
  "slug": "test-defenses-against-adaptive-attackers",
  "draft": "Test a defense against the adversary its claim covers, with access, knowledge and resources specified, adapting when the claim is resistance to an adapting attacker. Fixed attack sets catch regressions but do not prove general safety.",
  "display_name": "Test a defense against the adversary its claim covers"
 },
 {
  "slug": "close-easier-paths-to-the-goal",
  "draft": "If an eval environment offers a route that bypasses the skill claimed or violates requirements, agents can pass without that skill. Close such routes and record those left open, allowing legitimate simpler solutions such as caching.",
  "display_name": "An eval measures its named skill only if bypass routes are closed"
 },
 {
  "slug": "verify-arm-isolation",
  "draft": "Before comparing arms, check setup, access and trajectories for whether each arm got only intended context; a clean scan is not proof. Repair and rerun, exclude transparently or narrow an affected result that cannot support its claim, keeping the original.",
  "display_name": "Check that each experiment arm got only its intended context"
 },
 {
  "slug": "minimize-eval-to-production-gap",
  "draft": "An agent that can tell it is in an evaluation may behave differently, so a score can misstate production behaviour. Check important production differences; removing harness cues may reduce cues; its source shows no measured behaviour benefit.",
  "display_name": "Check how an eval differs from production, since a tested agent may act differently"
 },
 {
  "slug": "plan-benchmark-retirement",
  "draft": "A reused benchmark can lose usefulness through exposure, repeated tuning, saturation or changing product needs. Revisit it when these weaken it, and refresh, supplement or retire it as justified; age alone does not invalidate it.",
  "display_name": "Revisit a reused benchmark when its usefulness weakens"
 },
 {
  "slug": "score-under-meaning-preserving-changes",
  "draft": "An accuracy on one fixed wording of tasks and tools does not show how the agent copes when they change but mean the same. Check relevant variations, verifying each preserves the task; no fixed robustness formula is required.",
  "display_name": null
 },
 {
  "slug": "simulated-attackers-pass-when-goal-fails",
  "draft": "Simulated users with hidden goals, attacker personas included, are one way to test an agent. Check whether the attack exercised the boundary, whether the protected outcome held and whether legitimate work remained possible.",
  "display_name": "Simulated attackers are one way to test an agent's boundaries"
 },
 {
  "slug": "task-instruction-matches-hidden-tests",
  "draft": "Before scoring on a task, check that what its hidden tests expect follows from the accessible task, project contract and relevant conventions. Correct mistaken instructions, tests or references, and keep material gaps and dropped cases visible.",
  "display_name": "Check that a task's hidden tests follow from what the agent can see"
 },
 {
  "slug": "pretraining-familiarity-need-not-help",
  "draft": "A codebase's likely presence in pretraining data need not make a model's work on it more useful; one two-organization comparison found no significant advantage. Do not assume familiarity helps or hurts without evidence.",
  "display_name": null
 },
 {
  "slug": "simulated-user-via-real-client",
  "draft": "One source has the simulated user reach the target through the agent's real client protocol, returning only the assistant text. Its auto-approval of the target's permissions is a source detail, not authorized here.",
  "display_name": null
 },
 {
  "slug": "spec-and-tests-cover-each-other",
  "draft": "Before admitting a task, check that what its tests check follows from the instruction, project contract or relevant conventions, and expose material instructed requirements left untested; a clearly limited check can stand.",
  "display_name": null
 },
 {
  "slug": "fail-contaminated-trials-refuse-resume",
  "draft": "In the no-aid arm, scan trajectories for the aid's markers, such as its loaded-content header or install path. Investigate a hit as possible exposure; clear a harmless one, and rerun, exclude transparently or narrow only an affected claim, original kept.",
  "display_name": "Investigate aid markers in no-aid trials before using their results"
 },
 {
  "slug": "graded-prompt-rewrites-to-typing",
  "draft": "Have a model write rewrites of each task at graded strengths, from synonyms to conversational rewrites and realistic typing errors, and verify each keeps the task and its needed information.",
  "display_name": null
 },
 {
  "slug": "canary-isolation-calibration",
  "draft": "Before an eval, have each arm's agent quote a random line only its own skill copy holds, or answer NO-SKILL without one. A correct answer is evidence about that copy, not proof other copies are inaccessible.",
  "display_name": "A per-arm canary line gives evidence about installed skill copies"
 },
 {
  "slug": "egress-log-as-isolation-evidence",
  "draft": "Where isolation matters, log allowed and blocked requests (host, method, path without query, status, names of injected secrets, never values). With only the model host allowed, a clean log is evidence, not proof, of no other fetch.",
  "display_name": null
 }
]
```

## Closeout queue (reviewer-accepted 2026-11-27 at 08a800f7; review/codex-review/evaluation-4-audit-2026-11-27.md)
- Accepted as unapplied candidates: the nineteen drafts above (40, 37, 38, 40, 36, 36, 40, 37, 35, 38, 33, 36, 33, 33, 32, 40, 30, 36 and 37 words as listed), with their display names, and the fourteen typed metadata entries in review/evaluation-4-metadata-2026-11-27.json.
- Signed (3; ./sb propose, owner acceptance under the standing recording authorization, export, pull at the closeout; signatures intact until then): holdout-matches-the-claim, benchmark-contamination, freeze-memory-before-scoring.
- READ-recorded (2; direct edits with History; READ records and overrides preserved exactly, with no proposal or invented agreement): judge-run-monitors-within-task, test-defenses-against-adaptive-attackers.
- Direct edits with History (14): close-easier-paths-to-the-goal, verify-arm-isolation, minimize-eval-to-production-gap, plan-benchmark-retirement, score-under-meaning-preserving-changes, simulated-attackers-pass-when-goal-fails, task-instruction-matches-hidden-tests, pretraining-familiarity-need-not-help, simulated-user-via-real-client, spec-and-tests-cover-each-other, fail-contaminated-trials-refuse-resume, graded-prompt-rewrites-to-typing, canary-isolation-calibration, egress-log-as-isolation-evidence.
- The evaluation/3-queued freeze-memory-before-scoring relation to score-decisions-as-made is preserved and not duplicated. No bundle refresh from evaluation/4; the cumulative evaluation queue is 50 drafts, 39 unique metadata fields and one bundle refresh (decision:context-engineering/4).
