---
repo: microsoft__playwright-cli-upstream-src
url: https://github.com/j-wanger/na-na-research.git
commit: 7f6ffb015718eef75c5dde3d38a4c5c5e7bf2cd3
studied: 2026-11-16
files_read: [backend_response.ts, backend_verify.ts, cli-daemon_daemon.ts]
---
A seven-file excerpt of Playwright's agent-facing browser backend (shared by Playwright MCP and playwright-cli): how a tool response is assembled for the model (sections, accessibility snapshot, secrets, file outputs) and the assertion tools. The origin URL is the research repo that holds the copy, not Playwright itself.

## Items

### 1. technique: Page snapshots go to a file by default: unless a snapshot is explicitly requested inline, the accessibility-tree YAML is written to a page-*.yml file and the tool result carries only a markdown link to it.
file: `backend_response.ts`
>     const snapshotToFile = this._includeSnapshot !== 'explicit' || !!this._includeSnapshotFileName;
file: `backend_response.ts`
>         if (snapshotToFile) {
>           const suggestedFilename = this._includeSnapshotFileName === '<auto>' ? undefined : this._includeSnapshotFileName;
>           const resolvedFile = await this.resolveClientOutputFile({ prefix: 'page', ext: 'yml', suggestedFilename }, 'Snapshot');
>           await this._writeFile(resolvedFile, ariaSnapshot);
>           addSection('Snapshot', [resolvedFile.printableLink]);

### 2. technique: Output-directory budget: after each response, if files in the output directory exceed outputMaxSize, the oldest files by mtime are deleted until under budget, never those written by the current response.
file: `backend_response.ts`
>     entries.sort((a, b) => a.mtimeMs - b.mtimeMs);
>     for (const entry of entries) {
>       if (total <= maxSize)
>         break;
>       if (this._writtenFiles.has(entry.path))
>         continue;

### 3. technique: Secrets are redacted from everything the model sees: text responses and files written for the model pass through redactSecrets, and generated code substitutes secret names for their values.
file: `backend_response.ts`
>       await fs.promises.writeFile(resolvedFile.fileName, this._context.redactSecrets(data), 'utf-8');
file: `backend_response.ts`
>       { type: 'text', text: sanitizeUnicode(this._context.redactSecrets(serializedText)) },
file: `backend_response.ts`
>       const code = substituteSecrets(renderCode(this._code, codegen), codegen, Object.keys(this._context.config.secrets ?? {}));

### 4. technique: Verification tools are addressed in the snapshot's own vocabulary (role and accessible name as they appear in the snapshot), and each passing check is recorded as a Playwright assertion in the generated code, so the agent's checks become replayable test code.
file: `backend_verify.ts`
>       role: z.string().describe('ROLE of the element. Can be found in the snapshot like this: \`- {ROLE} "Accessible Name":\`'),
file: `backend_verify.ts`
>         response.addAction({ name: 'assertVisible', selector: locatorSelector(resolved) });

### 5. technique: Tool results are fixed markdown sections (Error, Result, Ran Playwright code, Page, Snapshot, Events), and tab and page headers are added only when a snapshot is taken or a tab changed, keeping unchanged state out of context.
file: `backend_response.ts`
>     if (this._includeSnapshot !== 'none' || tabHeaders.some(header => header.changed)) {
file: `backend_response.ts`
>     const rawSections = ['Error', 'Result', 'WebMCP tools', 'Snapshot'] as const;
