---
repo: se2p__pynguin
url: https://github.com/se2p/pynguin
commit: 719ebf9c83de181ba76e2332577d4348b1c416f5
studied: 2026-11-16
files_read: [README.md, AGENTS.md, CLAUDE.md, CHANGELOG.md, workflows/quick-eval.md, src/pynguin/large_language_model/AGENTS.md, src/pynguin/large_language_model/prompts/AGENTS.md, src/pynguin/large_language_model/parsing/AGENTS.md, src/pynguin/large_language_model/query_strategy.py, src/pynguin/large_language_model/request.py, src/pynguin/large_language_model/cache.py, src/pynguin/large_language_model/prompts/prompt.py, src/pynguin/refinement/AGENTS.md, src/pynguin/refinement/pipeline.py, src/pynguin/ga/algorithms/llmosalgorithm.py]
---
Pynguin is a research search-based unit-test generator for Python that optionally mixes LLM calls into its evolutionary search (seeding, stall intervention, assertion and type inference) and post-processes generated tests with an LLM refinement pipeline gated by execution, mutation and coverage checks.

## Items

### 1. technique: The LLM is called only when search stalls: a tracker counts iterations without new covered goals (or a time window) and triggers an intervention, then doubles the plateau threshold after each one, with a separate cap on stall interventions.
file: `src/pynguin/ga/algorithms/llmosalgorithm.py`
>         if current_covered != self.last_length_of_covered_goals:
>             self.plateau_counter = 0
>             self.last_gain_time = time.time()
>         else:
>             self.plateau_counter += 1
file: `src/pynguin/ga/algorithms/llmosalgorithm.py`
>     def reset(self) -> None:
>         """Resets tracking state after an intervention."""
>         self.plateau_counter = 0
>         self.last_gain_time = time.time()
>         if self._llm_config.stall_detection_window_seconds <= 0:
>             self.max_plateau_len *= 2
file: `src/pynguin/ga/algorithms/llmosalgorithm.py`
>         # global llm_calls_counter (which also counts pre-search/seeding queries) so
>         # that ``max_llm_interventions`` caps stall queries independently.

### 2. technique: LLM queries can run asynchronously on a background worker so the search never blocks; a new query is skipped while one is in flight, results are polled each iteration, and blocked wall-time is tracked for the sync mode.
file: `src/pynguin/large_language_model/query_strategy.py`
>         if self.is_in_progress():
>             _logger.debug("Skipping LLM query: another query is already in progress.")
>             return None
>         self._future = self._executor.submit(query_fn)
>         return None
file: `src/pynguin/large_language_model/query_strategy.py`
>     def blocked_seconds(self) -> float:
>         """Wall-clock seconds the caller has spent blocked inside execute().

### 3. technique: LLM-written tests are parsed, validated and normalized, never trusted: each statement gets exactly one disposition (admitted, unresolved call, dropped unknown names, assertion lifted/kept/dropped), counts are logged, and seeds that raise or time out are filtered before entering the archive.
file: `src/pynguin/large_language_model/parsing/AGENTS.md`
> - **`Disposition`** (enum): how a single statement was handled. Every
>   non-empty source statement is tagged with exactly one member, so the counts
>   form a partition: `ADMITTED`, `ADMITTED_UNRESOLVED_CALL`, `ADMITTED_IMPORT`,
>   `ADMITTED_COMPOUND`, `DROPPED_UNKNOWN_NAMES`, `DROPPED_UNSUPPORTED_SHAPE`,
>   `ASSERTION_LIFTED`, `ASSERTION_KEPT_RAW`, `ASSERTION_DROPPED`.
file: `src/pynguin/ga/algorithms/llmosalgorithm.py`
>         working_chromosomes = self._filter_working_test_cases(llm_chromosomes)
>         if not working_chromosomes:
>             self._logger.warning(
>                 "All %d initial LLM test cases raised exceptions or timed out; "

### 4. technique: Responses are cached on disk under a SHA-256 of the full rendered request (messages, model, temperature, max_tokens, stop, thinking flag), giving reproducible runs and lower API cost.
file: `src/pynguin/large_language_model/request.py`
>         data = {
>             "messages": self.messages,
>             "model": self.model,
>             "temperature": self.temperature,
>             "max_tokens": self.max_tokens,
>             "stop": self.stop,
>             "enable_thinking": self.enable_thinking,
>         }
>         serialized = json.dumps(data, sort_keys=True)
>         return hashlib.sha256(serialized.encode("utf-8")).hexdigest()

### 5. technique: Prompt templates live in YAML and are checked at load and render time: the Jinja variables a template references must equal the declared variable set, and render rejects any mismatch in provided variables.
file: `src/pynguin/large_language_model/prompts/prompt.py`
>         declared = set(self._template_vars())
>         if referenced != declared:
>             raise ValueError(
>                 f"Mismatch in {self.__class__.__name__}: "
>                 f"referenced template variables {referenced} do not match "
>                 f"declared variables {declared}"
>             )

### 6. technique: LLM repair loop with deterministic shortcuts: timeouts abort immediately (retrying would burn calls), strict-xfail markers are stripped without the LLM, and a failing inferred assertion is deleted rather than sent to the LLM, which could make it vacuous.
file: `src/pynguin/refinement/pipeline.py`
>             # A test that runs into its time limit will do so again on every repair
>             # attempt, so give up immediately rather than spending LLM calls (and
>             # another full timeout per validation) on it.
file: `src/pynguin/refinement/pipeline.py`
>             # Assertion-failure policy: discard the inferred assertion rather
>             # than asking the LLM to "fix" it (which could make it vacuous).

### 7. technique: An LLM-refined test is accepted only if it still has a meaningful check and preserves the original's coverage (tolerance 0.0); mutation analysis prunes added assertions that kill no surviving mutant, otherwise it reverts to the original.
file: `src/pynguin/refinement/pipeline.py`
>         if _has_meaningful_check(original_code) and not _has_meaningful_check(current_code):
>             return {
>                 "success": False,
>                 "error": "Refinement removed all assertions (vacuous test); reverting to original.",
file: `src/pynguin/refinement/pipeline.py`
>         coverage_passed, coverage_details = check_coverage_preservation(
>             original_test=original_code,
>             refined_test=current_code,
>             module_under_test=self.module_under_test,
>             tolerance=0.0,
file: `src/pynguin/refinement/AGENTS.md`
> added assertions and new tests that kill no surviving mutant are pruned

### 8. instance: Batch-vs-per-item trade-off for LLM refinement: one whole-module request is the token-efficient default but higher variance, so any test missing, truncated or unparseable in the batched response falls back to per-test requests (unmeasured).
file: `src/pynguin/refinement/AGENTS.md`
> `combined` is the most token-efficient and highest-variance mode; `per_test` is the most
> robust and is the automatic **fallback**.
file: `src/pynguin/refinement/AGENTS.md`
> Any test that is **missing** (when count mismatches and name is not found), from a
> **truncated/unparseable** response, or whose finish stage raises falls back to the
> per-test path (`_process_one_test`) and is logged. A whole-module `# LLM error` sentinel
> or parse failure falls the entire module back to per-test.

### 9. instance: Agent guidance is split into a hierarchy of per-directory AGENTS.md files that link to parent and children, with CLAUDE.md just pointing at AGENTS.md (unmeasured).
file: `CLAUDE.md`
> **See [AGENTS.md](./AGENTS.md) for:**
file: `src/pynguin/large_language_model/AGENTS.md`
> <!-- Parent: ../AGENTS.md -->
file: `AGENTS.md`
> - **For LLM features:** See `src/pynguin/large_language_model/AGENTS.md`
