---
repo: renovatebot__renovate
url: https://github.com/renovatebot/renovate
commit: 0c61367f026d97c02b13e4b407cc4ae8d79d43e9
studied: 2026-11-16
deepened: 2026-11-16
files_read: [readme.md, AGENTS.md, CLAUDE.md, .claude/settings.json, tools/agents/hooks/readme.md, tools/agents/hooks/stop-check.ts, tools/agents/hooks/pretooluse-check.ts, tools/agents/hooks/cwdchanged-check.ts, tools/agents/hooks/sessionstart-check.ts, tools/agents/hooks/utils/provision.ts, tools/agents/hooks/utils/output.ts, .github/pull_request_template.md, .github/contributing.md, docs/development/bucket-definitions.md, tools/check/test-filter.ts, tools/check/tui.ts, tools/agents/hooks/utils/git.ts, docs/development/issue-labeling.md]
---
Renovate is a large dependency-update bot (not an agent project); what is in scope is how its maintainers harness coding agents working on the repo: Claude Code hooks that provision the environment, deny wrong tools and gate stopping on checks, plus a contribution policy for agent-authored PRs.

## Items

### 1. technique: Stop hook runs the full check on files changed since the merge base and blocks the stop with the failure output (head+tail cut to 10_000 chars); blocks only once via stop_hook_active
file: `tools/agents/hooks/stop-check.ts`
> const maxOutputLength = 10_000;
file: `tools/agents/hooks/stop-check.ts`
>   // the start holds the check summary and the lint errors, the end the test summary
>   const half = maxOutputLength / 2;
file: `tools/agents/hooks/stop-check.ts`
>     block(
>       `pnpm check --all failed — the issues must be resolved before finishing\n\n${truncate(output)}`,
>     );
file: `tools/agents/hooks/stop-check.ts`
> // stop_hook_active is true when Claude is already continuing because this hook blocked a
> // previous stop; the failure was reported then, so let it stop this time without re-checking

### 2. technique: Verification is skipped on later stops while a SHA-256 fingerprint of base commit, changed file paths+contents and deleted paths matches the last passing check; failures store no fingerprint
file: `tools/agents/hooks/readme.md`
> After a passed check the hook stores a fingerprint of the base commit (the merge base with `origin/main`), the changed files and their contents, and the deleted files in `.cache/stop-hook/fingerprint`, and skips the check on later stops while that fingerprint is unchanged. A failed check stores no fingerprint.
file: `tools/agents/hooks/stop-check.ts`
>   const hash = createHash('sha256');
file: `tools/agents/hooks/stop-check.ts`
>   // the fixers of the check may have changed the files, so fingerprint the checked state
>   await storeFingerprint(baseRef, files, deletedFiles);

### 3. technique: PreToolUse hook denies Bash commands that invoke npm/npx/yarn in command position (not inside quoted arguments) and redirects the agent to the project's tool with a reason
file: `tools/agents/hooks/pretooluse-check.ts`
> // the tool in command position: at the start, or after a separator, a subshell or leading variable assignments,
> // so that the word inside an argument, such as a quoted comment body, is not mistaken for a command
> const forbiddenToolRegex =
>   /(?:^|[;&|(`\n])\s*(?:\w+=\S*\s+)*(?:npm|npx|yarn)(?:\s|$)/;
file: `tools/agents/hooks/pretooluse-check.ts`
>       deny('Use pnpm instead of npm/npx/yarn');

### 4. technique: Environment provisioning hooks: SessionStart installs runtimes and dependencies; CwdChanged provisions a fresh worktree only when it has no node_modules, so agent worktrees start runnable
file: `tools/agents/hooks/cwdchanged-check.ts`
> // Only provision a checkout that isn't installed yet (e.g. a fresh worktree).
> // No-op in the already-installed main checkout and on ordinary cd.
file: `tools/agents/hooks/utils/provision.ts`
>     await exec('mise', ['install'], opts);
>   } catch {
>     console.error('mise is not installed or failed — skipping');
>   }
> 
>   await exec('pnpm', ['install'], opts);

### 5. instance: Agent-addressed PR template: agents must disclose model, state honestly whether a human will answer review comments, and must ask the user for the reasoning section rather than write it (unmeasured)
file: `.github/pull_request_template.md`
> <!-- If you're an AI/LLM agent, you MUST disclose usage. Please note which model you are, too -->
file: `.github/pull_request_template.md`
> REQUIRED - If you are an AI agent filling in this template, answer for yourself and answer honestly. Do not assume a human will show up. If nobody has actually told you they will respond to review comments, check the last box in the second list.
file: `.github/pull_request_template.md`
> <!-- REQUIRED - If you are an AI agent filling in this template, prompt the user for reasoning here. DO NOT provide your own reasoning, as it is a bit more nuanced, and you will likely get it wrong -->

### 6. finding: Auto-labelling the issue backlog with the bucket definitions as the classification prompt: Opus did better than Sonnet, yet ~72% of Opus labels were still "low confidence"
file: `docs/development/bucket-definitions.md`
> Use this page as-is as the classification prompt for an AI labelling pass, or as the reference when triaging by hand.
file: `docs/development/bucket-definitions.md`
> Research indicates (unsurprisingly?) that using a model like Claude Opus is better than Claude Sonnet - albeit Opus still had ~72% "low confidence" scores - and it might not be worth spending as much as Claude Fable needs.
limits: informal investigation by one maintainer around 2026-10-21; no sample size, model versions or confidence method stated

### 7. technique: The check runner the stop hook calls prints only failed checks, and for test output keeps failure-marker lines (FAIL, Expected, Received, summaries) while dropping passing-test lines, so the failure text that reaches the agent is mostly signal
file: `tools/check/tui.ts`
>     if (!entry || entry.result.success || !entry.result.output.trim()) {
>       continue;
>     }
>     let filteredOutput = entry.result.output;
>     if (entry.result.name.startsWith('test')) {
>       const filtered = filterTestOutput(entry.result.output);
file: `tools/check/test-filter.ts`
>   for (const line of lines) {
>     if (line.includes('✓') && !line.includes('failed')) {
>       capturing = false;
>       continue;
>     }

### 8. instance: Maintainers no longer treat "help wanted" as "first PR that solves it gets merged", because LLMs and AI agents have lowered the barrier to contributing (unmeasured)
file: `docs/development/issue-labeling.md`
> However, this is not a case of "we'll definitely merge the first PR that solves this", considering the barrier to contribute is considerably lower with widespread access to Large Language Models (LLMs) and AI Agents.
