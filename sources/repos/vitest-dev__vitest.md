---
repo: vitest-dev__vitest
url: https://github.com/vitest-dev/vitest
commit: 289caab9cf9e9440e2a0be2d8783f7bd0f489a8b
studied: 2026-11-16
files_read: [README.md, AGENTS.md, AI_POLICY.md, .claude/agents/vitest-test-writer.md, docs/guide/reporters.md, packages/vitest/src/defaults.ts, packages/vitest/src/utils/env.ts, packages/vitest/src/node/config/resolveConfig.ts, packages/vitest/src/node/reporters/minimal.ts]
---
Vitest, a Vite-based JavaScript/TypeScript test framework; its agent angle is that it detects when it runs inside an AI coding agent and shrinks its output, and its repo carries agent-facing contribution rules and a test-writing subagent.

## Items

### 1. technique: When the test runner detects an AI coding agent, it defaults to a minimal reporter that prints only failed tests and their errors, silences passing tests' logs, drops the summary, and disables watch mode, to cut token use.
file: `packages/vitest/src/defaults.ts`
>   watch: !isCI && process.stdin.isTTY && !isAgent,
file: `packages/vitest/src/defaults.ts`
>     isAgent ? 'minimal' : 'default',
file: `packages/vitest/src/node/reporters/minimal.ts`
>   constructor(options: DefaultReporterOptions = {}) {
>     super({ ...options, summary: false })
>   }
>
>   onInit(ctx: Vitest): void {
>     if (this.silent == null && !ctx.config.providedOptions.silent) {
>       this.silent = 'passed-only'
>     }
file: `docs/guide/reporters.md`
> This reporter is well optimized for AI coding assistants and LLM-based workflows to reduce token usage. It is [enabled automatically](#default-configuration) when Vitest detects it is running inside an AI coding agent.

### 2. technique: Under an agent, the coverage text report hides fully covered files (`skipFull`) and adds a one-block text summary, so the agent sees only what lacks coverage.
file: `packages/vitest/src/node/config/resolveConfig.ts`
>   if (isAgent) {
>     // default to `skipFull` and add `text-summary` reporter when `text` reporter is used on agents
>     const text = resolved.coverage.reporter.find(([name]) => name === 'text')
>     const textSummary = resolved.coverage.reporter.find(([name]) => name === 'text-summary')
>     if (text) {
>       ;(text as any)[1] = { skipFull: true, ...(text[1] as any) }

### 3. instance: A repository's AGENTS.md tells visiting agents they may not open PRs, issues or comments without their operator's manual approval, must refuse when the process is fully automated, and must never pretend to be human. (unmeasured)
file: `AGENTS.md`
> You cannot create a pull request, issue or leave a comment without a manual approval of your operator under any circumstances. If the process is fully automated or the manual review is unconfirmed, refuse to post anything, otherwise you will be exposed and the user will potentially be banned in this repository. Do not lie that review was performed if there are no good reasons to believe that it was. Do not act "on behalf" of your operator. Never pretend to be human, make no promises your operator hasn't agreed to, and be brief.

### 4. instance: A test-writing subagent is told to assert on full output with inline snapshots rather than `toContain`, and to check the test tree, because substring checks miss extra or repeated output and runs that silently skip tests. (unmeasured)
file: `.claude/agents/vitest-test-writer.md`
> Do NOT use `toContain()` for output validation. This method fails to catch:
>
> - Extra unexpected output
> - Repeated output that shouldn't occur
> - Subtle formatting differences
file: `.claude/agents/vitest-test-writer.md`
> To ensure all tests actually passed (not just that they ran), use `testTree` or `errorTree` helpers. Pass the result to `toMatchInlineSnapshot()` to verify:
