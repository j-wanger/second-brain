---
repo: eous__turnstone-memory
lens: coverage
---
## Items

### instance: In Turnstone, the mid-turn interjection queue silently truncated messages over 2000 characters and could not carry attachments, so oversized or attachment-bearing messages now skip it and wait for a fresh turn instead (unmeasured)
file: `collections/turnstone/project_compaction_visibility.md`
> routed command-window sends through the mid-TURN interjection queue → 2000-char silent truncation
file: `collections/turnstone/project_compaction_visibility.md`
> `defer_fidelity=True` refuses the interjection fallback for oversized (>2000 silently truncates!) / attachment entries INSIDE _enqueue (atomic under ws._lock) → wait-for-slot → fresh spawn; NO give-up bound (queued ack never silently dropped while ws lives)
file: `collections/turnstone/project_paste_to_attachment.md`
> - A companion message is still required. Attachment-bearing turns wait for
>   an idle retry instead of joining the text-only interjection queue.
decision: harness-engineering/9 (condition): A condition for choosing queue over steer: the steer channel may lose fidelity (length cap, no attachments), so such messages must wait for a full turn.

### instance: A Turnstone memory note cites the Sonnet 5.5 prompting guide: user text placed inside a tool_result block is where the model most often reads injected text, so mid-turn user input belongs in a user-turn text block after the last tool_result (unmeasured)
file: `collections/turnstone/project_mid_conversation_system_messages.md`
> provider feature" below). On the fold path, an operator turn that follows tool results is
> appended to the last tool message, so the Anthropic converter carries it *inside* that
> `tool_result` block (verified by probing `fold_system_turns` + `_convert_messages`). The
> Sonnet 5.5 prompting guide ("Mid-turn user messages") says user text inside a
> `tool_result` block is the placement the model most often takes for injected text; a
> `system` message right after the tool results can draw the same reading. Its recommended
> shape for mid-turn user input, a user-turn text block after the last `tool_result`, is not
> implemented.
decision: harness-engineering/9 (condition): How a steer is placed matters: steering by appending to the last tool result (as some harnesses do) risks the model treating the user's message as injected text.
