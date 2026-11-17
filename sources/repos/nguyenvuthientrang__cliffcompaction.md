---
repo: nguyenvuthientrang__cliffcompaction
url: https://github.com/nguyenvuthientrang/cliffcompaction
commit: b48d660ae3c1f6037094d6cfc6b5d9f5938a7957
studied: 2026-11-16
files_read: [README.md, src/cliffcompaction/cliff.py, src/cliffcompaction/engine.py, src/cliffcompaction/hashing.py, src/cliffcompaction/store.py, src/cliffcompaction/config.py, src/cliffcompaction/dialects/base.py, src/cliffcompaction/dialects/anthropic.py, src/cliffcompaction/proxy.py]
---
CliffCompaction: context compaction for coding agents implemented as a transparent HTTP proxy in front of the Anthropic and OpenAI APIs; the agent keeps sending its full history and the proxy swaps in a compacted prefix. The repo reports no measurements (the paper is cited only).

## Items

### 1. idea: Context compaction can live outside the agent, as an API proxy that rewrites history in flight, so the agent needs no change
file: `README.md`
> Autocompaction for coding agents, as a transparent API proxy. Point an agent's base URL at it and long sessions stay under a token budget — the agent is unchanged and unaware.
file: `README.md`
> **Important:** disable your scaffold's own compaction. Under the proxy it sees small prompt counts, so its triggers generally won't fire anyway — but some rewrite history in place, which breaks the prefix matching CliffCompaction relies on.

### 2. technique: Mechanical (no-LLM) summary by content class: tool results kept only if 500 chars or less, tool calls cut to signatures of 150 chars, assistant text kept, head and last 3 turns verbatim, prior summary dropped
file: `README.md`
> 2. If the outgoing size exceeds the threshold, it rebuilds the history as `[head verbatim] + [one CliffCompaction summary message] + [last keep_recent turns verbatim]`, keyed by the original prefix's chain hash.
file: `README.md`
> | Tool results                        | Kept verbatim iff ≤ 500 chars, dropped otherwise          |
> | Tool calls                          | One-line signatures (name + truncated arguments)          |
> | Assistant text & thinking           | Kept in full by default                                   |
file: `src/cliffcompaction/config.py`
> keep_recent: int = 3
file: `src/cliffcompaction/config.py`
> cmd_max_chars: int = 150
file: `src/cliffcompaction/dialects/anthropic.py`
>     """Human text: verbatim (sanity-capped). Tool results: keep iff short.
>     A prior cliff summary: dropped entirely (never merged forward)."""

### 3. technique: A hash chain over canonicalized messages keys a store of compacted prefixes; each request substitutes the longest matching original prefix, excluding volatile fields like cache_control and thinking signatures
file: `src/cliffcompaction/hashing.py`
> h_0 = H(digest_0); h_i = H(h_{i-1} || digest_i). chain[i] identifies
> messages[0..i] independent of volatile serialization details, so prefix
> identity is a single dict lookup.
file: `src/cliffcompaction/store.py`
> An entry holds only (head_len, summary, cut); the substitution for a request
> extending prefix S (|S| = cut) is msgs[:head_len] + [summary] + msgs[cut:].
> Head bytes come from the CURRENT request, so volatile fields (cache_control)
> are never replayed stale. The store is a cache: the compactor is
> deterministic, so lost entries are recomputed identically on demand.
file: `src/cliffcompaction/dialects/anthropic.py`
>     if t == "thinking":
>         # Content only — the signature is provider metadata.
>         return ["thinking", block.get("thinking", "")]

### 4. technique: Escalation ladder when still over budget or on a provider context-length error: keep 1 recent turn, then cap assistant text at 300 chars and drop thinking, then truncate the summary keeping newest parts
file: `src/cliffcompaction/engine.py`
>     # Highest escalation rung applied to this request:
>     # 0 = base config only, 1 = keep_recent=1, 2 = +thought/thinking caps,
>     # 3 = summary truncated to fit (reactive only).
file: `src/cliffcompaction/engine.py`
>         kw: dict = {"keep_recent": 1}
>         if rung >= 2:
>             cap = self.cfg.thought_max_chars
>             kw["thought_max_chars"] = 300 if cap <= 0 else min(cap, 300)
>             kw["keep_thinking"] = False
file: `src/cliffcompaction/engine.py`
>         """Last-resort rung: shrink the existing summary to fit the threshold
>         budget, keeping the NEWEST parts. Degenerates to a header-only summary
>         when no budget remains. Never touches the head or the kept tail.

### 5. technique: A long history arriving at once is compacted by replaying threshold crossings in order, so it yields the same summary as incremental compaction would
file: `src/cliffcompaction/engine.py`
>         Feeds messages in order, compacting whenever the running estimate
>         crosses the threshold; each step drops the prior step's summary, so a
>         long history arriving at once (empty store, late attach) yields the
>         same last-cycle-only summary an incrementally built chain would. With
>         one crossing this is a single compaction.
file: `src/cliffcompaction/engine.py`
>     Every size decision must come through here. The trigger and the replay
>     loop that reproduces past trigger points have to agree on what a message
>     costs; when they don't, the replay finds crossings the trigger never saw
>     and compacts at the wrong depths.

### 6. technique: Harness-injected subagent task notifications are stripped from the compacted region because the next assistant message restates the result
file: `src/cliffcompaction/dialects/base.py`
> # Harness-injected subagent reports inside user messages. Stripped from the
> # compacted region only (summaries): the assistant's next message always
> # restates the result, and the output-file paths are temporary.

### 7. instance: Context middleware fails open: any parse, match or store failure passes the request through verbatim, and a shadow mode logs what would be compacted (unmeasured)
file: `README.md`
> **Fail-open contract:** any failure — unparseable body, no prefix match, store error — means verbatim passthrough.
file: `README.md`
> `--shadow` also works on `cliff enable` — useful to confirm a scaffold's history is prefix-stable before going active.
