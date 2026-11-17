---
repo: agentclientprotocol__agent-client-protocol
url: https://github.com/agentclientprotocol/agent-client-protocol
commit: 0e486bcd6a5ec97bcb31bc97c360996f7f2dc6a7
studied: 2026-11-16
files_read: [README.md, AGENTS.md, docs/protocol/v1/tool-calls.mdx, docs/rfds/client-system-prompt.mdx, docs/rfds/session-compaction.mdx, docs/rfds/subagents.mdx, docs/rfds/proxy-chains.mdx, docs/rfds/end-turn-token-usage.mdx, agent-client-protocol-schema/src/v1/agent.rs, agent-client-protocol-schema/src/v1/client.rs, agent-client-protocol-schema/src/v1/content.rs, agent-client-protocol-schema/src/v1/proxy.rs, agent-client-protocol-schema/src/v2/client.rs]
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
