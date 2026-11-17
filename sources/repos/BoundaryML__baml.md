---
repo: BoundaryML__baml
url: https://github.com/BoundaryML/baml
commit: 36adf40540998cc8c2e5ee72fcb673c23f460b4a
studied: 2026-11-16
files_read: [README.md, README.v0.md, skills/baml-core/SKILL.md, engine/baml-compiler/CLAUDE.md, CODETURTLE.md, fern/03-reference/baml/prompt-syntax/output-format.mdx, fern/01-guide/06-prompt-engineering/token-optimization.mdx, fern/01-guide/06-prompt-engineering/symbol-tuning.mdx, engine/baml-lib/jsonish/src/jsonish/parser/entry.rs, engine/baml-lib/jsonish/src/deserializer/score.rs, engine/baml-lib/jsonish/src/deserializer/coercer/array_helper.rs, baml_language/crates/baml_builtins2/baml_std/ai/runner.baml, baml_language/crates/baml_cli/src/describe_command.rs, typescript2/app-website/blog-articles/2024-03-31-type-definition-prompting-baml.mdx, typescript2/app-website/blog-articles/2024-07-29-schema-aligned-parsing.mdx, typescript2/app-website/blog-articles/2024-08-13-bfcl-sota.mdx, typescript2/app-website/blog-articles/2024-12-03-new-code-prompting-trick.mdx, typescript2/app-website/blog-articles/2024-11-semantic-streaming.mdx, typescript2/app-website/blog-articles/2025-05-20-lambda-the-ultimate-ai-agent.mdx, typescript2/app-website/blog-articles/2025-10-03-uuid-swap.mdx, typescript2/app-website/blog-articles/2025-10-28-next-great-coding-agent.mdx, typescript2/app-website/blog-articles/2025-11-14-timeouts-post-mortem.mdx, typescript2/app-website/blog-articles/2025-11-17-beware-when-using-toon.mdx, typescript2/app-website/blog-articles/2025-11-27-llms-do-not-understand-numbers.mdx, typescript2/app-website/blog-articles/2025-12-14-structured-outputs-create-false-confidence.mdx, typescript2/app-website/blog-articles/2026-07-24-software-factories-need-human-operators.mdx, typescript2/app-website/blog-articles/2026-09-17-typesafe-ai-jev.mdx, typescript2/app-website/blog-articles/2026-11-05-teaching-agents-to-write-maintainable-code.mdx, typescript2/app-website/lib/mdx/skill-results-chart.tsx, typescript2/app-website/lib/mdx/skill-results-data.ts, fern/01-guide/06-prompt-engineering/chain-of-thought.mdx, fern/01-guide/06-prompt-engineering/hallucinations.mdx, fern/01-guide/05-baml-advanced/prompt-optimization.mdx, docs/prepare-changelog.md, TASK/baml-query-handoff.md, TASK/baml-query-log.md]
deepened: 2026-11-16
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

### 12. finding: Describing the output schema as a TypeScript-like type definition instead of JSON Schema cut the schema from 56 to 14 tokens, and Llama2 7B failed to produce the right output type 6% of the time with JSON Schema vs 0% with type definitions (100 tests).
file: `typescript2/app-website/blog-articles/2024-03-31-type-definition-prompting-baml.mdx`
> **JSON Schema tokens: 56**
file: `typescript2/app-website/blog-articles/2024-03-31-type-definition-prompting-baml.mdx`
> **Type-definition tokens**: 14 (4x reduction)
file: `typescript2/app-website/blog-articles/2024-03-31-type-definition-prompting-baml.mdx`
> We tested Llama2 on these different formats, and observed a **6% failure rate** (out of 100 tests) in generating the  correct output type using json-schemas but **0% failure rate** with type-definitions.
limits: one OrderInfo schema, 100 tests, Llama2 7B; the token counts cover the schema only, not the whole prompt; the JSON Schema prompt was the one Instructor generated. The post says GPT4 "usually does fine on small JSON schemas".

### 13. finding: On BFCL (n=1000 per model), prompting with type definitions plus schema-aligned parsing beat native function calling on every model tested, e.g. gpt-4o-mini 19.8% → 92.4%, claude-3-haiku 57.3% → 91.7%, gpt-4o 87.4% → 93%.
file: `typescript2/app-website/blog-articles/2024-07-29-schema-aligned-parsing.mdx`
>       <th className="text-left">Function Calling</th>
>       <th className="text-left">Python AST Parser</th>
>       <th className="text-left">SAP</th>
file: `typescript2/app-website/blog-articles/2024-07-29-schema-aligned-parsing.mdx`
>       <td>gpt-4o</td>
>       <td>87.4%</td>
>       <td>82.1%</td>
>       <td><span className="text-green-500 font-bold">93%</span></td>
>     </tr>
>     <tr>
>       <td>claude-3-haiku</td>
>       <td>57.3%</td>
>       <td>82.6%</td>
>       <td><span className="text-green-500 font-bold">91.7%</span></td>
>     </tr>
>     <tr>
>       <td>gpt-4o-mini</td>
>       <td>19.8%</td>
>       <td>51.8%</td>
>       <td><span className="text-green-500 font-bold">92.4%</span></td>
file: `typescript2/app-website/blog-articles/2024-07-29-schema-aligned-parsing.mdx`
> <sup>Dataset had n=1000 per model and comes from Berkeley Function Calling Leaderboard thanks to the Gorilla Team.</sup>
file: `typescript2/app-website/blog-articles/2025-12-14-structured-outputs-create-false-confidence.mdx`
> last year on BFCL with `gpt-4o` we achieved 93.63% accuracy, vs 91.37% accuracy with constrained decoding (then called "Function Calling (Strict)"). (We should re-run these at some point, but we haven't blocked out the time for it.)
file: `typescript2/app-website/blog-articles/2024-08-13-bfcl-sota.mdx`
> We did not change/fix the existing assertions (yet) to compare our score more closely against other previous runs of this benchmark.
limits: n=1000 per model, single run reported, run by the vendor of the winning method; BFCL assertions left unfixed and some prompts are ambiguous by the authors' account; mid-2024 models; the later post's gpt-4o figures (93.63% vs 91.37% strict) differ from the table and the authors say they have not re-run.

### 14. idea: Constrained decoding trades visible parse failures for invisible quality failures: with no escape hatch the model must fill the schema even when the input is wrong or its true answer does not fit, so let it answer free-form and parse the result.
file: `typescript2/app-website/blog-articles/2025-12-14-structured-outputs-create-false-confidence.mdx`
> Because it forces the LLM to prioritize conforming to your output schema (and in particular forces conforming to JSON), without giving the LLM an escape hatch, it's really easy when using constrained decoding to shift errors from very visible "JSON.parse failed" quantitative errors to very subtle "my users are complaining that I give them crappy results" quality errors.
file: `typescript2/app-website/blog-articles/2025-12-14-structured-outputs-create-false-confidence.mdx`
> In addition, as you start enumerating all of these errors, you run into the [pink elephant problem](https://arxiv.org/abs/2402.07896): the more your prompt talks about errors, the more likely the LLM is to respond with an error.
file: `typescript2/app-website/blog-articles/2025-12-14-structured-outputs-create-false-confidence.mdx`
> - "Let Me Speak Freely" is a fundamentally flawed paper.

The post's evidence is one receipt example plus the BFCL run in item 13; it withdrew its citation of "Let Me Speak Freely" after critique.

### 15. finding: Remapping UUIDs to small integers before the call cut Claude Haiku's errors on a 200-item, 100-class aggregation from 48.5 to 5.5 on average (integer IDs from the start: 6); Opus 4 scored 100% with ints vs 80% with UUIDs.
file: `typescript2/app-website/blog-articles/2025-10-03-uuid-swap.mdx`
> We ran an experiment with **200 items** across **100 distinct class IDs** using Claude Haiku. We ran each approach twice to check consistency.
file: `typescript2/app-website/blog-articles/2025-10-03-uuid-swap.mdx`
> | Direct UUIDs | 29 errors | 68 errors | 48.5 errors |
> | Integer IDs | 7 errors | 5 errors | 6 errors |
> | UUID→Int Remapping | 5 errors | 6 errors | 5.5 errors |
file: `typescript2/app-website/blog-articles/2025-10-03-uuid-swap.mdx`
> identifiers. When we change the model to Opus 4, we get 100%
> accuracy with ints but 80% accuracy with UUIDs.
file: `typescript2/app-website/blog-articles/2025-10-03-uuid-swap.mdx`
> For example, when we reduced our test to 100 items across 50 classes, all three approaches performed similarly (2-4 errors each), showing that UUID remapping provides diminishing returns for simpler tasks with fewer unique identifiers.
limits: two runs per approach, one synthetic aggregation task chosen because it is easy to verify, Claude Haiku (Opus 4 numbers given without run count); the effect vanished at 100 items / 50 classes.

### 16. idea: Do not make an LLM do number semantics (confidence scores, sums, counts); this also rules out output formats that require the model to count, such as TOON's declared array lengths.
file: `typescript2/app-website/blog-articles/2025-11-27-llms-do-not-understand-numbers.mdx`
> - ❌ don't ask it to add a "confidence score" to its response
> - ❌ don't ask it to sum up the items on a receipt
> - ❌ don't ask it to confirm how many rows there are in a PDF
file: `typescript2/app-website/blog-articles/2025-11-17-beware-when-using-toon.mdx`
> For an LLM to produce output in TOON format correctly, therefore, an LLM must be able to count.

### 17. finding: Rewriting an agent skill from a feature list into 27 always-follow guidelines, each with a bad and a good example, moved enum use in a chess task from 0 of 10 Codex runs to 9 of 10, and worst-function cognitive complexity on Chess fell from 67–219 (no skill) and 32–55 (old skill) to 22–35, and to 10–19 when the agent was also told to run a code-quality command.
file: `typescript2/app-website/blog-articles/2026-11-05-teaching-agents-to-write-maintainable-code.mdx`
> The new skill describes how to (and how not to!) write BAML, instead of just what features it has. It adds 27 guidelines agents are told to always follow, each with a bad and a good example.
file: `typescript2/app-website/blog-articles/2026-11-05-teaching-agents-to-write-maintainable-code.mdx`
> This approach clearly wasn't working; out of ten Codex runs for this chess move generator in BAML, not a single agent opted to use an enum.
file: `typescript2/app-website/blog-articles/2026-11-05-teaching-agents-to-write-maintainable-code.mdx`
> With these new guidelines, nine of ten Codex runs with the new skill declared at least one enum in a chess move generator.
file: `typescript2/app-website/lib/mdx/skill-results-data.ts`
> // The worst function's score in each of the ten runs, per metric and task, in
> // the order of CONDITIONS in skill-results-chart.tsx. Produced by running the
> // metrics over each run in the eval.
file: `typescript2/app-website/lib/mdx/skill-results-data.ts`
>     Chess: [
>       [67, 74, 98, 113, 135, 139, 157, 168, 170, 219],
>       [32, 36, 36, 37, 41, 43, 45, 52, 55, 55],
>       [22, 24, 27, 27, 28, 28, 30, 31, 35, 35],
>       [10, 10, 10, 12, 13, 15, 15, 16, 18, 19],
>     ],
file: `typescript2/app-website/lib/mdx/skill-results-chart.tsx`
>   { color: '#8a8a86', name: 'No skill' },
>   { color: 'var(--color-clover-500)', name: 'Old skill' },
>   { color: 'var(--color-clover-300)', name: 'New skill' },
>   { color: 'var(--color-clover-100)', name: 'New skill + codequality' },
file: `typescript2/app-website/blog-articles/2026-11-05-teaching-agents-to-write-maintainable-code.mdx`
> And, it is possible agents hill-climbed these metrics (even though the instructions specifically said not to).
limits: GPT-6.1-Sol with Codex, 4 tasks x 4 treatments x 10 runs; the metrics are a proxy and the authors say agents may have hill-climbed them (e.g. by splitting functions) despite being told not to; the exits metric showed the weakest trend and GTFS barely moved between old and new skill.

### 18. idea: Do not spend LLM retries on syntax errors a parser can repair (unbounded latency and cost); keep LLM repair for semantic violations, and send only the error and the fields involved rather than re-running the whole call.
file: `typescript2/app-website/blog-articles/2024-07-29-schema-aligned-parsing.mdx`
> <b>This adds unbounded latency and costs to the system.</b>
file: `typescript2/app-website/blog-articles/2024-07-29-schema-aligned-parsing.mdx`
> Current approaches, would likely just retry the entire model, but a more sophisticated approach would be to only give the LLM the error and the relevant properties, reducing costs and latencies.

### 19. idea: Treat the agent as a programmer and tools as program fragments: give it combinators (sequence, forEach, bind) so it can emit a small program per turn instead of one tool call per loop iteration.
file: `typescript2/app-website/blog-articles/2025-05-20-lambda-the-ultimate-ai-agent.mdx`
> **In other words - Agents can only do one thing at a time - but what if they could
> write and run whole programs?**
file: `typescript2/app-website/blog-articles/2025-05-20-lambda-the-ultimate-ai-agent.mdx`
> interleaved with the hot loop of the interpreter. Our proposal, obvious from
> this perspective, is to remove the programmer from the hot loop, by allowing it
> to write programs that can run more than a single line at a time.

### 20. instance: Six language SDKs were each built by one engineer with coding agents in a week, on top of hand-written reference docs; test cases alone could not steer agents to recursively correct implementations, so the docs state the recursive rules explicitly (unmeasured).
file: `typescript2/app-website/blog-articles/2026-07-24-software-factories-need-human-operators.mdx`
> Six of these language bridges - C++, C#, Go, Java, Rust, and Swift - were each built by 1 engineer, on our team, over the course of a single week.
file: `typescript2/app-website/blog-articles/2026-07-24-software-factories-need-human-operators.mdx`
> no matter how many individual test cases you have, it's impossible to exhaustively enumerate the set of scenarios in which the implementation needs to work, because the set of scenarios is infinite.
file: `typescript2/app-website/blog-articles/2026-07-24-software-factories-need-human-operators.mdx`
> Agent-written documentation in general, we found, suffered from this type of problem
file: `typescript2/app-website/blog-articles/2026-07-24-software-factories-need-human-operators.mdx`
> - explicitly describe recursively correct implementations needed to steer the agents correctly.

### 21. instance: A post-mortem of a vibe-coded runtime bug proposes a "difficulty budget": limit how many risk factors (agent-written code, handoffs, thorny features) one task carries, give risky work one end-to-end owner, and score tests by coverage of the dimension matrix (unmeasured).
file: `typescript2/app-website/blog-articles/2025-11-14-timeouts-post-mortem.mdx`
> Our main take-home from this incident is that we have a _difficulty budget_.
file: `typescript2/app-website/blog-articles/2025-11-14-timeouts-post-mortem.mdx`
> If something is risky, we need to make sure it has a single end-to-end owner.
> Vibe-coding anything touching the runtime needs a couple rounds of review,
file: `typescript2/app-website/blog-articles/2025-11-14-timeouts-post-mortem.mdx`
> And test coverage is scored according to how well we sample the whole matrix.

### 22. instance: An agent handoff document ranks the spec documents by precedence, lists decisions not to relitigate, makes the code win over docs on current behavior with the discrepancy logged, and requires spec amendment before any behavior-changing code (unmeasured).
file: `TASK/baml-query-handoff.md`
> You are inheriting a fully specified, decision-complete plan. Your job is
> implementation, not design. If you find yourself inventing behavior, stop —
> that is a spec gap; amend the spec first (Section 8 rule 1).
file: `TASK/baml-query-handoff.md`
> any doc and the code disagree about *current* behavior, the code wins — and
> that discrepancy goes in the log (Section 9).
file: `TASK/baml-query-handoff.md`
> ## 5. Decisions already made — do not relitigate
file: `TASK/baml-query-handoff.md`
> Never weaken a gate to pass it; a gate
file: `TASK/baml-query-log.md`
> Style follows `TASK/profiling-backend-mvp-log.md`: deviations from the
> canonical plan (with why), things that did not work, measured numbers behind
> perf gates, and per-phase verification transcripts.

### 23. instance: A release-notes agent prompt pins the revision range to fixed SHAs, writes each step's output to a named file, checks every entry against the final state, and forbids treating a compile check or a noisy benchmark as proof (unmeasured).
file: `docs/prepare-changelog.md`
> Resolve the references to commit SHAs once, record them, and reuse those fixed SHAs for the inventory, changelog, and follow-up checklist so the release boundary cannot move during preparation.
file: `docs/prepare-changelog.md`
>    - Check every proposed entry against the net result at `UPPER_SHA`. Remove changes that were reverted, superseded, or removed before that boundary.
file: `docs/prepare-changelog.md`
> Do not use superseded intermediate measurements or neutral/noisy benchmarks as proof of a release-level improvement
file: `docs/prepare-changelog.md`
> A passing check does not establish that a runtime crash or provider failure is fixed.

### 24. instance: Prompt optimization uses GEPA with the function's tests as the fitness signal and lets users weight accuracy against prompt tokens, completion tokens or latency (unmeasured).
file: `fern/01-guide/05-baml-advanced/prompt-optimization.mdx`
> [GEPA (Genetic Pareto)](https://arxiv.org/abs/2507.19457) algorithm
file: `fern/01-guide/05-baml-advanced/prompt-optimization.mdx`
> baml-cli optimize --beta --weight accuracy=0.2,prompt_tokens=0.8
file: `fern/01-guide/05-baml-advanced/prompt-optimization.mdx`
> good optimization results is to have lots of examples in the form
> of tests.
