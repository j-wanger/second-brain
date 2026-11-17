---
repo: microsoft__playwright-mcp
url: https://github.com/microsoft/playwright-mcp
commit: ec572ee8354015293bed67145db21eed386e876d
studied: 2026-11-16
files_read: [README.md, CLAUDE.md, config.d.ts, .claude/skills/playwright-triage/SKILL.md, .github/workflows/triage.yml, src/README.md]
---
The npm packaging of Playwright's MCP browser-automation server (the server source lives upstream in microsoft/playwright, not here), plus an unattended agent triage pipeline run from GitHub Actions. Tool behaviour is documented here but implemented upstream, so tool-level items are instances.

## Items

### 1. technique: Run the coding agent with no write credentials; it records intended GitHub actions in calls.json, and a fresh job holding the app token validates those calls as data and executes them, never running code from the agent's artifact.
file: `.github/workflows/triage.yml`
> # Copilot triages and fixes an issue, or works on a task given by hand, without write credentials.
> # The agent leaves the calls to make on GitHub in calls.json. A fresh job posts the run link on the
> # issue first. After the agent, a fresh job checks the calls and makes them using the app: it opens
> # the fix as a draft PR, so CI runs on it, and comments on the issue.
file: `.github/workflows/triage.yml`
> # Never execute code or scripts from the artifact in the app job. The calls are data.

### 2. technique: When an unattended agent run ends without leaving its required issue comment, the publish job appends a fallback comment stating why (runner setup failed, session failed or ran out of budget, or ended silently).
file: `.github/workflows/triage.yml`
> if [[ "$SETUP" == "failure" ]]; then
>           reason="setting up the runner failed"
>         elif [[ "$AGENT" == "failure" ]]; then
>           reason="the Copilot session failed or ran out of budget"
>         else
>           reason="the session ended without a comment"
>         fi

### 3. idea: For coding agents, a CLI exposed through skills is more token-efficient than an MCP server because it avoids loading large tool schemas and verbose page trees into context; MCP fits loops that need persistent state and rich introspection.
file: `README.md`
> - **CLI**: Modern **coding agents** increasingly favor CLI–based workflows exposed as SKILLs over MCP because CLI invocations are more token-efficient: they avoid loading large tool schemas and verbose accessibility trees into the model context, allowing agents to act through concise, purpose-built commands.

### 4. instance: Give the agent a structured accessibility snapshot with element refs instead of screenshots, so actions target exact references and no vision model is needed (unmeasured).
file: `README.md`
> - **Fast and lightweight**. Uses Playwright's accessibility tree, not pixel-based input.
> - **LLM-friendly**. No vision models needed, operates purely on structured data.
> - **Deterministic tool application**. Avoids ambiguity common with screenshot-based approaches.

### 5. instance: Keep large observations out of context: a find tool searches the page snapshot and returns matching nodes with a few lines of context, snapshots can be depth-limited or saved to a file instead of returned (unmeasured).
file: `README.md`
> - Description: Search the accessibility snapshot of the current page for text or a regular expression. Returns matching snapshot nodes with a few lines of surrounding context (like search snippets), each shown under its path from the root of the tree, which is cheaper than capturing the whole snapshot when you only need to locate an element and its ref.
file: `README.md`
> - `filename` (string, optional): Save snapshot to a file instead of returning it in the response. Relative file names are resolved against the workspace root.
>     - `depth` (number, optional): Limit the depth of the snapshot tree

### 6. instance: Redact known secrets and named URL parameters from tool responses before the LLM sees them, explicitly labelled a convenience rather than a security boundary; client-level permissions remain the real control (unmeasured).
file: `config.d.ts`
> * Secrets are used to replace matching plain text in the tool responses to prevent the LLM
>    * from accidentally getting sensitive data. It is a convenience and not a security feature,
>    * make sure to always examine information coming in and from the tool on the client.
file: `config.d.ts`
> * easily worked around, so always rely on client-level permissions for true security.
