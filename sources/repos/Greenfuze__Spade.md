---
repo: Greenfuze__Spade
url: https://github.com/Greenfuze/Spade
commit: 6306e203732f7c4553d1564c5250396b7f84a315
studied: 2026-11-16
files_read: [CLAUDE.md, README_LLM0.md, paper_data/rig_definition.md, paper_data/stats_log.md, tests/deterministic/STATUS.md, tests/deterministic/RIG_REGRESSION_ANALYSIS.md, tests/deterministic/EVALUATION_QUESTIONS.md, tests/deterministic/analysis_images/analysis_v14.md, llm0/v6/base_agent_v6.py, llm0/v6/phase2_source_structure_store.py]
---
Spade builds a Repository Intelligence Graph (RIG), an evidence-backed JSON of a repo's build components, dependencies and tests, and measures whether handing it to coding agents (Claude, Codex, Cursor) improves their answers to build-structure questions; it also contains a series of multi-phase LLM pipelines that try to generate the RIG.

## Items

### 1. finding: Pre-computed structured repo map in the prompt: across 8 repositories, 12.2% average score improvement and 53.9% average time reduction; complexity vs benefit R²=0.46; per difficulty +3.7% easy, +19.0% medium, +17.8% hard.
file: `tests/deterministic/analysis_images/analysis_v14.md`
> This comprehensive analysis evaluates RIG (Repository Information Generation) effectiveness across 8 repositories of varying complexity. RIG demonstrates **12.2% average score improvement** and **53.9% average time reduction** across all tests.
file: `tests/deterministic/analysis_images/analysis_v14.md`
> **Key Finding**: Repository complexity shows a **moderate positive correlation** (R²=0.46) with RIG benefit—the more complex the repository, the more valuable RIG becomes.
file: `tests/deterministic/analysis_images/analysis_v14.md`
> | **Easy** | 80 | +3.7% | +62.3% |
> | **Medium** | 80 | +19.0% | +66.2% |
> | **Hard** | 80 | +17.8% | +66.4% |
file: `tests/deterministic/analysis_images/analysis_v14.md`
> - Formula: `((Score_RIG - Score_NORIG) / Score_NORIG) × 100`
limits: improvements are relative, not absolute points; 3 agents (Claude, Codex, Cursor); 80 questions per difficulty; efficiency assumes equal time per question; an earlier 3-repo analysis (STATUS.md) reported R²=0.996, which the 8-repo result supersedes; synthetic test repos plus metaffi; ground truth was corrected several times.

### 2. finding: Structured context caused regressions in one agent: 4 cases where the with-RIG answer was wrong and without-RIG right, all Cursor, all incomplete transitive-dependency lists; adding "find ALL transitive dependents (recursively)!" fixed them.
file: `tests/deterministic/RIG_REGRESSION_ANALYSIS.md`
> - **Total Regressions**: 4 across 3 repositories
> - **Most Affected Agent**: cursor (100%) - 4 out of 4 regressions
file: `tests/deterministic/RIG_REGRESSION_ANALYSIS.md`
> RIG provides direct dependencies but cursor-agent fails to traverse the complete transitive closure. With NORIG, cursor is forced to manually trace dependencies, which paradoxically leads to more thorough analysis.
file: `tests/deterministic/RIG_REGRESSION_ANALYSIS.md`
> **Fix**: Adding "find ALL transitive dependents (recursively)!" to questions causes cursor to answer correctly (validated with metaffi Q23 and meson Q24).
limits: 4 cases; fix validated on 2 of them (metaffi Q23, meson Q24); cursor ran the composer-1 model; three other apparent regressions were traced to bad ground truth or scoring; no agent internal logs.

### 3. idea: Handing an agent pre-digested structure can make it stop early: it answers from the direct lookup and skips the traversal it would have done by hand, giving plausible partial answers; state completeness requirements explicitly and add a completeness check.
file: `tests/deterministic/RIG_REGRESSION_ANALYSIS.md`
> - **RIG is NOT a silver bullet** - it changes agent behavior in unpredictable ways
> - **Agent implementation matters** - some agents (claude, codex) handle RIG well, others (cursor) don't
> - **Question phrasing matters MORE with RIG** - implicit requirements must be explicit for cursor
file: `tests/deterministic/RIG_REGRESSION_ANALYSIS.md`
> 3. Consider adding pre-computed transitive closure to RIG as fallback

### 4. finding: A larger, correct context file broke one agent under automation: after a fix grew the RIG from 32KB to 58KB, Codex timed out (>1200s) in the harness though a manual run finished in 140s.
file: `tests/deterministic/STATUS.md`
> **Issue**: Codex timed out (>1200s) with new RIG when it should be faster
file: `tests/deterministic/STATUS.md`
> - **Before CMake fix**: 15 source files, 32KB RIG → Codex worked
> - **After CMake fix**: 274 source files, 58KB RIG → Codex timeout in automation
> - **Manual test**: 140s completion (SUCCESS)
limits: single repository (metaffi), single agent; root cause in the automation harness left unsolved ("Automation issue remains unsolved but deprioritized").

### 5. technique: Phase retry loop: after each agent run the phase's store is validated; on failure the errors plus a canned suggestion are appended to the prompt for the next attempt (max_retries 10), and the retry context is cleared on success.
file: `llm0/v6/base_agent_v6.py`
>         self.max_retries = 10  # Increased from 5 to 10 for better reliability
file: `llm0/v6/base_agent_v6.py`
>                 # Validate the result
>                 if phase_store.is_valid():
>                     self.logger.info("✅ Phase completed successfully!")
>                     # Clear retry context on success
>                     self._retry_context = []
>                     return phase_store
file: `llm0/v6/base_agent_v6.py`
>             f"PREVIOUS ERROR (Attempt {ctx['attempt']}): {ctx.get('error', 'Validation failed')}\n"
>             f"SUGGESTION: {ctx.get('suggestion', 'Please fix the errors and try again')}"

### 6. technique: Phase-specific stores with deterministic handoff: each pipeline phase writes into its own object through tools, and the next phase's store constructor copies only the fields it needs from the previous store, with no LLM in the handoff.
file: `llm0/v6/phase2_source_structure_store.py`
>         # Extract information from Phase 1 (constructor-based handoff)
>         if previous_stores and len(previous_stores) > 0:
>             phase1_store = previous_stores[0]
>             self.source_dirs_to_explore = getattr(phase1_store, 'directory_structure', {}).get('source_dirs', [])
file: `paper_data/stats_log.md`
> 1. **Context Isolation**: Each phase only sees its own object, not cumulative context

### 7. finding: Final-assembly context explosion: phases 1-7 averaged 92.15% accuracy, but the phase merging all prior JSON overwhelmed the model; building the result incrementally through tools reached 95.00% and was 62.33% faster than V4.
file: `paper_data/stats_log.md`
> - **Phase 8 (RIG Assembly)**: Context explosion when generating complete RIG from all previous phases
> - **Context Size**: Phase 8 must combine ALL results from phases 1-7 into single JSON
file: `paper_data/stats_log.md`
> - **Total Tests**: 1 comprehensive test run
> - **Success Rate**: 1/1 tests (100.00%)
> - **Average Accuracy**: 95.00% (V4+ enhanced architecture)
file: `paper_data/stats_log.md`
> - **Performance Improvement**: 62.33% faster than V4, 74.89% faster than V5
file: `paper_data/stats_log.md`
> - **Average Accuracy**: 92.15% (across all successful tests)
limits: V4+ result is 1 test run on the small cmake_hello_world repository; GPT-5-nano at temperature 0; accuracy is "manual verification against repository ground truth"; the log's own summary lines are loose (it reports "+92.15% accuracy" as an improvement over failed runs).
