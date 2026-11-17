---
repo: godagoo__slopcheck-deslop
url: https://github.com/godagoo/slopcheck-deslop
commit: e47e7d6b1b242038b0d92aad407f417ec2cfbd3a
studied: 2026-11-16
files_read: [README.md, ROADMAP.md, experiment/README.md, rules/README.md, experiment/prompts.ts, experiment/harness.ts, hooks/erosion-check.ts, src/metrics.ts]
---
slopcheck measures structural erosion (share of complexity mass in high-complexity functions) in agent-written TypeScript, ships a report-only Claude Code Stop hook, and holds a pre-registered four-arm experiment on whether re-injecting a code-quality prompt at every checkpoint keeps an agent's code from eroding over a multi-feature trajectory.

## Items

### 1. finding: Same quality prompt, different schedule: given once at checkpoint 1 (arm C) cp8 erosion mean 0.2485 and 3/3 runs eroded; re-injected every checkpoint (arm B) 0.0735 and 1/3 eroded; control 0.2984, 2/3.
file: `experiment/README.md`
> | arm | schedule | cp6 | cp7 | cp8 | peak | runs that eroded |
> |-----|----------|-----|-----|-----|------|------------------|
> | A just-solve            | —              | 0.3791 | 0.3763 | 0.2984 | 0.6033 | 2/3 |
> | C combined, once at t=0 | paper's        | 0.3249 | 0.2974 | 0.2485 | 0.4194 | **3/3** |
> | D anti-slop only        | every checkpoint | 0.1020 | 0.0896 | 0.0828 | 0.3060 | 1/3 |
> | B combined              | every checkpoint | 0.0874 | 0.0787 | 0.0735 | 0.2623 | 1/3 |
file: `experiment/README.md`
> Caveats, standing: n=3 per cell; within-cell variance is large (C's r1 stayed
> at 0.116 while its r2/r3 hit 0.31-0.42; D eroded only in r3); erosion's
> denominator differs by arm (every quality arm decomposes more: 26-46 callables
> vs the control's 19-23); one seed app, one model (claude-sonnet-5), one
> author's specs. Total experiment cost across all 12 trajectories: ~$26
limits: n=3 runs per arm, 8 checkpoints, one ~120-line seed CLI app, one model (claude-sonnet-5), one author's specs; large within-cell variance; quality arms write more, smaller functions which also pads erosion's denominator; authors call n=3 "directional".

### 2. finding: Re-injected anti-slop gotcha list alone (arm D) nearly matched the combined plan-first + anti-slop prompt (0.0828 vs 0.0735 cp8 erosion), and every arm passed 24/24 own tests, so no correctness cost appeared.
file: `experiment/README.md`
> 3. **D vs B — anti-slop alone does almost all of it, when repeated.** 0.0828
>    vs 0.0735, same onset rate, indistinguishable at n=3. Plan-first's steps
>    added little erosion protection here. And the correctness cost the paper
>    measured for anti-slop-alone did not appear: 24/24 — though our 8 specs
>    are gentler than SCB's problems, so that clause travels with the claim.
limits: n=3 per arm, "indistinguishable at n=3"; the 8 specs are stated to be gentler than SlopCodeBench's problems; one model (claude-sonnet-5).

### 3. technique: Quality constraint re-asserted per checkpoint: the arm prompt builder appends the quality block on every checkpoint for arms B/D but only on checkpoint 1 for arm C, with each checkpoint run in a fresh `claude -p` context.
file: `experiment/prompts.ts`
> function qualityBlock(arm: Arm, checkpoint: number): string {
>   if (arm === "B") return `\n\n${COMBINED}`;
>   if (arm === "C") return checkpoint === 1 ? `\n\n${COMBINED}` : "";
>   if (arm === "D") return `\n\n${ANTI_SLOP}`;
>   return "";
> }

### 4. technique: Contamination-free agent experiment: each arm runs under a dedicated CLAUDE_CONFIG_DIR with no hooks, CLAUDE.md, skills or memory, the parent session's env vars are scrubbed, and hidden acceptance tests for every earlier checkpoint run from outside the workspace as a regression vector.
file: `experiment/harness.ts`
> function armEnv(): Record<string, string | undefined> {
>   const env: Record<string, string | undefined> = { ...process.env, CLAUDE_CONFIG_DIR: subConfigDir() };
>   // Scrub the parent Claude session's plumbing so the child is a plain process,
>   // and any API key so nothing can silently bill credit again.
>   for (const k of Object.keys(env)) {
>     if (k === "CLAUDECODE" || k === "ANTHROPIC_API_KEY" || k.startsWith("CLAUDE_CODE_")) delete env[k];
>   }
file: `experiment/harness.ts`
>   // Acceptance: this checkpoint's own test, plus every earlier one (regressions).
>   const passVector: boolean[] = [];
>   for (let j = 1; j <= checkpoint; j++) {
file: `experiment/README.md`
> - **Acceptance tests** in `acceptance/`, run by the harness from OUTSIDE the
>   workspace. The agent never sees them (paper-faithful). Each checkpoint
>   records its own pass/fail AND every earlier spec's (regression vector).

### 5. technique: Report-only Stop hook as a measured quality check: after each turn it re-measures erosion against a baseline (taken silently on first sight), prints the delta and worst function, and always exits 0.
file: `hooks/erosion-check.ts`
> // This is the verification half of CodeQuality: after a session edits TypeScript in
> // a repo with a baseline, re-measure erosion and report the delta. It answers "did
> // it follow the rules" by MEASURING, not by asking a model to grade itself.
file: `hooks/erosion-check.ts`
> // It NEVER blocks. A quality signal that halts the session gets disabled within a
> // week; one that reports gets read. Exit is always 0.
file: `ROADMAP.md`
>   a different bet from the report-only hook, and neither has been validated yet for whether it
>   actually lowers erosion. The report-only hook is the only mechanism the current results cover.

### 6. technique: Structural erosion metric for agent code: mass = CC x sqrt(SLOC) per callable; erosion = share of total mass held by callables with CC > 10, reported with the heaviest callables as a refactor worklist.
file: `src/metrics.ts`
> //   mass(f)  = CC(f) * sqrt(SLOC(f))
> //   erosion  = sum of mass over callables with CC > 10, divided by total mass
file: `README.md`
> **Reference points, from the paper.** 473 human repositories average **0.34**. Coding
> agents average about **0.68**, roughly twice as eroded, and erosion rises in **77%** of
> agent trajectories. Treat these as orientation, not thresholds. The number that matters

### 7. instance: Measurement provenance is stamped into every result (callable definition, rule-pack version) and comparisons across different definitions are refused, because the definition moves the score more than anything else. (unmeasured)
file: `README.md`
> **What counts as a callable.** Erosion is a ratio over that set, so the definition moves
> the score more than anything else. Default is `named`: declarations, methods, constructors,
> accessors, and functions bound to a name. `--callables=all` adds anonymous inline callbacks,
> which drags erosion down by padding the denominator with tiny zero-branch arrows. The choice
> is stamped into every result, and `delta` refuses to compare across definitions.
