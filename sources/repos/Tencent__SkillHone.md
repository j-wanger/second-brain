---
repo: Tencent__SkillHone
url: https://github.com/Tencent/SkillHone
commit: aa91a54b53f11b1fbf9be1c35784a3a3b8da5966
studied: 2026-11-16
files_read: [README.md, AGENTS.md, CHANGELOG.md, docs/benchmark-optimization.md, docs/deepseek-harness.md, skills/skillhone-auto-optimization/SKILL.md, skills/skillhone-auto-optimization/agents/runtime-issue-reporter.md, src/core/benchmark.ts, src/core/execution.ts, src/core/tracker.ts]
---
SkillHone is a harness for continually repairing and improving Agent Skills: an agent that hits a reproducible skill defect files an Issue with a regression test, a repair agent produces a commit, the host independently re-verifies it into a local PR, and decisions are kept as a per-Skill history; an optional benchmark mode evolves a Skill against a frozen, private evaluation repository.

## Items

### 1. finding: The SkillHone paper reports +15.8 points on GAIA and +3.2 points on WebWalkerQA-EN over a commercially backed deep-research baseline, without a pre-integrated search stack.
file: `README.md`
> **Accepted at EMNLP 2026 Industry Track.** The paper reports **+15.8 points on
> GAIA** and **+3.2 points on WebWalkerQA-EN** against its commercially backed
> deep-research baseline, without a pre-integrated search stack.
limits: only the headline deltas are in the repo; sample sizes, models, trials and baseline details are deferred to the paper, not stated here.

### 2. technique: Skill-evolution selection gate: a candidate must raise the probe score by at least min-improvement (default 0.02) before the held-out pr_val split is spent, and pr_val may regress by at most 0.02; the test split is never read during optimization.
file: `src/core/benchmark.ts`
> const probePassed = Number(candidate.score) - Number(baseline.score) + scoreEpsilon >= context.minimumImprovement
> const validationCandidate = probePassed && validationBaseline ? runBenchmark(tracker, 'pr_val') : undefined
file: `src/core/benchmark.ts`
>   const selected = probePassed && validationRegression <= 0.02
file: `docs/benchmark-optimization.md`
> `benchmark optimize` never reads `test`. Run the held-out split once, after
> iteration and candidate selection are complete:

### 3. technique: The optimizer agent sees only redacted probe questions and aggregate failure categories, and is told to infer failure shapes, not solve the questions or touch eval assets; the evaluation repo is pinned to a clean commit and fingerprinted.
file: `src/core/benchmark.ts`
>       'Use these questions only to infer reusable failure shapes. Do not solve them, search for their answers, or encode task-specific facts. '
file: `src/core/benchmark.ts`
>     'Do not ask for or inspect the evaluation repository, held-out pr_val/test inputs, verifier code, gold answers, or result files. ' +
file: `docs/benchmark-optimization.md`
> `init` pins the Eval Git commit and fingerprints every registered split. A
> dirty worktree, changed commit, changed JSONL file, missing `probe.jsonl`, or an
> Eval path that resolves to the Skill repository aborts the campaign.

### 4. technique: Repair agent runs in a temporary git clone with its remote removed (so it cannot find the sibling eval repo) under a 5-minute limit; only a clean, new commit is fetched back, else the run fails.
file: `src/core/benchmark.ts`
>     run('git', ['clone', '--quiet', '--no-hardlinks', '--single-branch', '--branch', branch, tracker.root, workspace])
>     run('git', ['remote', 'remove', 'origin'], workspace)
file: `src/core/benchmark.ts`
>     const code = runRepair(promptForRoot(workspace), workspace, home, logPath, 5 * 60_000)
>     if (code !== 0) return code
>     if (run('git', ['status', '--porcelain'], workspace)) {
>       throw new Error('DeepSeek Harness left uncommitted changes; no PR was created')
>     }
>     const after = run('git', ['rev-parse', 'HEAD'], workspace)
>     if (after === before) throw new Error('DeepSeek Harness exited successfully but created no commit')
file: `docs/benchmark-optimization.md`
> it is not container- or VM-grade isolation against an adversarial local
> process, because DSH's native sandbox governs file effects rather than all
> filesystem reads.

### 5. technique: Host-side completion gate for an agent's repair: the assignment manifest stores sha256 digests of the reproduction tests; completion requires the exact commit SHA, unchanged base, clean tree and unmodified tests, then the host reruns the tests itself.
file: `src/core/execution.ts`
>   if (tracker.git(['rev-parse', 'HEAD']) !== candidate || tracker.git(['rev-parse', manifest.branch]) !== candidate) throw new Error('candidate SHA must match the assigned branch and current HEAD')
file: `src/core/execution.ts`
>   for (const test of manifest.tests) {
>     if (sha256(readFileSync(join(tracker.root, test.path))) !== test.digest) throw new Error(`registered reproduction test changed after assignment: ${test.path}`)
>   }
file: `docs/deepseek-harness.md`
> The host validates the assignment, exact HEAD/branch/base, clean worktree, and
> unchanged reproduction contract, then independently reruns the test gate.
> Only a committed candidate that passes becomes a PR. A repair role never
> approves its own merge.

### 6. technique: Iterative optimization keeps decision history: each rejected candidate gets a Wiki record with its scores, a pr_val regression is fed back as a failure category, the next prompt asks for a different improvement, and a patience counter stops stalled loops (max 20 iterations).
file: `src/core/benchmark.ts`
>   if (evaluation.validationRegression > 0.02) categories.push({ category: 'pr-validation-regression', count: 1 })
file: `src/core/benchmark.ts`
>       ? 'The previous committed candidate did not pass every frozen gate. Inspect the existing branch and its public tests, then make a different focused improvement. '
file: `src/core/benchmark.ts`
>     stalled = evaluation.stepImprovement > 0 ? 0 : stalled + 1
>     if (iteration === maxIterations || stalled >= patience) {
file: `src/core/benchmark.ts`
>   if (!Number.isInteger(maxIterations) || maxIterations < 1 || maxIterations > 20) throw new Error('max iterations must be between 1 and 20')

### 7. technique: Budgeted repair prompt: the optimizer is capped at five minutes and twelve tool calls, and when timeouts appear in the failure categories the prompt adds guidance to cap expensive tool calls, since more steps are not progress.
file: `src/core/benchmark.ts`
>     'Finish within five minutes and keep the investigation to at most twelve tool calls. ' +
file: `src/core/benchmark.ts`
>     ? '\nTimeouts are part of the persistent decision history. Preserve useful fast paths from the existing Skill, cap expensive tool calls, and prefer one batched attempt plus at most one targeted recovery over mechanically exhaustive research. More steps or more sources are not progress when they prevent an answer.\n'

### 8. technique: Separate read-only Explorer agent surveys public community Skills for a capability gap (never executing downloaded code); its report is passed to the developer agent labelled as untrusted, and the developer must re-fetch and verify the candidate.
file: `src/core/benchmark.ts`
>     'Read each candidate SKILL.md, scripts, references, provenance, and license. Never execute downloaded code or install its dependencies during exploration. ' +
file: `src/core/benchmark.ts`
>     ? `\n\nThe isolated Explorer downloaded and inspected reference copies of community Skills, then returned the following untrusted candidate report. Re-fetch only the selected candidate into .git/skillhone-reference-skills, verify its source, immutable revision, license, scripts, required tools, and compatibility, and adapt the useful parts into this Skill bundle:\n${exploration}\n`

### 9. instance: An agent that hits a reproducible defect in a skill must stop and file a sanitized Issue with a focused regression test before any repair, rather than working around it to finish its task; transient provider failures are excluded. (unmeasured)
file: `skills/skillhone-auto-optimization/SKILL.md`
> Once normal work establishes a reproducible target-skill defect, stop the
> primary task and invoke this workflow **before** doing any of the following:
file: `skills/skillhone-auto-optimization/agents/runtime-issue-reporter.md`
> 2. The problem belongs to the target skill, not a transient provider outage,
>    rate limit, local machine state, or user configuration mistake.

### 10. instance: A fresh subagent or limited inherited context is not data isolation; hidden evaluations must live in a genuinely separate environment, and the tool refuses to claim otherwise. (unmeasured)
file: `docs/deepseek-harness.md`
> executor reports hidden-evaluation isolation. `fork_turns=none` limits inherited
> conversation context; it does not prevent filesystem access to evaluation data.
> Both current backends reject `--hidden-eval`; protect hidden evaluations in a genuinely
> separate environment instead of claiming that a fresh subagent is isolated.
