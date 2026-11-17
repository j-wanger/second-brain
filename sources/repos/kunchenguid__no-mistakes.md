---
repo: kunchenguid__no-mistakes
url: https://github.com/kunchenguid/no-mistakes
commit: 3391403b7f2a290ef720e7d8268a46cddb0eddaa
studied: 2026-11-16
files_read: [README.md, VISION.md, benchmarks/issue-1055/method.md, benchmarks/issue-1055/results.md, benchmarks/issue-1125/results.md, benchmarks/issue-1125/replay-results.md, benchmarks/issue-1284/results.md, benchmarks/issue-1284/repair-proof/results.md, docs/src/content/docs/concepts/gate-model.md, docs/src/content/docs/concepts/auto-fix.md, docs/src/content/docs/concepts/review-conversation.md, docs/src/content/docs/reference/eval.md, .agents/skills/agent-tuning/SKILL.md, internal/pipeline/steps/review.go, internal/types/findings.go, internal/eval/ci_miss.go, internal/pipeline/steps/ci_transient.go]
---
A local git proxy that gates pushes behind an agent-driven validation pipeline (review, test, docs, lint, push, PR, CI) in a disposable worktree, auto-fixing mechanical findings and escalating intent-sensitive ones to a human.

## Items

### 1. technique: Findings with no action classification fail closed to ask-user (human park), never auto-fix, so an unclassified finding cannot be silently auto-applied.
file: `internal/types/findings.go`
> // ActionOrDefault resolves a finding's effective action, defaulting an
> // empty/missing action to ask-user (park), not auto-fix. This closes a
> // fail-open hole: an unclassified finding on a non-schema path (a legacy
> // requires_human_review omission, an IPC- or user-supplied finding) must
> // route to a human rather than be silently auto-applied.

### 2. technique: Reviewer classifies a finding by its remedy: if the smallest fix would extend the change (new state, schema, retry machinery, subsystem) it must go to the human, even when the defect looks mechanical.
file: `internal/pipeline/steps/review.go`
> - Classify by the remedy, not only by the topic. If the smallest honest remedy for a finding would add new durable state, a schema change, new background, retry, or persistence machinery, a new subsystem, or otherwise EXTEND the change beyond its stated intent rather than CORRECT what it already does, the action must be "ask-user" even when the defect itself looks mechanical. Say in the description that the remedy, not the defect, is what needs authorization.

### 3. technique: A dedicated Simplification pass asks whether the intent requires each introduced component, reporting unrequired ones for removal; added after a defect-only review/fix loop hardened an unrequired path for thirteen non-converging rounds.
file: `internal/pipeline/steps/review.go`
> // The dedicated Simplification section asks a different question from the
> // defect pass: not "is this component correct" but "does the intent
> // require this component at all". A reviewed spiral (backpass PR #107)
> // showed why the defect pass alone cannot catch over-engineering: a
> // permissive resolver with seven acceptance branches and a second,
> // skill-only budget semantics each yielded a concrete, intended-usage
> // defect per round, so every finding cleared the evidence threshold and
> // every fix hardened the unrequired path instead of removing it, across
> // thirteen rounds that never converged.
file: `internal/pipeline/steps/review.go`
> - For each component that is not strictly required to satisfy that intent, report a finding with severity "warning" and action "ask-user". Name the component, state that no intent requirement needs it or which requirement it exceeds, and recommend removing it as the remedy. Do not recommend hardening, validating, or documenting a component the intent does not require.

### 4. technique: Re-review after an automated fix round treats fixer-authored code and its tests as unverified claims, and offers an exit ramp: one ask-user finding recommending reverting an over-built round to the minimal fix.
file: `internal/pipeline/steps/review.go`
> - Prior findings and fix summaries are claims, not evidence. Verify each claimed fix against the current code, and independently judge whether behavior the fix rounds introduced is correct, not merely whether it implements what was prescribed.
> - A test added or changed in the same fix round as the code it exercises is part of that round's claim, not independent proof: judge whether its asserted outcome is the right outcome and whether it could still pass with the code wrong.
file: `internal/pipeline/steps/review.go`
> - When the defects you are reporting are located in code a prior fix round introduced, and that code exceeds what the original finding required, report a single "ask-user" finding recommending that the prior round be reverted to the minimal fix, instead of filing further repairs on that machinery.

### 5. finding: Without asking the reviewer to list every sibling site of a violated invariant in one finding, the defect class was rediscovered one site per round in 58-65% of rereviews; one audited incident reached ten rounds.
file: `internal/pipeline/steps/review.go`
> // prior round addressed, is labelled with the round and with whether the fix
> // introduced it, left it behind, or moved it, and every remaining sibling site
> // is listed in that one finding. Without the label the driver selects the one
> // new finding, the fixer closes that one site, and the class is rediscovered
> // one site per round (58-65% of rereviews in the audited runs). The label is
file: `internal/pipeline/steps/review.go`
> // round's repairs, and the audited incident reached ten rounds that way. The
limits: stated only as a code comment over "the audited runs"; number of runs, models and audit method not given.

### 6. technique: The reviewer must return reviewed_paths as a coverage record; any changed file it omits is treated as unreviewed (never clean), triggering at most one focused pass over only the missing files before parking for approval.
file: `internal/pipeline/steps/review.go`
> - Report reviewed_paths as the exact set of changed files you actually read and judged in this pass. It is a coverage record, not a summary: list a changed file only if your findings verdict for it is current, and never list a file you did not examine. A file you omit is treated as unreviewed by the pipeline, never as clean.
file: `internal/pipeline/steps/review.go`
> - Review ONLY the files listed above in this turn: read each one's change in the branch diff, trace it, and judge it under the same rules as the rest of this review.

### 7. technique: CI failures the provider attributes to itself (cancellations) get a small deterministic rerun budget before any agent fix round; unknown states never earn a rerun, and classification reads provider status, never log text.
file: `internal/pipeline/steps/ci_transient.go`
> 	// classTransient is an outcome the provider attributes to itself rather
> 	// than to the job. Only a cancelled check qualifies: nothing about the
> 	// commit produced it, so one rerun is worth more than an agent round.
file: `internal/pipeline/steps/ci_transient.go`
> 	// classUnknown is a check whose state the provider did not report, or one
> 	// this version does not recognize. It never earns a rerun: an
> 	// indeterminate state is not evidence of a transient one.
file: `docs/src/content/docs/concepts/auto-fix.md`
> Handing a detected provider failure to the fix agent spends an agent round reading a run that never tested anything, and the fix it invents edits code that was never broken.

### 8. technique: Review eval corpus builds itself: decided review passes are frozen as cases, and real CI defects that a green review missed and the pipeline then fixed are auto-ingested as false-negative gold.
file: `internal/eval/ci_miss.go`
> // goldSourceCIFalseNegative marks false-negative gold auto-ingested from a CI
> // finding that a green Review missed and the pipeline then fixed in-run. Any
> // real code defect CI surfaces, that is confirmed and fixed, is by definition a
> // Review false negative: Review passed green and missed it.
file: `docs/src/content/docs/reference/eval.md`
> Cases arrive on their own. When an eligible run finishes, its decided Review passes are frozen into the local corpus - one case per pass. Collection happens after the pipeline has already reported its outcome, so it can never change or fail the run; a problem is logged and nothing else.

### 9. finding: A model-scored "related files" pre-brief for the reviewer did not measurably cut token cost (fresh input -4% to +1.4%); wall time fell 8-19%; the feature was retired because candidates excluded the changed files where findings live.
file: `benchmarks/issue-1055/results.md`
> On this corpus, at this sample size, the pre-brief does NOT measurably cut
> review token cost.
> Fresh input moved -4% to +1.4%, and cache reads and output moved in opposite
> directions on different comparisons; the median deltas across every arm and
> metric run from -26% (codex pair cache reads) to +42% (kimi cache reads).
> Wall time is the exception: it fell in all three comparisons (-8% to -19%),
> and on kimi every on launch beat every off launch.
> With n=3, n=1, and n=3 on two changes, that is an indicative signal worth
> re-measuring, not an established saving, and nowhere near a dramatic one.
file: `benchmarks/issue-1055/results.md`
> > **Retired.** The Jev review pre-brief (`jev.review_assist`) and its
> > `jev.candidate_excerpt_bytes` excerpt option were removed on 2026-09-22
> > based on the evidence collected here and in the later candidate-excerpt
> > trial: the candidate generator excludes changed files by construction while
> > nearly all recorded review-finding locations are changed files, so the
> > listing could not reach what it ranks for, and excerpts measured less
limits: n=3, n=1 and n=3 launches per arm on two changes in one repository; model switched from gpt-6-astra to kimi-for-coding mid-benchmark after a usage limit; token rows count only the last successful agent call; quality judged by findings-count parity, not labeled recall; document marked retired/historical.

### 10. finding: Moving Pi review output from prompt-inlined schema to a strict constrained-sampling output tool was flat: 30/30 schema-valid first attempts in both arms; repair schemas 10/10 vs 10/10.
file: `benchmarks/issue-1284/results.md`
> The larger real benchmark is also **flat**: main and the change each produced **30/30 schema-valid first attempts and 30/30 completed Review analyzer runs**.
> Neither arm needed a schema rerun or an adapter retry, and neither exhausted validation.
> The reported drift was not reproduced, so these measurements do not demonstrate a reliability improvement.
file: `benchmarks/issue-1284/repair-proof/results.md`
> The real Pi result is **flat**: main and the candidate each returned **10/10 schema-valid first attempts and 10/10 completed calls**.
limits: three historical workloads x 10 repetitions per arm, deterministic interleaving not randomized; one model (openai-codex/gpt-6.1-sol, thinking high, Pi 0.99.1); "Thirty successes on each side do not prove a universal reliability rate"; schema measurements, not finding accuracy or recall; timings descriptive only.
