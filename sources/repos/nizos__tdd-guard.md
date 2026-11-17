---
repo: nizos__tdd-guard
url: https://github.com/nizos/tdd-guard
commit: 54be0ac5a4f39f61a99a9f9fb1864a9bb07f8f5b
studied: 2026-11-16
files_read: [README.md, docs/enforcement.md, docs/validation-model.md, src/validation/context/context.ts, src/validation/prompts/rules.ts, src/validation/prompts/response.ts, src/hooks/processHookData.ts, src/validation/models/ClaudeAgentSdk.ts, reporters/vitest/README.md]
---
A Claude Code hook that uses a second LLM call as a judge on every file edit, blocking edits that break test-driven-development discipline, with test results captured by framework reporters and lint results fed in as evidence.

## Items

### 1. technique: PreToolUse LLM-judge gate: each Edit/MultiEdit/Write is assembled into a prompt with the TDD rules, the old/new content, the latest captured test output, the agent's todo list and lint results, and a model returns block or allow.
file: `src/validation/context/context.ts`
> const sections: string[] = [
>     // 1. Core sections (system prompt only for CLI)
>     getSystemPrompt(effectiveConfig),
>     context.instructions ?? RULES,
>     FILE_TYPES,
> 
>     // 2. Operation-specific context and changes
>     formatOperation(operation),
> 
>     // 3. Additional context
>     formatTestSection(context.test),
>     formatTodoSection(context.todo),
>     formatLintSection(context.lint),
> 
>     // 4. Response format
>     RESPONSE,
>   ]

### 2. technique: The judge is a single-turn call with every tool disallowed, thinking disabled, no settings sources and no persisted session, so it cannot act or be steered by project config.
file: `src/validation/models/ClaudeAgentSdk.ts`
> maxTurns: 1,
>       systemPrompt: SYSTEM_PROMPT,
>       allowedTools: [],
file: `src/validation/models/ClaudeAgentSdk.ts`
> thinking: { type: 'disabled' },
>       model: this.config.modelVersion,
>       permissionMode: 'dontAsk',
>       strictMcpConfig: true,
>       settingSources: [],
>       persistSession: false,

### 3. technique: Cheap deterministic pre-check before the LLM judge: an edit to a test file that adds exactly one test definition (counted by diffing old vs new content per language) is allowed without a model call.
file: `src/hooks/processHookData.ts`
> function isAllowedTestAddition(operation: FileModification): boolean {
>   const filePath = operation.tool_input.file_path
>   if (!isTestFile(filePath)) return false
> 
>   const language = detectLanguage(filePath)
>   if (!language) return false
> 
>   return countAddedTests(operation, language) === 1
> }

### 4. technique: Judge verdicts must be actionable: block reasons must name the violation, explain why, and give the correct next step, and uncertainty defaults to allow (null) rather than block.
file: `src/validation/prompts/response.ts`
> - **null**: Changes follow TDD principles OR insufficient information to determine
file: `src/validation/prompts/response.ts`
> When blocking, your reason must:
> 1. **Identify the specific violation** (e.g., "Multiple test addition")
> 2. **Explain why it violates TDD** (e.g., "Adding 2 tests at once")
> 3. **Provide the correct next step** (e.g., "Add only one test first")

### 5. technique: Test results reach the judge as ground truth from test-framework reporters writing to a store, not from the agent's own claims; with no captured output the judge is told tests must run first.
file: `reporters/vitest/README.md`
> Vitest reporter that captures test results for TDD Guard validation.
file: `src/validation/context/context.ts`
> : 'No test output available. Tests must be run before implementing.'

### 6. technique: Lint issues block the next edit only once tests pass, and only once per lint result (a notified flag is saved), so the agent is pushed to refactor without being looped on the same warning.
file: `src/hooks/processHookData.ts`
> // Block if:
>   // 1. Tests are passing (already checked)
>   // 2. There are lint issues
>   // 3. hasNotifiedAboutLintIssues is false (not yet notified)
>   if (hasIssues && !lintData.hasNotifiedAboutLintIssues) {

### 7. idea: A guard implemented as a hook on file-edit tools can be bypassed through shell writes; enforcement needs the shell write paths denied and the guard's own state made unreadable to the agent.
file: `docs/enforcement.md`
> If your settings allow shell commands without approval, agents can modify files without triggering TDD validation. Block these commands to maintain enforcement:
file: `docs/enforcement.md`
> "deny": ["Read(.claude/tdd-guard/**)"]

### 8. instance: Judge model choice traded off speed against reliability; the docs call the small model "unreliable" and the largest "best but slowest", defaulting to a mid-tier model. (unmeasured)
file: `docs/validation-model.md`
> # Fastest but unreliable results
> TDD_GUARD_MODEL_VERSION=claude-3-5-haiku-20241022
> 
> # Best results but slowest
> TDD_GUARD_MODEL_VERSION=claude-opus-4-1
