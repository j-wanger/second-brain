---
repo: Aider-AI__aider
url: https://github.com/Aider-AI/aider
commit: 5dc9490bb35f9729ef2c95d00a19ccd30c26339c
studied: 2026-11-16
files_read: [README.md, benchmark/README.md, aider/website/_posts/2023-07-02-benchmarks.md, aider/website/_posts/2023-12-21-unified-diffs.md, aider/website/_posts/2024-05-22-linting.md, aider/website/_posts/2024-05-22-swe-bench-lite.md, aider/website/_posts/2024-08-14-code-in-json.md, aider/website/_posts/2024-09-26-architect.md, aider/website/_posts/2024-12-21-polyglot.md, aider/website/_posts/2025-01-24-r1-sonnet.md, aider/repomap.py, aider/history.py, aider/linter.py, aider/coders/base_coder.py, aider/coders/chat_chunks.py, aider/coders/editblock_coder.py]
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
