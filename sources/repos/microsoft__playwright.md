---
repo: microsoft__playwright
url: https://github.com/microsoft/playwright
commit: df99adab7ff784412ebf5d0970a03a788184ba6a
studied: 2026-11-16
files_read: [AGENTS.md, docs/src/test-agents-js.md, packages/playwright/src/agents/playwright-test-healer.agent.md, packages/playwright/src/agents/playwright-test-generator.agent.md, packages/playwright/src/mcp/test/generatorTools.ts, packages/playwright/src/mcp/test/testContext.ts, packages/playwright/src/mcp/test/testBackend.ts, packages/playwright-core/src/tools/skills/playwright-cli/SKILL.md, packages/playwright-core/src/tools/backend/response.ts, packages/playwright-core/src/tools/backend/snapshot.ts, packages/playwright-core/src/tools/backend/find.ts, packages/playwright-core/src/tools/backend/context.ts, packages/playwright-core/src/tools/backend/codegen.ts, packages/playwright-core/src/tools/backend/keyboard.ts, packages/playwright-core/src/tools/backend/form.ts, packages/playwright-core/src/tools/mcp/config.d.ts, .github/workflows/bots.md, .github/actions/run-agent/action.yml, .github/actions/run-agent/guides/triage.md, .github/actions/run-agent/guides/bot-voice.md, .github/actions/publish-calls/action.yml, .github/actions/publish-calls/publish-calls.ts, .github/actions/collect-review/action.yml]
---
A browser automation and test framework. It ships browser tools for agents (MCP and a CLI with a skill), three test agents (planner, generator, healer), and unattended triage and revision bots that run in GitHub Actions.

## Items

### 1. technique: action tools get an extra `intent` argument; each successful call's generated code is journaled under that intent, and the agent writes the test from the journal of actions it actually performed
file: `packages/playwright/src/mcp/test/testBackend.ts`
> const typesWithIntent = ['action', 'assertion', 'input'];
file: `packages/playwright/src/mcp/test/testContext.ts`
> if (typeof request?.callTool?.arguments?.['intent'] === 'string') {
>       const response = tools.parseResponse(result.response.callTool!);
>       if (response && !response.isError && response.code)
>         this.generatorJournal?.logStep(request.callTool.arguments['intent'], response.code);
file: `packages/playwright/src/agents/playwright-test-generator.agent.md`
> - Retrieve generator log via `generator_read_log`
> - Immediately after reading the test log, invoke `generator_write_test` with the generated source code

### 2. technique: the agent's file-write tool resolves the path within the root and refuses any file outside the configured test directories
file: `packages/playwright/src/mcp/test/generatorTools.ts`
> const resolvedFile = resolveWithinRoot(context.rootPath, params.fileName);
file: `packages/playwright/src/mcp/test/generatorTools.ts`
> throw new Error(`Test file did not match any of the test dirs: ${dirs.join(', ')}`);

### 3. technique: page snapshots are written to a file and only a link enters context; a find tool returns matching nodes with context instead of the whole snapshot
file: `packages/playwright-core/src/tools/backend/response.ts`
> await this._writeFile(resolvedFile, ariaSnapshot);
>           addSection('Snapshot', [resolvedFile.printableLink]);
file: `packages/playwright-core/src/tools/backend/find.ts`
> description: 'Search the accessibility snapshot of the current page for text or a regular expression. Returns matching snapshot nodes with a few lines of surrounding context (like search snippets), each shown under its path from the root of the tree, which is cheaper than capturing the whole snapshot when you only need to locate an element and its ref.',
file: `packages/playwright-core/src/tools/skills/playwright-cli/SKILL.md`
> # limit snapshot depth for efficiency, take a partial snapshot afterwards
> playwright-cli snapshot --depth=4

### 4. technique: tool output files have a size budget; past it, the oldest files are deleted first, skipping files written by the current call
file: `packages/playwright-core/src/tools/backend/response.ts`
> entries.sort((a, b) => a.mtimeMs - b.mtimeMs);
>     for (const entry of entries) {
>       if (total <= maxSize)
>         break;
>       if (this._writtenFiles.has(entry.path))
>         continue;
file: `packages/playwright-core/src/tools/mcp/config.d.ts`
> * Threshold for evicting old output files, in bytes.

### 5. technique: the agent types secrets by name; the tool substitutes the real value, redacts it as `<secret>name</secret>` in every response, and the docs call this a convenience, not a security feature
file: `packages/playwright-core/src/tools/backend/context.ts`
> lookupSecret(secretName: string): { value: string, code: string, isSecret: boolean } {
>     if (!this.config.secrets?.[secretName])
>       return { value: secretName, code: escapeWithQuotes(secretName, '\''), isSecret: false };
file: `packages/playwright-core/src/tools/backend/context.ts`
> text = text.replaceAll(secretValue, `<secret>${secretName}</secret>`);
file: `packages/playwright-core/src/tools/mcp/config.d.ts`
> * Secrets are used to replace matching plain text in the tool responses to prevent the LLM
>    * from accidentally getting sensitive data. It is a convenience and not a security feature,
>    * make sure to always examine information coming in and from the tool on the client.

### 6. technique: the agent job holds no write credentials; it leaves intended GitHub actions in calls.json, and a separate job validates every call (none run if one fails) and rejects patches that touch .github/
file: `.github/workflows/bots.md`
> One rule shapes the design. The agent runs code that nobody reviewed: the repro from the issue,
> sometimes a PR from a stranger. So the job that runs the agent has no credentials that can write.
> The agent leaves files in an output directory, and lists what must happen on GitHub as calls in
> `calls.json`. A fresh job checks the calls and makes them with the credentials of the app. It
> never runs anything from the output directory.
file: `.github/actions/publish-calls/publish-calls.ts`
> // Workflow and action changes would run with this repo's secrets in PR CI.
>   const workflowFiles = git(cwd, 'diff', '--cached', '--name-only', '--no-renames', '-z').split('\0').filter(file => file.startsWith('.github/'));
>   if (workflowFiles.length)
>     throw new Error(`the patch changes workflow files: ${workflowFiles.join(', ')}`);
file: `.github/workflows/bots.md`
> The checks are there to catch mistakes, not to stop an agent that wants to do harm: what the calls
> do is visible and can be undone. When a check fails, no call runs, and the job fails.

### 7. technique: the review context given to the revision agent keeps only comments from users with admin or write permission and from the bot itself
file: `.github/actions/collect-review/action.yml`
> // People with write access are the maintainers. The bot is the app; before the app posted
file: `.github/actions/collect-review/action.yml`
> maintainers.set(author.login, ['admin', 'write'].includes(data.permission));

### 8. technique: an unattended agent run under a credit budget still publishes results written before the budget ran out, because each call marks a complete result and the step continues on error
file: `.github/actions/run-agent/action.yml`
> # A finished result is still useful if the session exhausts its budget.
>     continue-on-error: true
file: `.github/workflows/bots.md`
> The agent writes the whole `calls.json` each time and renames it into place, so the file is never
> half written. A call marks its result as complete: the triage agent writes the `comment` call as
> soon as the note is ready and adds the `pull-request` call only when the proposal is done. A session
> that runs out of budget after it wrote a call is still published.

### 9. instance: the triage guide lists endings that count as a failed run: a next step the agent could take, a decision it could make, a classification instead of work, a hypothesis (unmeasured)
file: `.github/actions/run-agent/guides/triage.md`
> Before you write the note, read its last paragraph. A note that ends in one of these is a failed
> run, whatever else it has:
file: `.github/actions/run-agent/guides/triage.md`
> - **A hypothesis.** "This is probably caused by X." "It looks like a race in Y." Instrument the code
>   and run it here until you know.

### 10. instance: the healer agent is non-interactive and has an exit: when confident the test is right and the app is broken, it marks the test fixme with a comment instead of looping (unmeasured)
file: `packages/playwright/src/agents/playwright-test-healer.agent.md`
> - If the error persists and you have high level of confidence that the test is correct, mark this test as test.fixme()
>   so that it is skipped during the execution. Add a comment before the failing step explaining what is happening instead
>   of the expected behavior.
> - Do not ask user questions, you are not interactive tool, do the most reasonable thing possible to pass the test.
