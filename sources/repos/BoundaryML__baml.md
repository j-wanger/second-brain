---
repo: BoundaryML__baml
url: https://github.com/BoundaryML/baml
commit: 36adf40540998cc8c2e5ee72fcb673c23f460b4a
studied: 2026-11-16
files_read: [README.md, README.v0.md, skills/baml-core/SKILL.md, engine/baml-compiler/CLAUDE.md, CODETURTLE.md, fern/03-reference/baml/prompt-syntax/output-format.mdx, fern/01-guide/06-prompt-engineering/token-optimization.mdx, fern/01-guide/06-prompt-engineering/symbol-tuning.mdx, engine/baml-lib/jsonish/src/jsonish/parser/entry.rs, engine/baml-lib/jsonish/src/deserializer/score.rs, engine/baml-lib/jsonish/src/deserializer/coercer/array_helper.rs, baml_language/crates/baml_builtins2/baml_std/ai/runner.baml, baml_language/crates/baml_cli/src/describe_command.rs]
---
BAML is a typed language and toolchain for LLM functions and agents: each prompt is a function whose return type is rendered into the prompt as a schema and parsed back from the model's text by a tolerant "schema-aligned" parser, with a built-in agent loop, retries and call recording.

## Items

### 1. idea: Treat a prompt as a typed function: the declared return type is the output schema, rendered into the prompt and used to parse the reply, so structured output does not depend on a provider's native tool-calling API.
file: `README.v0.md`
> The fundamental building block in BAML is a function. Every prompt is a function that takes in parameters and returns a type.
file: `README.v0.md`
> BAML works even when the models don't support native tool-calling APIs. We created the SAP (schema-aligned parsing) algorithm to support the flexible outputs LLMs can provide, like markdown within a JSON blob or chain-of-thought prior to answering.

### 2. technique: Schema-aligned parsing tries strict JSON first, then JSON inside markdown code blocks, then grepping every JSON object out of the text, then a fixing parser, keeping all candidates as an AnyOf for type-directed coercion.
file: `engine/baml-lib/jsonish/src/jsonish/parser/entry.rs`
>     match serde_json::from_str(str) {
file: `engine/baml-lib/jsonish/src/jsonish/parser/entry.rs`
>     if options.allow_markdown_json {
>         match markdown_parser::parse(str, &options) {
file: `engine/baml-lib/jsonish/src/jsonish/parser/entry.rs`
>     if options.all_finding_all_json_objects {
>         match multi_json_parser::parse(str, &options) {
file: `engine/baml-lib/jsonish/src/jsonish/parser/entry.rs`
>     if options.allow_fixes {
>         match fixing_parser::parse(str, &options) {

### 3. technique: Each coercion step records a flag with a penalty (default for a missing value 100, default despite a present value 110, substring match 2); the lowest-scoring candidate wins, nested penalties weighted 10x.
file: `engine/baml-lib/jsonish/src/deserializer/score.rs`
> // Lower is better
file: `engine/baml-lib/jsonish/src/deserializer/score.rs`
>             BamlValueWithFlags::Class(_, s, _, kv) => {
>                 s.score() + 10 * kv.iter().map(|(_, v)| v.score()).sum::<i32>()
file: `engine/baml-lib/jsonish/src/deserializer/score.rs`
>             Flag::DefaultFromNoValue => 100,
>             Flag::DefaultButHadValue(_) => 110,
file: `engine/baml-lib/jsonish/src/deserializer/score.rs`
>             Flag::SubstringMatch(_) => 2,
file: `engine/baml-lib/jsonish/src/deserializer/coercer/array_helper.rs`
>     // Pick the best one, but in case of picking "default" values like null or empty list, prefer picking the first one

### 4. technique: The default agent loop (max_steps 12, schema_attempts 2) re-asks with a fixed correction message when a reply does not parse; the repair does not consume a step and every attempt is kept in the journal.
file: `baml_language/crates/baml_builtins2/baml_std/ai/runner.baml`
>         max_steps: int = 12,
>         schema_attempts: int = 2,
file: `baml_language/crates/baml_builtins2/baml_std/ai/runner.baml`
>     /// (internal) One accepted model turn, with the within-turn repair loop: when a
>     /// Complete turn's candidate does not parse, commit the failed turn and a
>     /// correction request as ordinary events and invoke again, under a fixed
>     /// attempt budget. Everything that happened is on the record; a repair
>     /// attempt does not consume a step. Token usage of every attempt is
file: `baml_language/crates/baml_builtins2/baml_std/ai/runner.baml`
>                     "The reply did not match the required schema. Answer again with only the corrected value.",

### 5. technique: Truncation (max tokens) and refusals are accepted onto the record and thrown as typed errors rather than re-asked as schema failures.
file: `baml_language/crates/baml_builtins2/baml_std/ai/runner.baml`
>                 || turn.stop_reason == root.content.StopReason.MaxTokens
>                 || turn.stop_reason == root.content.StopReason.Refused
file: `baml_language/crates/baml_builtins2/baml_std/ai/runner.baml`
>             // terminal wire outcomes are thrown here, with the turn on the record

### 6. technique: Tool failures are written into the journal as ToolFailed events for the model to see by default; a per-tool on_error setting (overriding the run's mode) can make a failure abort the run instead.
file: `baml_language/crates/baml_builtins2/baml_std/ai/runner.baml`
>                         j.append_all(
>                             [root.events.ToolFailed { id: call.id, message: e.to_string() }],
>                         );
>                         // the per-tool setting wins; null inherits the run's mode
>                         if ((t.on_error ?? self.tool_errors) == root.tools.ErrorMode.Raise) {

### 7. technique: The agent-facing `describe` CLI has a soft 30-line output budget; elided parts are replaced by an explicit marker that tells the agent the exact `--budget` needed for full output.
file: `baml_language/crates/baml_cli/src/describe_command.rs`
>     /// Soft maximum number of output lines.
>     #[arg(long, default_value_t = 30, help_heading = "Output options")]
file: `baml_language/crates/baml_cli/src/describe_command.rs`
>                     "[INFO] showing {shown} of {total} lines; use `--budget {needed}` for full output",
file: `skills/baml-core/SKILL.md`
> **The CLI is the documentation. Discover via `baml describe`:**

### 8. instance: Union and optional types render as "string or null" in the schema prompt, because the authors observed some LLMs misread "string | null" (unmeasured).
file: `fern/03-reference/baml/prompt-syntax/output-format.mdx`
> BAML renders it as `property: string or null` as we have observed some LLMs have trouble identifying what `property: string | null` means (and are better with plain english).

### 9. instance: Symbol tuning: alias enum labels to meaningless symbols (k1, k2, ...) so the model classifies from your descriptions rather than its priors about the label words; likewise alias UUIDs to small integers (unmeasured).
file: `fern/01-guide/06-prompt-engineering/symbol-tuning.mdx`
> Aliasing field names to abstract symbols like "k1", "k2", etc. can improve classification results. This technique, known as symbol tuning, helps the LLM focus on your descriptions rather than being biased by the enum or property names themselves.
file: `fern/01-guide/06-prompt-engineering/symbol-tuning.mdx`
> The general principle: **use the best representation for the model**, which may differ from the best representation in your code.

### 10. idea: Compact serialization formats (TOON, YAML) for prompt data trade tokens against accuracy; savings depend on how tabular the data is, so measure accuracy alongside token count per model.
file: `fern/01-guide/06-prompt-engineering/token-optimization.mdx`
> **Every optimization has trade-offs.** Reducing token count doesn't automatically improve accuracy, and different LLMs may respond differently to different formats. You should:
file: `fern/01-guide/06-prompt-engineering/token-optimization.mdx`
> - Deeply nested or non-uniform structures (JSON-compact often uses fewer tokens)

### 11. instance: Recorded calls are queryable with SQL, and a failing call's raw model reply can be replayed through the parser in a test, turning production failures into offline regression tests (unmeasured).
file: `skills/baml-core/SKILL.md`
> Runs record their calls, and AI functions record their inputs, output, error and type arguments by default. `baml query` answers SQL over them (`baml query --schema` lists the tables). To turn a failing call into a test:
file: `skills/baml-core/SKILL.md`
> - **Test the pure code, not the model.** Unit-test orchestration/post-processing on literal data with `assert.*`. Calling an LLM function in a `test` with a live client makes a real request. To test prompts, requests, and parsing offline, use `F@spec(args)` or a fake client that implements `ai.Client` (see [Running AI functions](#running-ai-functions)).
