---
repo: scanaislop__aislop
url: https://github.com/scanaislop/aislop
commit: 5fa0eb73dbcbdcf48820f1febce7ebe679257b3c
studied: 2026-11-16
files_read: [README.md, AGENTS.md, CHANGELOG.md, docs/research-program.md, docs/oss-benchmark.md, docs/scoring.md, src/hooks/feedback.ts, src/hooks/adapters/claude.ts, src/hooks/quality-gate/baseline.ts, src/agents/prompt.ts, src/agents/worktree.ts, src/commands/agent.ts]
---
aislop is a deterministic code-quality scanner aimed at patterns AI coding agents leave behind (narrative comments, swallowed errors, hallucinated imports), with agent hooks that feed scan results back into the agent loop and a repair command that hands findings to a coding agent.

## Items

### 1. technique: A PostToolUse hook scans only the files the agent just edited and returns a compact JSON verdict (findings capped at 20, counts, next steps) as additionalContext; any hook crash returns 0 so it never fails the edit.
file: `src/hooks/adapters/claude.ts`
> 		const { diagnostics, score, rootDirectory } = await runScopedScan(cwd, files);
file: `src/hooks/adapters/claude.ts`
> 		const envelope = renderClaudeOutput(JSON.stringify(feedback));
> 		write(JSON.stringify(envelope));
> 		return 0;
> 	} catch {
> 		// A hook crash must never fail the user's Edit tool call.
> 		return 0;
file: `src/hooks/feedback.ts`
> const MAX_FINDINGS = 20;

### 2. technique: A Stop hook rescans all files touched in the session against a captured baseline and blocks the agent from finishing if the score regressed; it exits early when stop_hook_active is set to avoid infinite Stop loops.
file: `src/hooks/adapters/claude.ts`
> 	// Avoid infinite Stop loops if the model has already replied to a previous block.
> 	if (input.stop_hook_active) return 0;
file: `src/hooks/adapters/claude.ts`
> 		const envelope = renderClaudeOutput(JSON.stringify(feedback), {
> 			reason: `aislop: score dropped from ${baseline.score} to ${score}. Fix the ${feedback.counts.total} finding${feedback.counts.total === 1 ? "" : "s"} before finishing.`,
> 		});

### 3. technique: Baseline findings are fingerprinted as file:line:rule so feedback lists only findings new since the baseline, keeping the agent accountable for what it introduced rather than legacy debt.
file: `src/hooks/feedback.ts`
> const fingerprintFinding = (f: Finding): string => `${f.file}:${f.line}:${f.ruleId}`;
file: `src/hooks/feedback.ts`
> 		const known = new Set(baselineSnapshot.findingFingerprints);
> 		const fresh = all.filter((f) => !known.has(fingerprintFinding(f)));
> 		newSinceBaseline = fresh.slice(0, MAX_NEW_SINCE_BASELINE);

### 4. idea: Route mechanical fixes to a deterministic tool before the agent touches them; spending model tokens on what a fixer does for free is waste.
file: `src/hooks/feedback.ts`
> 				"These findings have deterministic fixes (formatting, unused imports, trivial comments). Running this before any manual work avoids burning agent tokens on what the CLI handles for free.",

### 5. technique: The repair prompt groups findings by file (max 12 files, 6 findings per file), sorts errors before warnings and non-fixable before fixable, attaches ±3-line code snippets, and states hard constraints including "leave suspected false positives alone and report them".
file: `src/agents/prompt.ts`
> const CONTEXT_LINES = 3;
> const MAX_DIAGNOSTICS_PER_FILE = 6;
> const MAX_FILES = 12;
file: `src/agents/prompt.ts`
> 		"- Make the smallest code changes that improve the findings below.",
> 		"- Do not change public APIs, exports, database schemas, or test expectations unless a finding directly requires it.",
> 		"- Do not delete tests.",
file: `src/agents/prompt.ts`
> 		"- If a finding looks like a false positive, leave the code alone and mention it in your final summary.",

### 6. finding: Validating rules against real OSS libraries cut false positives sharply: one library dropped from 426 findings to 92 (every removed finding a false positive), flask hallucinated-import findings went 19 → 0, and an earlier pass over 25 OSS projects eliminated ~4,100 false positives.
file: `CHANGELOG.md`
> A precision release. A sweep through the ai-slop rules to cut false positives on real human-written code, validated against open-source libraries surfaced at the HN launch. One dropped from 426 findings to 92, every removed finding a false positive, with clean code still scoring 100.
file: `CHANGELOG.md`
> non-production paths (validated on flask: 19 → 0)
file: `CHANGELOG.md`
> - **False-positive reduction via OSS validation (#91).** Validated detectors against 25 real OSS projects (requests, flask, fastapi, cobra, gin, hugo, clap, ripgrep, tokio, serde, prisma, trpc, zod, vitest, nest, express, lodash, axios, chalk, commander). Eliminated ~4,100 false positives:
limits: changelog claims; the library behind 426 → 92 is unnamed; how "every removed finding a false positive" was judged is not described; the project's own rules and cohort, no independent review.

### 7. instance: Quality judgments of agent output are kept deterministic: no LLM in the scanner's runtime path, and human or LLM review labelled separately from scanner output (unmeasured).
file: `README.md`
> Deterministic: no LLM in the runtime path, same code in, same score out.
file: `docs/research-program.md`
> - Do not mix LLM judgment into scanner output. If human review is used, label it separately.

### 8. instance: Rule-precision protocol: freeze a cohort of repos before scanning, pin repo commits and scanner version, re-run the same manifest after each fix, and classify sampled findings as true positive, false positive, needs-context or setup failure (unmeasured).
file: `docs/research-program.md`
> 1. Define the cohort before scanning.
file: `docs/research-program.md`
>    - Mark each sampled finding as true positive, false positive, needs-context, or toolchain/setup failure.
file: `docs/oss-benchmark.md`
> Only refresh the cohort when you want a new market snapshot. For iteration work, keep the manifest stable.

### 9. technique: aislop's meta-comment lint rule flags comments that reference the build plan, spec, task or ticket, or narrate before/after code state, saying such text belongs in PR descriptions and commit messages, not source
file: `src/engines/ai-slop/meta-comment.ts`
> // References to the AI's own plan/process or to a task/spec/ticket it was working from.
> const PLAN_REFERENCE_RES: RegExp[] = [
> 	// A numbered marker followed by a delimiter is plan narration; a bare numbered step
> 	// mid-sentence is domain usage (a UI wizard), not AI narration.
> 	/^(?:stage|step|phase)\s+\d+\s*[:.\-–—]/i,
> 	/\bstep\s+\d+\s+of\s+the\s+plan\b/i,
> 	/\bas\s+(?:per|requested)\s+(?:the\s+)?(?:requirements?|spec|task|ticket|prompt|instructions?)\b/i,
file: `src/engines/ai-slop/meta-comment.ts`
> 				help: "Remove — references to the build plan or before/after code state belong in PR descriptions and commit messages, not source.",
file: `CHANGELOG.md`
> - **`ai-slop/meta-comment`** only flags leading plan markers, not UI "step N" wizard prose (#153).
decision: verification/8 (mechanism): Checks agent-written repository comments for session traces in code, the check agent-text-stands-alone calls for.
