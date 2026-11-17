---
repo: kucherenko__jscpd
url: https://github.com/kucherenko/jscpd
commit: cbd542396ba309598f418f5e53ab1ca6214cdba5
studied: 2026-11-16
files_read: [README.md, docs/ai-ready.md, benchmark/BENCHMARK.md, skills/jscpd/SKILL.md, skills/code-migration/SKILL.md, rust/crates/cpd/src/mcp/tools.rs, rust/crates/cpd/src/mcp/project.rs, rust/crates/cpd-reporter/src/ai.rs, rust/crates/cpd/src/compare/mod.rs]
---
A copy-paste (clone) detector for source code in many languages, with an LLM-oriented compact reporter, agent skills for refactoring and porting workflows, and an MCP server exposing clone checks as tools.

## Items

### 1. technique: A tool-output reporter built for LLM context: one line per result, shared directory prefix factored out, no code fragments, a one-line summary after `---`.
file: `rust/crates/cpd-reporter/src/ai.rs`
> let prefix = parts_a[..common_len].join("/");
>     let rem_a = parts_a[common_len..].join("/");
>     let rem_b = parts_b[common_len..].join("/");
>     format!("{}/ {}:{} ~ {}:{}", prefix, rem_a, range_a, rem_b, range_b)
file: `benchmark/BENCHMARK.md`
> - **Common-path-prefix compression**: Shared directory prefixes are factored out (e.g., `fixtures/clike/ file1.cpp:1-88 ~ file2.cpp:1-88` instead of two full paths)
> - **No code fragments**: Source code content is omitted — only file paths and line ranges are reported

### 2. finding: The compact `ai` reporter used ~2,800 tokens for 212 clones (13 tokens/clone) versus ~23,000 for the console reporter, an 8× reduction; a second doc reports ~1,100 vs ~5,400 tokens (~79% fewer) on the same 212 clones.
file: `benchmark/BENCHMARK.md`
> The AI reporter uses **~2,800 tokens** for 212 clones (13 tokens/clone) — an **8× reduction** versus the console reporter (~23,000 tokens, 110 tokens/clone). This makes it practical to include full CPD results in an LLM prompt context window.
file: `docs/ai-ready.md`
> Benchmarked on the `fixtures/` directory (212 clones, 347 files):
file: `docs/ai-ready.md`
> | `console` (default) | ~21,800 chars | ~5,400 |
> | `ai` | ~4,500 chars | ~1,100 |
>
> ~79% fewer tokens than the default console reporter.
limits: token counts are estimates, tokenizer not named; one fixture corpus; the two docs disagree on absolute counts and file count (347 vs 547 files), so the figures are not from one consistent run.

### 3. technique: MCP tool result lists are capped (default 100) so a large result cannot flood the model's context; the full count is always returned and a cut list carries a note telling the model to pass a higher `limit`.
file: `rust/crates/cpd/src/mcp/tools.rs`
> /// Default cap on the entries of a list, so a heavily duplicated project
> /// does not flood the model's context.
> const DEFAULT_LIMIT: usize = 100;
file: `rust/crates/cpd/src/mcp/tools.rs`
> (total > limit).then(|| format!("{what} truncated to {limit}; pass a higher 'limit' for more"))

### 4. technique: Bad tool arguments return an MCP tool error (`isError: true`) whose message says what to fix, so the model can correct and retry; only unknown tools or malformed requests become protocol errors.
file: `rust/crates/cpd/src/mcp/tools.rs`
> //! A tool call with arguments a tool cannot use is answered with a tool
> //! error (`isError`), which the model reads and can correct; only an
> //! unknown tool or a malformed request is a protocol error.

### 5. technique: When a capability needs a large resource the server will not fetch itself (a 548 MB embedding model), the tool result lists that kind under `unavailable` with the reason, so the assistant can ask the user before downloading.
file: `rust/crates/cpd/src/mcp/tools.rs`
> /// The kinds that could not be looked for, as a result shows them.
> fn unavailable(found: &[(&'static str, String)]) -> Option<Value> {
file: `docs/ai-ready.md`
> Semantic clones need the embedding model on this machine (`jscpd --semantic-download`, 548 MB) or an embeddings API (`--semantic-url`). The server never downloads the model. When it cannot look for semantic clones, the result lists `semantic` under `unavailable` with the reason, and the assistant can ask you first.

### 6. instance: An agent skill for code porting has the agent port tests before code and bind each source function to its tests via coverage, so each port is checked against ported tests rather than the agent's reading of the source (unmeasured).
file: `skills/code-migration/SKILL.md`
> Port the tests before the code. Ported tests define, before any target code exists, what it means for each function to be ported: when the function lands, its tests pass or show what still differs. A port written before its tests can only be checked against your reading of the source.

### 7. technique: Port progress is measured by embedding-based function pairing between source and target, and the report lists `readyToPort`: unmatched functions whose callees all already have a counterpart, giving the agent a dependency-ordered work queue.
file: `skills/code-migration/SKILL.md`
> `readyToPort` (the unmatched functions whose callees all have a counterpart, with their number of `callers`, most called first)
file: `rust/crates/cpd/src/compare/mod.rs`
> ready_to_port: Vec<ReadyEntry>,
