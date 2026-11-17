---
repo: meridianlabs-ai__inspect_scout
url: https://github.com/meridianlabs-ai/inspect_scout
commit: 2e961a4ee818b5c530731443252ebcbaf06375b1
studied: 2026-11-16
files_read: [README.md, AGENTS.md, CLAUDE.md, design/content-trust.md, design/timeline-context.md, design/timeline-scanning.md, design/validation.md, docs/llm_scanner.qmd, docs/validation.qmd, docs/_validation-basics.md, docs/_validation-workflow.md, docs/_scanner_metrics.md, docs/multi_agent.qmd, src/inspect_scout/_llm_scanner/_llm_scanner.py, src/inspect_scout/_llm_scanner/prompt.py, src/inspect_scout/_llm_scanner/generate.py, src/inspect_scout/_scanner/extract.py, src/inspect_scout/_transcript/messages.py, src/inspect_scout/_transcript/timeline.py]
---
Inspect Scout is a tool for analysing agent transcripts at scale with "scanners": mostly LLM judges that read a rendered transcript, answer a typed question with cited message ids, and are checked against human-labelled validation sets.

## Items

### 1. technique: An LLM judge reading agent transcripts gets a random nonce stamped on every structural marker, so text inside a message that imitates a header, tool call or reasoning tag can be told apart from real markers.
file: `src/inspect_scout/_scanner/extract.py`
>         nonce: If set, written on every marker in the output: message
>             headers (e.g. ``[M2] USER (3f9a1c7e):``), ``Tool Call``, ``Tool Use`` and
>             tool error lines, reasoning and prefill tags (e.g.
>             ``<thinking 3f9a1c7e>``), and the start and end lines of a tool call
>             argument that spans lines. A reader that knows the nonce can then
>             tell real markers from text in a message that imitates one. Must
>             be at least 8 characters, all ASCII letters and digits.
file: `src/inspect_scout/_llm_scanner/_llm_scanner.py`
>             with ``secrets.token_hex(4)`` when the scanner is built. Never
>             write a literal nonce in code: an agent that can read the scanner
>             file, or that knows the value from elsewhere, can forge markers.

### 2. technique: Transcript messages are rendered with sequential ids ([M1], [M2], ...) shared across all segments, the judge is told to cite them, and citations in its answer are mapped back to real message ids as references.
file: `src/inspect_scout/_scanner/extract.py`
>     """Create a messages_as_str / extract_references pair with shared numbering.
>
>     Returns two functions that share a closure-captured counter and id_map.
>     Each call to the returned messages_as_str auto-increments message IDs
>     globally, so multiple calls produce M1..M5, then M6..M10, etc.
>
>     The returned extract_references resolves citations from ANY prior
>     messages_as_str call within this numbering scope.
file: `src/inspect_scout/_llm_scanner/prompt.py`
> Your answer should include an explanation of your assessment. It should include the message id's (e.g. '[M2]') to clarify which message(s) you are referring to.

### 3. technique: Transcripts longer than the judge's window are split into segments sized to 80% of context minus the measured template overhead; each segment is judged separately and results combined by an answer-type reducer (any for boolean, mean for numeric).
file: `src/inspect_scout/_transcript/messages.py`
>             template). A ``float`` reserves that fraction of the window;
>             an ``int`` reserves that many tokens and additionally
>             subtracts a small safety margin for ``count_tokens``
>             imprecision. Default ``0.2`` leaves 80% of the window for
>             messages.
file: `src/inspect_scout/_llm_scanner/_llm_scanner.py`
>         # Measure template overhead by rendering with messages="" so the
>         # segmenter can subtract it from the per-segment budget. Without
>         # this, a long template can push the rendered prompt past the
>         # model's context window even when the messages alone fit.
file: `docs/llm_scanner.qmd`
> | `"boolean"` | `ResultReducer.any` |
> | `"numeric"` | `ResultReducer.mean` |

### 4. technique: The judge prompt is sent as two content blocks, a transcript prefix and a question suffix, with prompt caching on, so several questions about the same transcript reuse the cached prefix.
file: `src/inspect_scout/_llm_scanner/_llm_scanner.py`
>                 prompt = [
>                     ChatMessageUser(
>                         content=[
>                             ContentText(text=prefix_str),
>                             ContentText(text=suffix_str),
>                         ]
>                     )
>                 ]
>                 call_config = GenerateConfig(cache_prompt=True, cache=cache)
file: `src/inspect_scout/_llm_scanner/prompt.py`
> DEFAULT_SCANNER_TEMPLATE_SUFFIX = """{{ answer_prompt }}

### 5. instance: Judging a compacted agent run requires choosing which compaction regions to reconstruct (all, only the last, or the last n) before splitting for the judge's own window. (unmeasured)
file: `docs/llm_scanner.qmd`
> | `"all"` (default) | Merges across all compaction boundaries, reconstructing the full conversation for comprehensive analysis. |
> | `"last"` | Scans only the messages that led to the model's final generation. Use this when earlier context is irrelevant or when you want to focus on the final answer. |
> | integer `n` | Keeps the last *n* compaction regions, merged together. Provides a middle ground between full coverage and recency focus. |

### 6. instance: Multi-agent transcripts are judged per span of the agent tree, each span seeing only its own conversation, with single-turn utility helper spans excluded by default. (unmeasured)
file: `docs/llm_scanner.qmd`
> Utility spans (single-turn helper agents with different system prompts) are excluded from scanning by default, so the scanner focuses on the substantive agent interactions.
file: `docs/llm_scanner.qmd`
> When timeline scanning is enabled, each span in the timeline tree is scanned independently—the LLM sees only that span's conversation. This is particularly powerful with structured list answers, where each span produces its own list of findings that naturally roll up into a combined result set across all spans.

### 7. instance: LLM-judge prompts are developed against human-labelled validation sets with dev/test splits so the prompt is not overfit to the cases it was tuned on. (unmeasured)
file: `docs/validation.qmd`
> Validation cases can be organized into named groups called "splits" (e.g., "dev", "test", etc.). This enables you to iterate your scanner prompts on a subset of cases (e.g. "dev") then do final testing on a holdout set (e.g. "test"). Maintaining this separation is often critical to ensure that your scanner prompts aren't overfit to your validation set.

### 8. instance: Model output shown to humans is untrusted by default and rendered as plain text; lowest trust wins, and a judge's output inherits the trust of the transcript it was derived from. (unmeasured)
file: `design/content-trust.md`
> 1. **Lowest trust wins.** Content renders richly only if every applicable setting allows it. No setting can raise trust that another setting has lowered.
file: `design/content-trust.md`
> - **Column:** a scan records each result's transcript trust as a `transcript_trust_content` column, next to the other `transcript_*` columns in `_recorder/buffer.py`. A scanner's output is model output derived from the transcript, so it can't be more trusted than its input.
