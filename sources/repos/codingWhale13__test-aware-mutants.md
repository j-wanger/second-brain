---
repo: codingWhale13__test-aware-mutants
url: https://github.com/codingWhale13/test-aware-mutants
commit: 2e27474ea15a7a1c8e41bd57bda22d79f0e3df40
studied: 2026-11-16
files_read: [README.md, llm/prompts.py, llm/iterative_mutant_generator.py, helpers/mutant_generator_pipeline.py, evaluate/compare_agent1_and_agent2.py]
---
Code for an ESEM 2026 paper on LLM mutant generation: the model gets a problem, its canonical solution and the visible base tests, and must write a subtle bug that passes those tests but fails hidden EvalPlus tests. Results live on Zenodo, not in the repo, so no numbers are reported here.

## Items

### 1. technique: Multi-turn self-correction driven by execution results: each attempt is classified, and the next user turn carries status-specific feedback (up to 3 failing inputs with expected vs got, or "try a qualitatively different strategy"); the best-ranked attempt is kept.
file: `llm/iterative_mutant_generator.py`
> MAX_FEEDBACK_EXAMPLES = 3  # Number of failing test cases to show in feedback
file: `llm/iterative_mutant_generator.py`
>                 f"  Input: {inp}\n  Expected: {expected}\n  Got:      {got}"
file: `llm/iterative_mutant_generator.py`
>         "Try a qualitatively different mutation strategy. Consider:\n"
file: `llm/iterative_mutant_generator.py`
>     STATUS_RANK = {"SUCCESS": 4, "UNDETECTED": 3, "REJECTED": 2, "INVALID": 1}

### 2. technique: Visible vs held-out test oracle: an output must pass the tests the model saw, and success is judged only by hidden extended tests, giving four disjoint statuses (INVALID, REJECTED, SUCCESS, UNDETECTED).
file: `helpers/mutant_generator_pipeline.py`
>     if base_diff > 0:
>         mutant["status"] = "REJECTED"
>         return mutant
file: `helpers/mutant_generator_pipeline.py`
>     if plus_diff > 0:
>         mutant["status"] = "SUCCESS"
>     else:
>         mutant["status"] = "UNDETECTED"
file: `README.md`
> - **SUCCESS**: Mutant passes base tests but is killed by an extended test

### 3. technique: Context ablation by paired prompts: each prompt has a test-blind twin identical except that the base tests are removed from the user message and system prompt, isolating the value of that context.
file: `llm/prompts.py`
>     "AGENT1-TB": {
>         "mode": "test-blind",
>         "requires_tests": False,
file: `README.md`
> - `AGENT1-TB`: Same as `AGENT1-TA` but without mentioning base tests in the prompt

### 4. technique: Structured reasoning scaffold in the system prompt: fixed one-or-two-sentence fields (what it does, base test coverage, blind spots, mutation plan, base test trace) instead of a free "mental dry-run", with output parsed from a tagged block.
file: `llm/prompts.py`
>             "Reason inside <thinking> tags using this exact structure, keep each field to one "
>             "or two sentences maximum:\n\n"
file: `llm/prompts.py`
>             "BASE TEST TRACE: [For each base test input, confirm in one word the mutant output matches expected]\n"
file: `llm/iterative_mutant_generator.py`
>     match = re.search(r"<mutant>(.*?)</mutant>", response_text, re.DOTALL)
