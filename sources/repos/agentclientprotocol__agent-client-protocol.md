---
repo: agentclientprotocol__agent-client-protocol
url: https://github.com/agentclientprotocol/agent-client-protocol
commit: 0e486bcd6a5ec97bcb31bc97c360996f7f2dc6a7
studied: 2026-11-16
files_read: [README.md, AGENTS.md, docs/protocol/v1/tool-calls.mdx, docs/rfds/client-system-prompt.mdx, docs/rfds/session-compaction.mdx, docs/rfds/subagents.mdx, docs/rfds/proxy-chains.mdx, docs/rfds/end-turn-token-usage.mdx, agent-client-protocol-schema/src/v1/agent.rs, agent-client-protocol-schema/src/v1/client.rs, agent-client-protocol-schema/src/v1/content.rs, agent-client-protocol-schema/src/v1/proxy.rs, agent-client-protocol-schema/src/v2/client.rs, docs/rfds/v2/background-work.mdx, docs/rfds/v2/prompt.mdx, docs/rfds/mcp-over-acp.mdx, docs/rfds/session-fork.mdx, docs/rfds/v2/session-resume-replay.mdx, docs/rfds/v2/permission-requests.mdx, docs/rfds/plan-operations.mdx, docs/rfds/session-notices.mdx, docs/rfds/session-status.mdx, docs/rfds/custom-llm-endpoint.mdx, docs/rfds/tool-call-name.mdx, docs/rfds/session-usage.mdx, docs/protocol/v1/security.mdx, docs/protocol/v1/cancellation.mdx, docs/rfds/elicitation.mdx, docs/rfds/additional-directories.mdx, docs/rfds/v2/diff-file-states.mdx, docs/rfds/v2/tool-call-updates.mdx, docs/rfds/v2/terminal-output.mdx, docs/rfds/meta-propagation.mdx, docs/protocol/v2/prompt-lifecycle.mdx, docs/protocol/v1/session-modes.mdx, agent-client-protocol-schema/src/v2/tool_call.rs, agent-client-protocol-schema/src/v2/elicitation.rs, agent-client-protocol-schema/src/v2/agent.rs]
deepened: 2026-11-16
---
The Agent Client Protocol (ACP) spec and Rust schema crate: a JSON-RPC protocol between code editors (clients) and coding agents, covering sessions, prompt turns, tool calls, permissions, plans and, in RFDs, system prompts, compaction, subagents and proxies.

## Items

### 1. idea: Client-supplied behavioral instructions belong in the model's system/developer slot, not prepended to user messages, where they compete with user content.
file: `docs/rfds/client-system-prompt.mdx`
> Allow clients to provide system-level instructions for a session in ACP v1 and v2. Today, ACP has no mechanism for a client to deliver system-level instructions to an agent — the only content a client can send is user-role messages via `session/prompt`. This means behavioral instructions, persona definitions, and platform context all compete with user content in the same message role, instead of reaching the instructions the agent gives the model at system level.

### 2. technique: Session-scoped system prompt with two modes: append (mandatory, added to the agent's own instructions with system-level precedence) and override (opt-in capability, replaces only agent-authored instructions, not tools or permissions); mode must be explicit.
file: `agent-client-protocol-schema/src/v1/agent.rs`
>     /// Required. Agents MUST return an error for a mode they do not support rather than
>     /// treating it as `append` or `override`.
>     pub mode: SystemPromptMode,
file: `agent-client-protocol-schema/src/v1/agent.rs`
>     /// Add the content to the Agent's own instructions rather than replacing them.
>     ///
>     /// Every Agent that advertises `sessionCapabilities.systemPrompt` supports this mode.
>     /// Agents SHOULD give the content system-level precedence, for example in the
>     /// model's system prompt or developer instructions rather than in user-turn
>     /// content. Where it is placed and how it is formatted is implementation-defined.
file: `docs/rfds/client-system-prompt.mdx`
> - **`"override"`**: the client content replaces the agent's built-in default instructions. This mode only changes the instructions the agent itself authors: it does not change tool availability, MCP servers, permissions, or session configuration. Context the agent supplies from the workspace or environment — project instruction files such as `AGENTS.md`, environment details, skill listings — **MAY** still be included; every harness surveyed keeps some of it (see FAQ), and agents **SHOULD** document what they keep. Clients that use override take responsibility for any tool guidance or safety instructions the agent's default prompt provided. This mode is opt-in on both sides: agents advertise it via the `mode.override` sub-capability, and clients **MUST NOT** request it unless advertised.

### 3. technique: Context compaction is a first-class, ID-addressed event in the session timeline (start, completion, optional streamed summary of retained context) rather than an ordinary agent message.
file: `docs/rfds/session-compaction.mdx`
> Agents currently have to omit compaction, use an implementation-specific
> update, or describe it through an ordinary agent message. An agent message is
> the wrong semantic shape.
file: `agent-client-protocol-schema/src/v2/client.rs`
>     /// A context compaction has been created or updated.
>     CompactionUpdate(CompactionUpdate),
>     /// A content block appended to a context compaction's retained summary.
>     CompactionSummaryChunk(CompactionSummaryChunk),

### 4. technique: Subagents are exposed as their own child sessions linked to the parent, with inter-session messages carried as session messages (not tool-call content), so clients can render, attribute and cancel each worker separately.
file: `docs/rfds/subagents.mdx`
> Agents therefore have to flatten subagent activity into the parent session,
> hide it, or encode it in custom tool calls. Clients cannot reliably:
file: `agent-client-protocol-schema/src/v2/client.rs`
>     /// Announces a child session created and owned by this session, or updates
>     /// that ownership association's metadata.
>     #[cfg(feature = "unstable_subagents")]
>     SubagentUpdate(SubagentUpdate),

### 5. technique: Agent extensions as proxies chained between client and agent through a conductor, which can inject context or filter tools/responses, unlike MCP servers that sit behind the agent.
file: `docs/rfds/proxy-chains.mdx`
> However, MCP servers are fundamentally limited because they sit "behind" the agent. They can provide tools and respond to function calls, but they cannot:
file: `docs/rfds/proxy-chains.mdx`
> We propose implementing _agent extensions_ via ACP _proxies_, a new kind of component that sits between the client and the agent, forwarding (and potentially altering or introducing) messages. Because proxies can do anything a client could do, they serve as a universal extension mechanism that can subsume AGENTS.md, hooks, MCP servers, etc.
file: `agent-client-protocol-schema/src/v1/proxy.rs`
> /// version, unless the conductor supports only a lower one. Before answering successfully,
> /// the proxy MUST forward an `initialize` request to its successor through `proxy/successor`.

### 6. technique: Tool-call permission requests offer four choice kinds (allow once, allow always, reject once, reject always) so a user's decision can be remembered per operation; clients may auto-answer from settings.
file: `agent-client-protocol-schema/src/v1/client.rs`
> pub enum PermissionOptionKind {
>     /// Allow this operation only this time.
>     AllowOnce,
>     /// Allow this operation and remember the choice.
>     AllowAlways,
>     /// Reject this operation only this time.
>     RejectOnce,
>     /// Reject this operation and remember the choice.
>     RejectAlways,
file: `docs/protocol/v1/tool-calls.mdx`
> Clients **MAY** automatically allow or reject permission requests according to the user settings.

### 7. technique: Lenient parsing only where a fallback means less (display annotations, metadata); values the receiver acts on stay strict and fail with -32602 rather than silently doing something else.
file: `AGENTS.md`
> - Use `DefaultOnError`/`VecSkipError` only when the fallback means less (no metadata, an unsupported capability, a missing display item). If the receiver acts on the value (runs, reads, connects, or applies something), keep it strict so a request fails with `-32602` instead of silently doing something else; use `DefaultOnNull` on such lists so `null` still means empty.
file: `agent-client-protocol-schema/src/v1/content.rs`
>     /// Optional annotations that help clients decide how to display or route this content.
>     #[serde_as(deserialize_as = "DefaultOnError")]

### 8. instance: Per-turn token usage stays a draft because input/output/reasoning/cache categories do not map cleanly across providers and totals are ambiguous between turn and session (unmeasured).
file: `docs/rfds/end-turn-token-usage.mdx`
> - **Provider mismatch** - Input, output, reasoning, and cache token categories do not map cleanly across all providers
> - **Ambiguous totals** - It is unclear whether reported values should describe only the completed turn or cumulative session usage

### 9. technique: Background work (backgrounded shells, watchers, scheduled wakeups, background subagents) is listed as a complete snapshot on every session state update, because "idle" only means ready for a prompt; an omitted list means "not reported", never "nothing running", and agent housekeeping is left out
file: `docs/rfds/v2/background-work.mdx`
> - **Clients can't tell whether the session is quiet.** `idle` means ready for a new prompt, not "nothing is running". Clients can't safely show a session as done, close it to save resources, or warn the user that closing will stop a dev server.
file: `docs/rfds/v2/background-work.mdx`
> **Background work is work the user can reason about.** It is something the user or the model started and that the user may want to stop or leave to finish. Internal housekeeping that the agent starts on its own, such as memory consolidation or an auto-started watcher, is not background work in this sense. The Agent **SHOULD NOT** list it, because a Client could only show it as unexplained activity or warn about it before close. If housekeeping needs to be visible, the Agent represents it as a tool call and lists it like any other work.
file: `agent-client-protocol-schema/src/v2/client.rs`
>     /// Work running independently of foreground work, as a complete snapshot.
>     ///
>     /// Optional. Omitted and `null` are equivalent and mean the Agent is not reporting
>     /// background work, not that nothing is running. `[]` means no background work is
>     /// running. An Agent that reports background work MUST include it on every state
>     /// update for the session. A malformed list is treated as not reported.
file: `agent-client-protocol-schema/src/v2/tool_call.rs`
>     /// The tool call has started, is not running now, and will not continue until
>     /// something resumes it. It may return to `in_progress` any number of times.
>     Paused,

### 10. technique: A prompt request is acknowledged when the user message is inserted into the conversation, not when the turn ends; the response carries an agent-assigned message ID, prompts sent while work is active are held and inserted in order rather than rejected, and agents may start work without any prompt
file: `docs/rfds/v2/prompt.mdx`
> For this method, **acceptance means insertion**: the agent has added the user message to its ACP conversation, with a `messageId` and a position relative to other messages. Receiving the request, assigning an ID, or holding the input for later insertion is not acceptance.
file: `agent-client-protocol-schema/src/v2/agent.rs`
>     /// Identifies the user message inserted into the ACP conversation.
file: `docs/protocol/v2/prompt-lifecycle.mdx`
> Clients **MAY** send `session/prompt` in any state, including while foreground work is `running` or `requires_action`. The Agent either inserts the prompt right away or holds it and inserts it later. Held prompts are inserted in the order they were received. What inserting during active work means, such as steering the current turn or starting the next one, is up to the Agent. Agents **MUST NOT** reject a prompt only because foreground work is active.
file: `agent-client-protocol-schema/src/v2/client.rs`
> /// Agent-initiated work does not require a prompt request or a synthetic user
> /// message.

### 11. technique: Turn endings are typed so a client can tell limits (token cap, model-request cap) from refusal, user cancellation and failure; errors thrown while aborting must still be reported as cancelled, and failed work first marks its unfinished tool calls failed
file: `agent-client-protocol-schema/src/v2/agent.rs`
>     /// The active work ended because the agent reached the maximum number of
>     /// model requests for the foreground work.
>     MaxTurnRequests,
>     /// The active work ended because the agent refused to continue.
>     Refusal,
file: `agent-client-protocol-schema/src/v2/agent.rs`
>     /// Agents MUST report this stop reason on an idle `state_update` when
>     /// cancellation ends active foreground work, even if aborting causes
>     /// exceptions. Agents MUST catch these errors and report `cancelled`, not
>     /// `error`.
file: `docs/protocol/v2/prompt-lifecycle.mdx`
> Before reporting the failure, the Agent **SHOULD** give each tool call that the failed work left unfinished a terminal status, using `failed` for calls that did not complete. Listed [background work](#background-work), and tool calls that reference a listed terminal, are not part of the failed work and keep running. A failure does not undo the insertion or any side effects the work already had, such as tools that ran. Sending the prompt again submits a new message.
file: `docs/protocol/v2/prompt-lifecycle.mdx`
> - A failure the Agent recovers from while work continues, such as a retried model request or a failed tool call, is reported with a [notice](#session-notices) or a tool call whose status is `failed`, and does not change the state.

### 12. instance: Forking a session lets side tasks (summaries, PR descriptions, potentially subagents) use the full current context without adding to the user's history (unmeasured)
file: `docs/rfds/session-fork.mdx`
> Imagine we want to summarize the current conversation to use it in a future chat. If we send a message
> asking for the summary, it will become part of its context, affecting future user interactions.
> Therefore we want to be able to fork a session, issue additional messages, and then close the fork.
file: `docs/rfds/session-fork.mdx`
> We will be able to implement functionality that requires using the current chat
> without polluting its history, ranging from summaries to potentially subagents.

### 13. instance: Agents push context-window use (tokens used, window size, cached tokens included) to the client, which warns at 75-90%, recommends a new session or summary at 90-95% and handoff above 95% (unmeasured)
file: `agent-client-protocol-schema/src/v1/client.rs`
> /// Context window and cost update for a session.
file: `docs/rfds/session-usage.mdx`
> | 75-90%     | Yellow indicator, suggest "Context filling up"                   |
> | 90-95%     | Orange indicator, recommend "Start new session or summarize"     |
> | > 95%      | Red indicator, warn "Next prompt may fail - handoff recommended" |
file: `docs/rfds/session-usage.mdx`
> Yes. Cached tokens still occupy context window space even when they are cheaper to process. Context window usage should include all tokens currently in context.
file: `docs/rfds/session-usage.mdx`
> **Client calculates everything** - Rejected because clients do not know the agent's tokenizer, exact context window size, model routing, or pricing.

### 14. instance: The trust model treats tool, file and MCP results as data, makes permission prompts advisory (the agent must honor them itself), and asks agents to request permission before sending data off the machine after reading untrusted content or writing files that control execution or approval (unmeasured)
file: `docs/protocol/v1/security.mdx`
> - Permission requests are advisory: the Agent performs its own operations and is responsible for honoring the user's decision. The Client performs [file system](/protocol/v1/file-system) and [terminal](/protocol/v1/terminals) operations itself.
file: `docs/protocol/v1/security.mdx`
> - Agents **SHOULD** treat embedded resources, files, tool results, and MCP results as data, not as user instructions.
> - Agents **SHOULD** request permission before sending data off the machine after reading untrusted content.
> - Agents **SHOULD** request permission before writing files that control execution or approval, such as version-control hooks, editor or Agent settings, and MCP configuration.
file: `docs/protocol/v1/security.mdx`
> A user can approve a harmful operation, prompt injection can steer operations the user allowed, and an Agent can act without asking.

### 15. instance: Clients treat agent-authored display text as hostile: reveal bidirectional, zero-width and tag characters in commands, paths and permission requests, and do not auto-fetch agent-supplied URIs, since a request URL can leak data (unmeasured)
file: `docs/protocol/v1/security.mdx`
> - Clients **SHOULD** reveal or remove bidirectional, zero-width, and tag characters in commands, paths, URLs, diffs, and permission requests.
file: `docs/protocol/v1/security.mdx`
> - Clients **SHOULD** render images from `data` and **SHOULD NOT** fetch Agent-supplied remote URIs without user action. A request can leak data through its URL.

### 16. technique: Agents collect secrets through a URL elicitation mode, an out-of-band browser flow whose inputs never enter the protocol, client or model context; forms and turn text are never a fallback for credentials, and elicitation stays separate from permission requests
file: `agent-client-protocol-schema/src/v2/elicitation.rs`
>     /// URL-based elicitation where the client directs the user to a URL.
>     Url(ElicitationUrlMode),
file: `docs/rfds/elicitation.mdx`
> **URL mode** (out-of-band): Agents direct users to external URLs for sensitive interactions. Inputs entered during the interaction do not transit over ACP or enter the Client or model context (OAuth flows, payments, credential collection, etc.).
file: `docs/rfds/elicitation.mdx`
> - Never use a form or turn text as a fallback for secrets or credentials; use another safe out-of-band flow or fail the operation
file: `docs/rfds/elicitation.mdx`
> We recommend keeping them separate. Permission requests are fundamentally security decisions—allowing a tool call to proceed is distinct from the model asking for clarification or collecting user preferences. Keeping these separate allows clients to:

### 17. instance: A client can supply tools to the agent over the agent connection it already has, executing them inside its own process or sandbox with no extra listener, and each tool request carries its own context instead of relying on a session (unmeasured)
file: `docs/rfds/mcp-over-acp.mdx`
> Requiring a separate HTTP listener or subprocess for those tools creates an extra communication path and makes isolation harder. Native MCP-over-ACP keeps the interaction on the authorized ACP channel. It works directly between a client and an agent; proxy chains are useful but not required.
file: `docs/rfds/mcp-over-acp.mdx`
> Every operation carries its own MCP version, client capabilities, and other request context. Nothing about a previous request establishes that context for the next one. A subscription may keep one request alive; that is not a session for unrelated calls.

### 18. instance: Leaving a plan or architect mode is a tool the model calls when it judges itself ready to implement, gated by a permission prompt whose options pick auto-accept or manual approval for the next mode (unmeasured)
file: `docs/protocol/v1/session-modes.mdx`
> A common case where an Agent might switch modes is from within a special "exit mode" tool that can be provided to the language model during plan/architect modes. The language model can call this tool when it determines it's ready to start implementing a solution.
file: `docs/protocol/v1/session-modes.mdx`
>         "name": "Yes, and auto-accept all actions",

### 19. instance: Tool calls carry the programmatic tool name next to the display title and coarse kind, so clients and evals can count which tools an agent used without parsing titles or raw input (unmeasured)
file: `docs/rfds/tool-call-name.mdx`
> Many different tools can share the same kind, and titles may be localized or
> generated from the tool input. Clients therefore cannot reliably show whether
> an Agent used `read_file`, `grep`, `run_command`, or another tool. Inferring the
> tool from `title` or `rawInput` would be brittle and implementation-specific.
>
> This is particularly helpful in an eval context as well, where you want to track
> metrics of various tool uses.

### 20. instance: W3C trace-context keys (traceparent, tracestate, baggage) are reserved as root keys of request metadata so the same instrumentation correlates traces across the agent protocol and MCP (unmeasured)
file: `docs/rfds/meta-propagation.mdx`
> > Clients may propagate fields to the agent for correlation purposes, such as `requestId`. The following root-level keys in `_meta` **SHOULD** be reserved for [W3C trace context](https://www.w3.org/TR/trace-context/) to guarantee interop with existing MCP implementations and OpenTelemetry tooling:
file: `docs/rfds/meta-propagation.mdx`
> - Same instrumentation (OpenInference, etc.) works for both ACP and MCP.
> - Observability tools can correlate traces across protocols.
