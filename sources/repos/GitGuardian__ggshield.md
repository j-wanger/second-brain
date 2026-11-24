---
repo: GitGuardian__ggshield
url: https://github.com/GitGuardian/ggshield
commit: f82d8f3b7fd3b17404cceece5b84b4f7bbef0ad6
studied: 2026-11-16
files_read: [README.md, ggshield/cmd/secret/scan/ai_hook.py, ggshield/verticals/ai/hooks.py, ggshield/verticals/ai/cache.py, ggshield/verticals/ai/mcp.py, ggshield/verticals/ai/models.py, ggshield/verticals/ai/agents/claude_code.py, ggshield/verticals/ai/agents/copilot.py, changelog.d/20261027_170000_achille.mascia_copilot_withholds_tool_output.md, changelog.d/20261028_120100_6d7a_ai_hook_no_keychain_dialog.md, changelog.d/20261027_155000_pierre.leclezio_cursor_composer_record_size.md, changelog.d/20261028_100500_pierre.leclezio_codex_thread_titles.md]
---
A secret-scanning CLI whose AI-hook mode plugs into coding agents' lifecycle hooks (prompt submit, pre-tool-use, post-tool-use) to stop secrets entering prompts, tool calls and tool output, and to log and police MCP tool calls.

## Items

### 1. technique: A guardrail hook scans three points of the agent loop (user prompt, tool input before execution, tool output after) and distinguishes "blocked before leak" from "already in the model's context, consider compromised".
file: `ggshield/verticals/ai/hooks.py`
> HOOK_NAME_TO_EVENT_TYPE = {
> "userpromptsubmit": EventType.USER_PROMPT,
> "userpromptsubmitted": EventType.USER_PROMPT,  # Copilot CLI's native event name
> "beforesubmitprompt": EventType.USER_PROMPT,
> "pretooluse": EventType.PRE_TOOL_USE,
> "pre_tool": EventType.PRE_TOOL_USE,
> "posttooluse": EventType.POST_TOOL_USE,
> "post_tool": EventType.POST_TOOL_USE,
> }
file: `ggshield/verticals/ai/hooks.py`
> The {secrets} {were} exposed to the AI agent and may persist in conversation logs. Consider {them} compromised.
file: `ggshield/verticals/ai/models.py`
> def has_secret_already_leaked(self, payload: HookPayload) -> bool:
> """Whether the secret has already been leaked to the agent.
> 
> By default, this is in PostToolUse hooks, but it can depend on the agent.
> """
> return payload.event_type == EventType.POST_TOOL_USE

### 2. technique: Content can enter context without a tool event, so the hook parses @file mentions in prompts and `cat`/`Get-Content` shell commands into extra file-read payloads and scans those files too.
file: `ggshield/verticals/ai/hooks.py`
> # Scenario 1 (the only one we know about so far):
> # Code assistants don't always trigger a PRE_TOOL_USE event when
> # a file is mentioned in the prompt, especially with an "@" prefix.
file: `ggshield/verticals/ai/hooks.py`
> if content.startswith(("Get-Content ", "cat ")):

### 3. technique: Guardrail fails open: any auth, network or token failure returns an "allow" response whose warning is shown through the agent, saying the action was NOT scanned, instead of crashing or blocking.
file: `ggshield/verticals/ai/hooks.py`
> A failure to scan (missing or unreadable token, unreachable server...)
> must never break the agent: agents interpret a non-zero exit or a raw
> traceback as a block or an error, and the user is never told that
> scanning is broken. Instead we allow the action and surface a warning
> through the agent.
file: `ggshield/verticals/ai/hooks.py`
> return f"{reason} — this action was NOT scanned for secrets. {remediation}"
file: `changelog.d/20261028_120100_6d7a_ai_hook_no_keychain_dialog.md`
> The AI hook no longer shows a macOS Keychain dialog when an agent runs it. When it cannot read the token, it allows the action at once with a warning that says to run `ggshield auth login` in a terminal.

### 4. technique: Per-tool-call latency is cut with a clean-verdict cache keyed on a sha256 of everything the answer depends on (instance, token, config fingerprint, filename, content), TTL 15 minutes, max 500 entries, stored only when no local ignore rule filtered anything.
file: `ggshield/verticals/ai/cache.py`
> VERDICT_CACHE_TTL_SECONDS = 15 * 60
> VERDICT_CACHE_MAX_ENTRIES = 500
file: `ggshield/verticals/ai/cache.py`
> joined = "\0".join(
> (instance, api_key, config_fingerprint(secret_config), filename, content)
> )
> return hashlib.sha256(joined.encode("utf-8", "surrogatepass")).hexdigest()
file: `ggshield/verticals/ai/hooks.py`
> # Per-document: cache only if nothing was filtered out locally,
> # else "no secret" is a verdict about the config, not the content.
> if key and not result.ignored_secrets_count_by_kind:
> store_clean_verdict(key)

### 5. technique: Duplicate hook invocations (several assistants' hook configs firing on one event) are debounced by storing the sha256 of the last stdin payload under a file lock and skipping an identical repeat.
file: `ggshield/verticals/ai/hooks.py`
> Some agents install hooks from multiple assistants, which can invoke ggshield
> twice with the same payload.
> """
> payload_hash = hashlib.sha256(content.strip().encode()).hexdigest()

### 6. technique: One hook handler serves many agents by detecting the caller from the payload, not from the hook config, because agents call other agents' hook formats with their own payloads; per-agent adapters then shape the block response.
file: `ggshield/verticals/ai/hooks.py`
> This is because some tools sloppily support hooks from others. For instance,
> Cursor will call hooks defined in the Claude Code format, but send payload in its own format.
> So we can't assume which tool will call us based on the command line/hook configuration only.
file: `ggshield/verticals/ai/agents/claude_code.py`
> elif result.payload.event_type == EventType.PRE_TOOL_USE:
> response["hookSpecificOutput"] = {
> "hookEventName": "PreToolUse",
> "permissionDecision": "deny",
> "permissionDecisionReason": result.message,
> }

### 7. technique: A block message must not itself re-leak the blocked content: on a blocked prompt the hook asks the agent to suppress the original prompt, and matches in messages are censored.
file: `ggshield/verticals/ai/agents/claude_code.py`
> # Otherwise Claude Code appends "Original prompt:" and the
> # submitted text, secret included, to the block message.
> response["hookSpecificOutput"] = {
> "hookEventName": "UserPromptSubmit",
> "suppressOriginalPrompt": True,
> }
file: `ggshield/verticals/ai/hooks.py`
> match_str = ", ".join(censor_match(m) for m in secret.matches)

### 8. technique: MCP and unrecognised tool arguments are scanned before the call because they may go to external servers, and MCP calls are also sent to a policy API (in parallel with the scan) that can block them; the policy call fails open.
file: `ggshield/verticals/ai/hooks.py`
> # MCP and unrecognized tool arguments can carry secrets bound for
> # potentially external servers. Scan them, like tool_output below.
file: `ggshield/verticals/ai/hooks.py`
> # Both are blocking round trips to the same API, so overlap them. The
> # activity is logged even when the scan blocks.
file: `ggshield/verticals/ai/mcp.py`
> Returns:
> Policy response from the API, or allow if the request fails (fail-open).

### 9. instance: Whether a post-tool block actually withholds output from the model depends on the agent: Copilot CLI replaces blocked tool output with the block reason, so the hook no longer reports such a secret as exposed. (unmeasured)
file: `changelog.d/20261027_170000_achille.mascia_copilot_withholds_tool_output.md`
> Copilot CLI sends the block reason to the model in place of the blocked output, so the secret never reaches it.

### 10. instance: Dropped passing secret-bearing tool output to the assistant with a warning attached; the output is now withheld and replaced by the block message, keeping the secret out of context and the on-disk transcript (unmeasured) (the case to avoid)
file: `CHANGELOG.md`
> - When the AI hook finds a secret in a tool output on Claude Code or Codex, the output is now withheld from the assistant instead of being passed to it with a warning attached. The assistant reads the block message in place of the output, so the secret stays out of its context and out of the session transcript on disk, and the message no longer tells you to revoke a credential the assistant never read.
