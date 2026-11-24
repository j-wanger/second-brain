---
repo: Aider-AI__aider
url: https://github.com/Aider-AI/aider
commit: 5dc9490bb35f9729ef2c95d00a19ccd30c26339c
studied: 2026-11-16
files_read: [README.md, benchmark/README.md, aider/website/_posts/2023-07-02-benchmarks.md, aider/website/_posts/2023-12-21-unified-diffs.md, aider/website/_posts/2024-05-22-linting.md, aider/website/_posts/2024-05-22-swe-bench-lite.md, aider/website/_posts/2024-08-14-code-in-json.md, aider/website/_posts/2024-09-26-architect.md, aider/website/_posts/2024-12-21-polyglot.md, aider/website/_posts/2025-01-24-r1-sonnet.md, aider/repomap.py, aider/history.py, aider/linter.py, aider/coders/base_coder.py, aider/coders/chat_chunks.py, aider/coders/editblock_coder.py, aider/website/_posts/2023-05-25-ctags.md, aider/website/_posts/2023-10-22-repomap.md, aider/website/_posts/2023-11-06-benchmarks-1106.md, aider/website/_posts/2023-11-06-benchmarks-speed-1106.md, aider/website/_posts/2024-01-25-benchmarks-0125.md, aider/website/_posts/2024-03-08-claude-3.md, aider/website/_posts/2024-04-09-gpt-4-turbo.md, aider/website/_posts/2024-05-13-models-over-time.md, aider/website/_posts/2024-05-24-self-assembly.md, aider/website/_posts/2024-06-02-main-swe-bench.md, aider/website/_posts/2024-07-01-sonnet-not-lazy.md, aider/website/_posts/2024-08-26-sonnet-seems-fine.md, aider/website/_posts/2024-09-12-o1.md, aider/website/_posts/2024-11-21-quantization.md, aider/website/_posts/2024-12-03-qwq.md, aider/website/_posts/2025-05-07-gemini-cost.md, aider/website/_posts/2025-05-08-qwen3.md, aider/website/docs/leaderboards/notes.md, aider/website/docs/leaderboards/refactor.md, aider/website/docs/more/edit-formats.md, aider/website/docs/more/infinite-output.md, aider/website/docs/usage/caching.md, aider/website/docs/usage/conventions.md, aider/website/docs/usage/modes.md, aider/website/docs/usage/watch.md, aider/website/docs/troubleshooting/edit-errors.md, aider/website/docs/troubleshooting/token-limits.md, aider/coders/architect_coder.py, aider/coders/architect_prompts.py, aider/coders/editor_editblock_prompts.py, aider/coders/context_coder.py, aider/coders/context_prompts.py, aider/coders/base_prompts.py, aider/coders/editblock_prompts.py, aider/coders/search_replace.py, aider/prompts.py, aider/reasoning_tags.py, benchmark/prompts.py, benchmark/problem_stats.py, benchmark/benchmark.py]
deepened: 2026-11-16
---
Terminal pair-programming coding agent that edits a local git repo; its blog posts report many benchmark ablations on edit formats, multi-model setups and repo context, and its code shows concrete context-assembly, compaction and feedback-loop mechanisms.

## Items

### 1. finding: On an 89-task refactoring "laziness" benchmark, gpt-4-1106-preview scored 20% with SEARCH/REPLACE blocks (lazy comments on 12 tasks) and 61% with unified diffs (4 tasks); gpt-4-0613 went 26% to 59%; emotional-appeal prompts scored worse.
file: `aider/website/_posts/2023-12-21-unified-diffs.md`
> This new laziness benchmark produced the following results with `gpt-4-1106-preview`:
> 
> - **GPT-4 Turbo only scored 20% as a baseline** using aider's existing "SEARCH/REPLACE block" edit format. It outputs "lazy comments" on 12 of the tasks.
> - **Aider's new unified diff edit format raised the score to 61%**. Using this format reduced laziness by 3X, with GPT-4 Turbo only using lazy comments on 4 of the tasks.
file: `aider/website/_posts/2023-12-21-unified-diffs.md`
> The older `gpt-4-0613` also did better on the laziness benchmark using unified diffs:
> 
> - **The June GPT-4's baseline was 26%** using aider's existing "SEARCH/REPLACE block" edit format.
> - **Aider's new unified diff edit format raised June GPT-4's score to 59%**.
> - The benchmark was designed to use large files, and
> 28% of them are too large to fit in June GPT-4's 8k context window.
> This puts a hard ceiling of 72% on how well the June model could possibly score.
file: `aider/website/_posts/2023-12-21-unified-diffs.md`
> A [simple python AST scanning script](https://github.com/Aider-AI/aider/blob/main/benchmark/refactor_tools.py)
> found 89 suitable files
> and packaged them up as benchmark tasks.
limits: 89 Python refactoring tasks from 9 repos; the per-task check "is not a rigorous test that the refactor was performed correctly"; for gpt-4-0613, 28% of tasks exceed its 8k context, capping it at 72%; single author's runs, trial count not stated.

### 2. idea: Design the output format an LLM must emit to be familiar from training data, simple (no escaping, no line numbers or counts), high level (whole coherent blocks, not surgical line edits), and parse it as flexibly as possible.
file: `aider/website/_posts/2023-12-21-unified-diffs.md`
> - FAMILIAR - Choose an edit format that GPT is already familiar with.
> - SIMPLE - Choose a simple format that avoids escaping, syntactic overhead and brittle specifiers like line numbers or line counts.
> - HIGH LEVEL - Encourage GPT to structure edits as new versions of substantive code blocks (functions, methods, etc), not as a series of surgical/minimal changes to individual lines of code.
> - FLEXIBLE - Strive to be maximally flexible when interpreting GPT's edit instructions.

### 3. finding: Ablations of the unified-diff format: removing "high level diff" prompting raised editing errors 30-50%; disabling the tolerant patch-application strategies raised editing errors 9X on the Exercism benchmark.
file: `aider/website/_posts/2023-12-21-unified-diffs.md`
> **Experiments without "high level diff" prompting
> produce a 30-50% increase in editing errors,**
> where diffs fail to apply or apply incorrectly and
> produce invalid code.
file: `aider/website/_posts/2023-12-21-unified-diffs.md`
> **Experiments where flexible patching is disabled show a 9X increase in editing errors** on aider's original Exercism benchmark.
limits: none stated (model, number of runs and absolute error counts are not given for these ablations).

### 4. finding: Returning code inside a JSON tool call scored worse than plain markdown for all four models (133 problems, 5 runs each); OpenAI strict mode gave no improvement; gpt-4o-2024-05-13 dropped only 0.4 points; Sonnet had no syntax errors yet still scored lower.
file: `aider/website/_posts/2024-08-14-code-in-json.md`
> Each combination of model and code wrapping strategy was benchmarked 5 times
> on all 133 problems.
file: `aider/website/_posts/2024-08-14-code-in-json.md`
> all of the models did worse on the benchmark when asked to
> return code in a structured JSON response.
file: `aider/website/_posts/2024-08-14-code-in-json.md`
> - OpenAI's gpt-4o-2024-05-13 was the only model where the markdown and JSON results were
> close. Using JSON only dropped the score by 0.4 percent, a difference which is
> within the margin of error for 5 trials.
> - The use of OpenAI's new strict mode offered no improvement
> as compared to non-strict JSON.
file: `aider/website/_posts/2024-08-14-code-in-json.md`
> Sonnet avoided syntax errors regardless of the code wrapping strategy,
> but its benchmark scores in Figure 1 were nonetheless lower with JSON.
> This implies that JSON-wrapping may distract or challenge models in a way that
> reduces their ability to reason about solving coding problems.
limits: 4 models (claude-3-5-sonnet-20240620, deepseek-coder V2 0724, gpt-4o-2024-05-13, gpt-4o-2024-08-06); 5 runs on 133 Exercism Python problems; simplified benchmark with a single attempt and whole-file output; strict mode only on gpt-4o-2024-08-06; the 0.4 gap is within margin of error for 5 trials.

### 5. finding: Splitting each coding task into an Architect model (describes the solution freely) and an Editor model (turns it into edits) set an 85% SOTA with o1-preview plus DeepSeek or o1-mini, and self-pairing raised Sonnet, GPT-4o and GPT-4o-mini scores.
file: `aider/website/_posts/2024-09-26-architect.md`
> Using o1-preview as the Architect with either DeepSeek or o1-mini as the
> Editor produced the SOTA score of 85%.
file: `aider/website/_posts/2024-09-26-architect.md`
> Because this all happens in a single prompt/response round trip to the LLM,
> the model has to split its attention between 
> solving the coding problem and conforming to the edit format.
file: `aider/website/_posts/2024-09-26-architect.md`
> - Pairing many models with themselves in the Architect/Editor configuration can provide
> significant benefits. 
> Sonnet, GPT-4o and GPT-4o-mini all scored higher when used as an Architect/Editor pair.
file: `aider/website/_posts/2024-09-26-architect.md`
> - Pairing o1-preview as Architect with either Deepseek or o1-mini as Editor sets a SOTA significantly above the previous best score. This result is obtained with the "whole" editing format, requiring the Editor to output a full update copy of each edited source file. Both of these steps are therefore quite slow, so probably not practical for interactive use with aider.
limits: aider code editing benchmark (133 Exercism Python exercises); the 85% configuration uses the slow "whole" format and is "probably not practical for interactive use"; DeepSeek as editor helped all architects except Sonnet; run counts not stated.

### 6. finding: With reasoning models the Architect/Editor gain shrank: R1 architect plus Sonnet editor set 64.0% on the 225-exercise polyglot benchmark at 14X less cost than o1, but o1 plus Sonnet did no better than o1 alone; feeding R1's thinking tokens to the editor did worse.
file: `aider/website/_posts/2025-01-24-r1-sonnet.md`
> **R1 as architect with Sonnet as editor has set a new SOTA of 64.0%** on the 
> [aider polyglot benchmark](/2024/12/21/polyglot.html).
> They achieve this at **14X less cost** compared to the previous o1 SOTA result.
> o1 paired with Sonnet didn't produce better results than just using o1 alone.
> Using various other models as editor didn't seem to improve o1 or R1 versus their solo scores.
file: `aider/website/_posts/2025-01-24-r1-sonnet.md`
> The benchmark results that used the thinking tokens appear to be worse than
> the architect/editor results shared here.
file: `aider/website/_posts/2024-12-21-polyglot.md`
> - Focuses on the *most difficult* 225 exercises out of the 697 that
limits: o1 run with reasoning effort high; thinking-token comparison is described only as "appear to be worse"; single benchmark; run counts not stated.

### 7. finding: Aider scored 26.3% pass@1 (unhinted) on SWE Bench Lite with a harness that retries from scratch up to six times, alternating GPT-4o and Opus, until a "plausibly correct" solution (edits applied, lints clean, pre-existing tests pass); the first attempt alone scored 20.3%.
file: `aider/website/_posts/2024-05-22-swe-bench-lite.md`
> - A simple harness was used to retry the SWE Bench problem if aider produced code that wasn't *plausibly correct*.
> Plausibly correct means that aider reported that it had successfully edited the repo
> without causing syntax errors or breaking any *pre-existing* tests.
> - If the solution isn't plausible, the harness launches aider to try again from scratch,
> alternating between using aider with GPT-4o and Opus.
> - If no plausible solution is found after six tries, the harness picks the solution
> with the fewest edit/lint/test problems.
file: `aider/website/_posts/2024-05-22-swe-bench-lite.md`
> - *Just the first attempt* of Aider with GPT-4o resolved 20.3% of the problems, which ties the Amazon Q Developer Agent currently atop the official leaderboard.
> - Including the second attempt, Aider with GPT-4o and Opus scored 23.6% on the benchmark.
> These first two attempts obtained ~75% of all plausible and ~90% of all resolved solutions.
file: `aider/website/_posts/2024-05-22-swe-bench-lite.md`
> | **Total** | | **300** | **100%** | **79** | **100%** | **26.3%** |
limits: 300 SWE Bench Lite problems, pass@1 without hints_text; held-out acceptance tests used only for scoring; per-model breakdown "isn't a fair and direct comparison" because GPT-4o always went first; chart corrected on 5/30/24 for apples-to-apples comparisons.

### 8. instance: Deliberately narrow agency: no RAG, vector search, web search or unilateral code execution, keeping the user in interactive control to avoid long delays, token cost and repeated review of wrong solutions. (unmeasured)
file: `aider/website/_posts/2024-05-22-swe-bench-lite.md`
> Aider intentionally has quite limited and narrow "agentic behavior"
> to avoid long delays, high token costs
> and the need for users to repeatedly code review incorrect solutions.
> It's also worth noting that aider currently does not use
> RAG, vector search, tools or give the LLM access to search the web
> or unilaterally execute code.

### 9. technique: Repo map: tree-sitter definitions/references form a file graph ranked by personalized PageRank, with edges from files in the chat weighted x50, mentioned or long identifiers x10, private or widely defined names x0.1, reference counts square-rooted.
file: `aider/repomap.py`
>             if ident in mentioned_idents:
>                 mul *= 10
>             if (is_snake or is_kebab or is_camel) and len(ident) >= 8:
>                 mul *= 10
>             if ident.startswith("_"):
>                 mul *= 0.1
>             if len(defines[ident]) > 5:
>                 mul *= 0.1
file: `aider/repomap.py`
>                     use_mul = mul
>                     if referencer in chat_rel_fnames:
>                         use_mul *= 50
> 
>                     # scale down so high freq (low value) mentions don't dominate
>                     num_refs = math.sqrt(num_refs)

### 10. technique: The repo map is fitted to a token budget by binary search over how many ranked tags to render, accepting a map within a 0.15 relative error of the budget; with no files in the chat the budget is multiplied (default 8) up to the context window minus 4096 tokens.
file: `aider/repomap.py`
>         # With no files in the chat, give a bigger view of the entire repo
>         padding = 4096
>         if max_map_tokens and self.max_context_window:
>             target = min(
>                 int(max_map_tokens * self.map_mul_no_files),
>                 self.max_context_window - padding,
>             )
file: `aider/repomap.py`
>             pct_err = abs(num_tokens - max_map_tokens) / max_map_tokens
>             ok_err = 0.15
file: `aider/repomap.py`
>         map_mul_no_files=8,

### 11. technique: Prompt is assembled in a fixed order from stable to volatile chunks (system, examples, read-only files, repo map, history, chat files, current turn, reminder), with prompt-cache breakpoints placed on the stable chunks.
file: `aider/coders/chat_chunks.py`
>         return (
>             self.system
>             + self.examples
>             + self.readonly_files
>             + self.repo
>             + self.done
>             + self.chat_files
>             + self.cur
>             + self.reminder
>         )
file: `aider/coders/chat_chunks.py`
>         if self.repo:
>             # this will mark both the readonly_files and repomap chunk as cacheable
>             self.add_cache_control(self.repo)

### 12. technique: Optional cache-keepalive pings re-send the cacheable prefix just under every 5 minutes (5*60-5 seconds) for a configured number of pings so the provider prompt cache does not expire between user turns.
file: `aider/coders/base_coder.py`
>         delay = 5 * 60 - 5
>         delay = float(os.environ.get("AIDER_CACHE_KEEPALIVE_DELAY", delay))
>         self.next_cache_warm = time.time() + delay
>         self.warming_pings_left = self.num_cache_warming_pings

### 13. technique: A system reminder of the format rules is repeated at the end of the prompt (as a system message or appended to the last user message) only when the total still fits under the model's max input tokens.
file: `aider/coders/base_coder.py`
>         # Add the reminder prompt if we still have room to include it.
>         if (
>             not max_input_tokens
>             or total_tokens < max_input_tokens
>             and self.gpt_prompts.system_reminder
>         ):
>             if self.main_model.reminder == "sys":
>                 chunks.reminder = reminder_message
>             elif self.main_model.reminder == "user" and final and final["role"] == "user":

### 14. technique: Chat history compaction: when past messages exceed a token budget (default 1024), keep the newest tail under half the budget verbatim, summarize the older head with an LLM (falling back across models), and recurse up to depth 3; it runs in a background thread.
file: `aider/history.py`
>     def __init__(self, models=None, max_tokens=1024):
file: `aider/history.py`
>         min_split = 4
>         if len(messages) <= min_split or depth > 3:
>             return self.summarize_all(messages)
> 
>         tail_tokens = 0
>         split_index = len(messages)
>         half_max_tokens = self.max_tokens // 2
file: `aider/coders/base_coder.py`
>         self.summarizer_thread = threading.Thread(target=self.summarize_worker)

### 15. technique: Reflection loop: malformed edits, lint errors, test failures and newly mentioned files become the next user message automatically, capped at 3 reflections per user request.
file: `aider/coders/base_coder.py`
>     max_reflections = 3
file: `aider/coders/base_coder.py`
>             if self.num_reflections >= self.max_reflections:
>                 self.io.tool_warning(f"Only {self.max_reflections} reflections allowed, stopping.")
>                 return
> 
>             self.num_reflections += 1
>             message = self.reflected_message
file: `aider/coders/base_coder.py`
>         if edited and self.auto_test:
>             test_errors = self.commands.cmd_test(self.test_cmd)
>             self.test_outcome = not test_errors
>             if test_errors:
>                 ok = self.io.confirm_ask("Attempt to fix test errors?")
>                 if ok:
>                     self.reflected_message = test_errors
>                     return

### 16. technique: When an edit block fails to match, the error fed back names each failed block, shows the most similar actual lines ("Did you mean"), flags edits already present, and tells the model not to resend blocks that applied.
file: `aider/coders/editblock_coder.py`
>             did_you_mean = find_similar_lines(original, content)
>             if did_you_mean:
>                 res += f"""Did you mean to match some of these actual lines from {path}?
file: `aider/coders/editblock_coder.py`
> # The other {len(passed)} SEARCH/REPLACE {pblocks} were applied successfully.
> Don't re-send them.
> Just reply with fixed versions of the {blocks} above that failed to match.

### 17. technique: Lint errors are shown to the model with tree-sitter context (error lines marked inside their enclosing function or class) instead of bare file:line:col output, because LLMs handle line numbers poorly.
file: `aider/linter.py`
>     context.add_lines_of_interest(line_nums)
>     context.add_context()
>     s = "s" if len(line_nums) > 1 else ""
>     output = f"## See relevant line{s} below marked with █.\n\n"
file: `aider/website/_posts/2024-05-22-linting.md`
> LLMs are quite bad at working with source code line numbers, often
> making off-by-one errors and other mistakes even when provided with
> a fully numbered code listing.

### 18. technique: When the model hits its output-token limit and the model supports assistant prefill, the partial reply is sent back as an assistant prefix and generation continues, instead of failing.
file: `aider/coders/base_coder.py`
>                 except FinishReasonLength:
>                     # We hit the output limit!
>                     if not self.main_model.info.get("supports_assistant_prefill"):
>                         exhausted = True
>                         break
file: `aider/coders/base_coder.py`
>                         messages.append(
>                             dict(role="assistant", content=self.multi_response_content, prefix=True)
>                         )

### 19. instance: The coding benchmark gives the model a second try with only the first 50 lines of failing test output (never the test source), and runs inside Docker because LLM-written code is executed unreviewed. (unmeasured)
file: `aider/website/_posts/2023-07-02-benchmarks.md`
> the unit tests. If all tests pass, the exercise is considered
> complete. If some tests fail, aider sends GPT a second message with
> the test error output. It only sends the first 50 lines of test errors
> to try and avoid exceeding the context window of the smaller models.
file: `benchmark/README.md`
> The benchmark is intended to be run *inside a docker container*.
> This is because the benchmarking harness will be
> taking code written by an LLM
> and executing it without any human review or supervision!

### 20. finding: Letting Sonnet continue past the 4k output-token limit (multi-response continuation) raised its refactoring-benchmark score from 55.1% to 64.0%.
file: `aider/website/_posts/2024-07-01-sonnet-not-lazy.md`
> Sonnet's score on
> [aider's refactoring benchmark](https://aider.chat/docs/leaderboards/#code-refactoring-leaderboard)
> jumped from 55.1% up to 64.0%.
limits: none stated (single model, Claude 3.5 Sonnet; number of runs not given).

### 21. finding: More retry attempts are not monotonic: on 570 SWE Bench problems, GPT-4o alone scored 17.0%, but after adding an Opus fallback GPT-4o's share of the combined 18.9% fell to 15.3%, because "more plausible" incorrect solutions displaced non-plausible correct ones.
file: `aider/website/_posts/2024-06-02-main-swe-bench.md`
> GPT-4o accounts for 15.3% of the benchmark score in the table above,
> but benchmarking with just one attempt of aider with GPT-4o scored 17.0%.
> When an Opus attempt is allowed after GPT-4o,
> it may propose some *incorrect* solutions which
> are "more plausible" than some of GPT-4o's non-plausible solutions.
file: `aider/website/_posts/2024-06-02-main-swe-bench.md`
> For these reasons, adding additional attempts is not guaranteed to monotonically
> increase the number of resolved problems.
file: `aider/website/_posts/2024-06-02-main-swe-bench.md`
> Aider correctly resolved 108 out of 570 SWE Bench instances that were benchmarked,
> or 18.9%.
limits: 570 problems (the Devin subset), at most two attempts, pass@1, unhinted; the authors say the net effect of extra attempts "usually increases or at least maintains" resolved counts.

### 22. finding: Run-to-run noise on the code-editing benchmark is typically +/- 2% with identical prompts (+/- 1-2% stated for single runs), which bounds what a single run can show.
file: `aider/website/_posts/2024-08-26-sonnet-seems-fine.md`
> There is always some variance in benchmark results, typically +/- 2%
> between runs with identical prompts.
file: `aider/website/_posts/2024-11-21-quantization.md`
> These are results from single benchmark runs, so expect normal variance of +/- 1-2%.
limits: measured via the API on Claude 3.5 Sonnet runs; would not capture changes to Anthropic's web chat; number of runs not given.

### 23. finding: Serving details silently wreck agent quality: Ollama's default 2k context silently drops the oldest messages and drags an otherwise excellent fp16 Qwen model to GPT-3.5 Turbo levels; one buggy provider scored 0.5% with DeepSeek V2.5.
file: `aider/website/_posts/2024-11-21-quantization.md`
> defaults to a tiny 2k context window,
> and silently discards data that exceeds it. Such a small window has
> catastrophic effects on performance, without throwing obvious hard errors.
file: `aider/website/_posts/2024-11-21-quantization.md`
> One provider scored 0.5% on the benchmark with DeepSeek V2.5, a highly capable model.
file: `aider/website/_posts/2024-11-21-quantization.md`
> Even an otherwise excellent fp16 quantization falls to GPT-3.5 Turbo levels of performance
> if run with Ollama's default 2k context window.
limits: single benchmark runs (+/- 1-2% variance); article revised several times after community feedback, earlier versions used wrong Ollama models and a too-small context.

### 24. finding: A benchmark cost of $6.32 for Gemini 2.5 Pro Preview was wrong because the LLM client library left reasoning tokens out of its token counts; a later model version cost about $37 on the same benchmark.
file: `aider/website/_posts/2025-05-07-gemini-cost.md`
> The $6.32 cost reported to run the aider polyglot benchmark on
> Gemini 2.5 Pro Preview 03-25 was incorrect.
> The true cost was higher, possibly significantly so.
file: `aider/website/_posts/2025-05-07-gemini-cost.md`
> package (used by aider for LLM API connections) was not properly including reasoning tokens in 
> the token counts it reported.
file: `aider/website/_posts/2025-05-07-gemini-cost.md`
> completed the benchmark at a cost of about $37.
limits: the 03-25 model can no longer be re-run, so the true cost is unknown; the $37 figure is for the newer 05-06 version, given only as "a possibly relevant comparison".

### 25. finding: Edit-format overhead persists in strong reasoning models: o1-preview scored 79.7% returning whole files but 75.2% with search/replace diffs, and both o1 models had trouble conforming to simple text edit formats.
file: `aider/website/_posts/2024-09-12-o1.md`
> OpenAI o1-preview scored 79.7% on aider's code editing benchmark,
file: `aider/website/_posts/2024-09-12-o1.md`
> Using the diff edit format the o1-preview model had a strong
> benchmark score of 75.2%.
file: `aider/website/_posts/2024-09-12-o1.md`
> The o1-preview model had trouble conforming to aider's diff edit format.
> The o1-mini model had trouble conforming to both the whole and diff edit formats.
limits: marked as initial results based on aider v0.56.1-dev; number of runs not stated.

### 26. finding: A second try that shows the failing test output lifts pass rates on the 133-exercise benchmark: the November GPT-4 Turbo went from 53% first try to ~65%, and Claude 3 Opus from 54.1% to 68.4%.
file: `aider/website/_posts/2023-11-06-benchmarks-1106.md`
> 53% of the coding exercises correct, without needing to see errors from the test suite. Previous models only get 46-47% of the exercises correct on the first try.
> - The new model seems to perform similar
> (~65%) to the old models (63-64%) after their second chance to correct bugs by reviewing test suite error output.
file: `aider/website/_posts/2024-03-08-claude-3.md`
> - The new `claude-3-opus-20240229` model got the highest score ever on this benchmark, completing 68.4% of the tasks with two tries.
> - Its single-try performance was comparable to the latest GPT-4 Turbo model `gpt-4-0125-preview`, at 54.1%.
file: `aider/website/_posts/2024-03-08-claude-3.md`
> [133 Exercism Python coding exercises](https://github.com/exercism/python).
limits: 133 Exercism Python exercises; single runs; gpt-4 results with the diff edit format only.

### 27. idea: Keep the working context small: past about 25k tokens most models get distracted and follow the system prompt less well, so add only the files to be edited and let a repo map supply the surrounding code.
file: `aider/website/docs/troubleshooting/edit-errors.md`
> Above about 25k tokens of context, most models start to become distracted and become less likely
> to conform to their system prompt.
file: `aider/website/docs/troubleshooting/edit-errors.md`
> - Don't add too many files to the chat, *just* add the files you think need to be edited.

### 28. technique: In architect mode the editor runs as a fresh coder: empty history, no repo map, no prompt caching, a narrower edit-only system prompt, and the architect's text as its only message.
file: `aider/coders/architect_coder.py`
>         kwargs["main_model"] = editor_model
>         kwargs["edit_format"] = self.main_model.editor_edit_format
>         kwargs["suggest_shell_commands"] = False
>         kwargs["map_tokens"] = 0
>         kwargs["total_cost"] = self.total_cost
>         kwargs["cache_prompts"] = False
file: `aider/coders/architect_coder.py`
>         editor_coder.cur_messages = []
>         editor_coder.done_messages = []
file: `aider/coders/architect_prompts.py`
> The editor engineer will rely solely on your instructions, so make them unambiguous and complete.
file: `aider/coders/editor_editblock_prompts.py`
>     main_system = """Act as an expert software developer who edits source code.

### 29. technique: File-selection loop: a "context" mode asks the model only for the files that must be modified, loads exactly those, and re-asks until the set it names equals the set in context or reflections run out; it never returns code.
file: `aider/coders/context_coder.py`
>         if mentioned_rel_fnames == current_rel_fnames:
>             return True
> 
>         if self.num_reflections >= self.max_reflections - 1:
>             return True
file: `aider/coders/context_prompts.py`
>     try_again = """I have updated the set of files added to the chat.
> Review them to decide if this is the correct set of files or if we need to add more or remove files.

### 30. technique: The message carrying file contents is labeled as authoritative over older copies in the history, and the repo map is labeled read-only, so stale or summarized code is not edited.
file: `aider/coders/base_prompts.py`
> *Trust this message as the true contents of these files!*
> Any other messages in the chat may contain outdated versions of the files' contents.
file: `aider/coders/base_prompts.py`
>     repo_content_prefix = """Here are summaries of some files present in my git repository.
> Do not propose changes to these files, treat them as *read-only*.

### 31. technique: Per-model behaviour flags add targeted reminders to the system prompt: "lazy" models get a must-fully-implement reminder, "overeager" models a stay-in-scope reminder.
file: `aider/coders/base_coder.py`
>         if self.main_model.lazy:
>             final_reminders.append(self.gpt_prompts.lazy_prompt)
>         if self.main_model.overeager:
>             final_reminders.append(self.gpt_prompts.overeager_prompt)
file: `aider/coders/base_prompts.py`
>     overeager_prompt = """Pay careful attention to the scope of the user's request.
> Do what they ask, but no more.

### 32. technique: Tolerant edit application tries strategies from most literal to most flexible: exact search/replace, git cherry-pick, then diff-match-patch, each with blank-line stripping and relative-indentation preprocessing.
file: `aider/coders/search_replace.py`
> editblock_strategies = [
>     (search_and_replace, all_preprocs),
>     (git_cherry_pick_osr_onto_o, all_preprocs),
>     (dmp_lines_apply, all_preprocs),
> ]
file: `aider/coders/search_replace.py`
>     """Try a series of search/replace methods, starting from the most
>     literal interpretation of search_text. If needed, progress to more
>     flexible methods, which can accommodate divergence between
>     search_text and original_text and yet still achieve the desired
>     edits.

### 33. technique: The history-summary prompt writes the summary in the user's voice, weights recent turns over old ones, keeps function, library and file names, and forbids code blocks and conclusions.
file: `aider/prompts.py`
> summarize = """*Briefly* summarize this partial conversation about programming.
> Include less detail about older parts and more detail about the most recent messages.
file: `aider/prompts.py`
> The summary *MUST* include the function names, libraries, packages that are being discussed.
> The summary *MUST* include the filenames that are being referenced by the assistant inside the ```...``` fenced code blocks!
> The summaries *MUST NOT* include ```...``` fenced code blocks!
file: `aider/prompts.py`
> Phrase the summary with the USER in first person, telling the ASSISTANT about the conversation.

### 34. technique: When the user undoes the agent's last commit, the model is told explicitly that the change was hard-reset and to wait before retrying it.
file: `aider/prompts.py`
> undo_command_reply = (
>     "I did `git reset --hard HEAD~1` to discard the last edits. Please wait for further"
>     " instructions before attempting that change again. Feel free to ask relevant questions about"

### 35. technique: Benchmark hardening by cross-model difficulty: 7 models each attempted all 697 problems, and only the 225 problems solved by 3 or fewer models were kept.
file: `aider/website/_posts/2024-12-21-polyglot.md`
> The new benchmark uses 
> the 225 problems that were solved by 3 or fewer models.
file: `aider/website/_posts/2024-12-21-polyglot.md`
> Exercism provides a total of 697 coding problems in those 6 languages.
> A set of 7 of today's top coding models each attempted all 697 of
file: `benchmark/problem_stats.py`
> HARD_SET_NUM = 3  # Number of models that defines the hard set threshold

### 36. technique: The benchmark harness records failure-mode counters per task beyond pass rate: malformed responses, lazy "..." comments (by regex), syntax and indentation errors, exhausted context windows and test timeouts, and reports percent of cases well formed.
file: `benchmark/benchmark.py`
>             pat = r"^[+]? *[#].* [.][.][.] "
>             # Count the number of lines that match pat in response
file: `benchmark/benchmark.py`
>     pct_well_formed = 1.0 - res.num_with_malformed_responses / res.completed_tests
>     print(f"  percent_cases_well_formed: {pct_well_formed * 100:.1f}")

### 37. technique: Aider computes each release's share of new code it wrote from git attribution. A commit counts as aider's when its subject starts 'aider:' or carries a 'Co-authored-by: aider' trailer. Blame lines are then counted over source files, not docs or prompt files
file: `aider/website/docs/faq.md`
> [Aider is tightly integrated with git](/docs/git.html) so all
> of aider's code changes are committed to the repo with proper attribution.
> The 
> [stats are computed](https://github.com/Aider-AI/aider/blob/main/scripts/blame.py)
> by doing something like `git blame` on the repo,
> and counting up who wrote all the new lines of code in each release.
> Only lines in source code files are counted, not documentation or prompt files.
file: `scripts/blame.py`
>         if lower_subject.startswith("aider:") or "co-authored-by: aider" in lower_full:
>             author += " (aider)"
decision: evaluation/10 (mechanism): Plain telemetry where code can count: how much of the shipped work the agent authored in real use, with no labeller and no survey.
