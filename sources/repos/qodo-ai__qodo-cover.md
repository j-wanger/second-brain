---
repo: qodo-ai__qodo-cover
url: https://github.com/qodo-ai/qodo-cover
commit: adcf55baba40e8fbf8a84e68b70d08bef1e2b9c9
studied: 2026-11-16
files_read: [README.md, docs/features.md, docs/top_level_sequence_diagram.md, docs/repo_coverage.md, cover_agent/settings/test_generation_prompt.toml, cover_agent/settings/analyze_test_run_failure.toml, cover_agent/settings/analyze_test_against_context.toml, cover_agent/settings/configuration.toml, cover_agent/settings/token_handling.py, cover_agent/unit_test_validator.py, cover_agent/unit_test_generator.py, cover_agent/record_replay_manager.py, cover_agent/coverage_processor.py, cover_agent/cover_agent.py, cover_agent/utils.py, cover_agent/lsp_logic/utils/utils_context.py]
---
An LLM agent (now unmaintained) that generates unit tests for a source file and keeps only those that run, pass and raise coverage, looping until a coverage target or iteration cap is reached.

## Items

### 1. technique: Each generated test is inserted, run, and kept only if it passes and strictly raises coverage; otherwise the test file is rolled back to its original content and the attempt logged as a failure.
file: `cover_agent/unit_test_validator.py`
> if new_percentage_covered <= self.current_coverage:
>                         # Coverage has not increased, rollback the test by removing it from the test file
>                         with open(self.test_file_path, "w") as test_file:
>                             test_file.write(original_content)
>                             test_file.flush()
>                         self.logger.info("Test did not increase coverage. Rolling back.")
file: `cover_agent/unit_test_validator.py`
> if exit_code != 0:
>                     # Test failed, roll back the test file to its original content
>                     with open(self.test_file_path, "w") as test_file:
>                         test_file.write(original_content)

### 2. technique: On a failed test run a second LLM call summarizes stdout/stderr into a short failure analysis; failed tests plus that analysis are fed into the next generation prompt with an instruction not to repeat them.
file: `cover_agent/settings/analyze_test_run_failure.toml`
> Short and concise analysis of why the test run failed, and recommended Fixes (dont add any other information):
file: `cover_agent/unit_test_generator.py`
> failed_test_runs_value += f"Failed Test:\n```\n{code}\n```\n"
file: `cover_agent/settings/test_generation_prompt.toml`
> Below is a list of failed tests that were generated in previous iterations. Do not generate the same tests again, and take these failed tests into account when generating new tests.

### 3. technique: The source file is shown to the model with added line numbers so it can map the coverage report's uncovered lines to code, and each proposed test must declare the lines it aims to cover.
file: `cover_agent/unit_test_generator.py`
> source_file_numbered="\n".join(f"{i + 1} {line}" for i, line in enumerate(self.source_code.split("\n"))),
file: `cover_agent/settings/test_generation_prompt.toml`
> Note that we have manually added line numbers for each line of code, to help you understand the code coverage report.
file: `cover_agent/settings/test_generation_prompt.toml`
>     lines_to_cover: str = Field(description="A list of line numbers, currently uncovered, that this specific new test aims to cover")

### 4. technique: LLM responses are recorded per source+test file hash and prompt hash for replay in integration tests; a miss falls back to fuzzy matching (token_sort_ratio, threshold 95, first 1000 characters of the prompt).
file: `cover_agent/record_replay_manager.py`
> prompt_hash = truncate_hash(hashlib.sha256(str(prompt).encode()).hexdigest(), self.HASH_DISPLAY_LENGTH)
file: `cover_agent/record_replay_manager.py`
>             ratio = fuzz.token_sort_ratio(current_text, recorded_text)
file: `cover_agent/settings/configuration.toml`
> fuzzy_lookup_threshold = 95
> fuzzy_lookup_prefix_length = 1000
file: `README.md`
> To save LLM service credits, a response recording mode is available. The starting point is a group hash, generated from the hashes of the source and test files used in each test run. If either file changes, the corresponding LLM responses should be re-recorded.

### 5. technique: Extra context files are capped at 20000 tokens; overflow is cut by character count estimated from the chars-per-token ratio with a 0.9 safety factor and marked "...(truncated)".
file: `cover_agent/settings/configuration.toml`
> [include_files]
> limit_tokens = true
> max_tokens = 20000
file: `cover_agent/settings/token_handling.py`
>         chars_per_token = num_chars / num_input_tokens
>         factor = 0.9  # reduce by 10% to be safe
>         num_output_chars = int(factor * chars_per_token * max_tokens)
file: `cover_agent/settings/token_handling.py`
>                 clipped_text += "\n...(truncated)"

### 6. technique: In whole-repo mode, context for each test file is gathered via tree-sitter plus a language server; an LLM call then classifies whether it is a unit test and picks the main file under test, the rest becoming included context.
file: `cover_agent/lsp_logic/utils/utils_context.py`
>         context_files, context_symbols = await lsp.get_direct_context(
>             captures, args.project_language, args.project_root, rel_file
>         )
file: `cover_agent/settings/analyze_test_against_context.toml`
> 1. Is this test file a unit test?
> 2  Among the context files, which file can be seen as the primary file being tested?
file: `cover_agent/lsp_logic/utils/utils_context.py`
>                     context_files_include = [f for f in context_files if f != file]

### 7. technique: Before trusting the coverage signal, the agent checks that the coverage report's modification time is later than the test command's start, warning when the report is stale.
file: `cover_agent/coverage_processor.py`
>         if not file_mod_time_ms > time_of_test_command:
>             self.logger.warning(
