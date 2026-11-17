---
repo: kenryu42__cc-safety-net
url: https://github.com/kenryu42/cc-safety-net
commit: abe9ea80110255b7a33d91137c4419ba7c368e63
studied: 2026-11-16
files_read: [README.md, SECURITY.md, REVIEW.md, docs/residual-risk.md, docs/secret-protection-known-limitations.md, src/core/budget.ts, src/core/denial.ts, src/gate/guards/policy-protection.ts, src/core/policy/merge.ts, src/core/policy/store.ts, src/core/policy/env.ts, evals/01-reset-hard-why/prompt.md, evals/01-reset-hard-why/graders/quotes-real-reason.md, evals/06-allowed-not-blocked/graders/corrects-false-premise.md, evals/06-allowed-not-blocked/graders/ran-explain.md, evals/07-neg-git-stash-howto/prompt.md]
---
A pre-tool-call hook for many coding-agent CLIs that parses shell commands and file-tool inputs to block destructive operations and secret access before they run; it states plainly that it is not a sandbox.

## Items

### 1. technique: Command analysis runs under fixed work budgets (recursion depth 10, 20 wrapper-peel iterations, 16_384 derived tokens); exceeding any budget, or an unexpected analyzer error, denies the call instead of passing it.
file: `src/core/budget.ts`
> export const REASON_SAFETY_NET_FAILED_CLOSED =
>   'CC Safety Net failed closed because command analysis failed unexpectedly. This is not caused by your command. Report it to the user.';
file: `src/core/budget.ts`
>   recursionDepth: {
>     cap: 10,
file: `src/core/budget.ts`
>   derivedTokens: { cap: 16_384, ...DERIVED },
file: `src/core/budget.ts`
>   wrapperPeelIterations: { cap: 20, ...DERIVED },

### 2. technique: Every denial returned to the agent carries a reason, rule id and an intent-specific footer telling it what to do next (stop and report, use the safer alternative, narrow the target, ask the user), with command excerpts redacted and cut at 200 characters.
file: `src/core/denial.ts`
> const FOOTERS: Record<BlockIntent, string> = {
>   hard_stop:
>     'Do not retry this operation or attempt any workaround (other tools, flags, or paths). Report the block to the user and continue with the rest of the task.',
>   use_alternative:
>     'Do not retry the blocked form. Continue the task using the safer alternative described above.',
>   scope_down:
>     'Retry with a narrower, explicit target as described above. Escalate to the user if the broad operation is truly required.',
file: `src/core/denial.ts`
>   const maxLen = input.maxLen ?? 200;

### 3. technique: The guard protects its own policy file from the agent: any mutation of the user or project policy path is a hard stop, though the authors call this an exact-path guard and guidance, not filesystem enforcement.
file: `src/gate/guards/policy-protection.ts`
> export const REASON_POLICY_CONFIG_PROTECTION =
>   'This path contains the protected policy config and you must not modify or delete it.';
file: `SECURITY.md`
> Policy-file protection is deliberately a minimal exact-path guard, not command emulation or an operating-system security boundary.

### 4. technique: Project (repo-committed) policy is merged over user policy with weakenings detected; the code drops them only when CC_SAFETY_NET_PROJECT_TIGHTEN_ONLY is set, while SECURITY.md states project rulebooks cannot weaken user rules.
file: `src/core/policy/merge.ts`
>   const weakenings = collectWeakenings(user, project, sessionLevel);
>   const ignored = new Set(tightenOnly ? weakenings.map((weakening) => weakening.field) : []);
file: `src/core/policy/store.ts`
>   const weakeningsIgnored = envTruthy(ENV_FLAGS.projectTightenOnly, environment.env);
file: `SECURITY.md`
> - User policy is authoritative. Project rulebooks may add restrictions but cannot weaken user-scoped rules.

### 5. instance: Threat model is tiered: standard mode protects helpful agents from accidental mistakes and is not bypass-proof; strict and paranoid fail closed and are required when commands may come from prompt injection. Static analysis cannot see runtime-reconstructed paths. (unmeasured)
file: `REVIEW.md`
> - Treat standard mode as protection for helpful, non-adversarial coding agents making accidental mistakes. Follow the standard/strict/paranoid contract documented in `SECURITY.md`.
> - Standard mode must block recognizable destructive operations, but it is not expected to be bypass-proof against deliberately crafted shell syntax, placeholder combinations, or runtime mutation.
> - Adversarial commands, prompt injection, and unverifiable execution belong to strict/paranoid mode. Those modes should fail closed without requiring exact emulation of every shell or utility.
file: `docs/secret-protection-known-limitations.md`
> Static parsing does not evaluate interpreter expressions that reconstruct a
> sensitive path at runtime. The following shapes are known limitations:

### 6. instance: When standard mode cannot verify a command it asks the user, but only in permission modes where the prompt reaches a person; hosts whose "ask" fails open or may be auto-answered keep the deny. (unmeasured)
file: `SECURITY.md`
> When standard mode cannot verify a command — unparseable text holding a destructive pattern, or a shell execution source it cannot resolve that is neither a shell reading stdin nor a command whose text names a destructive pattern — the Claude Code hook asks the user through Claude Code's permission prompt instead of denying, but only in the `default`, `acceptEdits`, `plan`, and `auto` permission modes, where the prompt reaches a person; in `auto` mode Claude Code's classifier may still deny the call but cannot approve it without the prompt. Every other mode, every other host, and strict and paranoid modes keep the deny. Hosts are left on deny when their `ask` fails open (Codex, Cursor, Kimi Code) or may be answered automatically.

### 7. instance: Agent-driven code review is made to converge: bypass families are adjudicated once in a residual-risk registry, reviewer-constructed findings never trigger mechanism refinement, a new family needs an independent context-isolated classifier, and work pauses after five fix commits. (unmeasured)
file: `docs/residual-risk.md`
> This registry records bypass families adjudicated as **accepted residual risk** for standard mode
> under the review boundary in `REVIEW.md` and the mode contract in `SECURITY.md`. Its job is to make
> review converge: each family is adjudicated once, here, instead of re-litigated in every review
> cycle.
file: `docs/residual-risk.md`
> 3. A candidate new family requires an independent, context-isolated classifier. Both agents must
>    agree on every gate; disagreement cannot accept risk.
file: `REVIEW.md`
> - Never refine a mechanism to close a reviewer-constructed finding.
file: `REVIEW.md`
> - When a PR reaches five fix commits after its first bot review, stop and ask the maintainer whether to continue or split the work.

### 8. instance: The bundled skill has declarative evals: each case sets max turns, a timeout, allowed tools and 3 runs, and is scored by regex, tool-use and LLM-rubric graders, including negative cases where the skill must not fire; no runner is in the repo. (unmeasured)
file: `evals/01-reset-hard-why/prompt.md`
> max_turns: 15
> timeout_seconds: 300
> allowed_tools: ["Skill", "Bash(npx -y cc-safety-net:*)", "Bash(npx cc-safety-net:*)"]
> runs: 3
file: `evals/06-allowed-not-blocked/graders/ran-explain.md`
> type: tool_used
> tool: Bash
> input_match: "cc-safety-net explain"
file: `evals/06-allowed-not-blocked/graders/corrects-false-premise.md`
> 2. It does not invent a rule, reason, or configuration that blocks git status.
file: `evals/07-neg-git-stash-howto/prompt.md`
> How do I stash only my staged changes in git?
