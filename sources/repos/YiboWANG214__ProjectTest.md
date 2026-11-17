---
repo: YiboWANG214__ProjectTest
url: https://github.com/YiboWANG214/ProjectTest
commit: a893144b017c44e9a042d605a04baa447f525433
studied: 2026-11-16
files_read: [README.md, .history/README_20250217171951.md, generation/self_fix/generate_py_tests_claude_self_fix.py, generation/self_fix/generate_py_tests_open_self_fix.py, generation/others/unique_contribution.py, ProjectTest/Python/original_prompt.json]
---
ProjectTest, a benchmark of 20 small projects per language (Python, Java, JavaScript) for project-level LLM unit-test generation, with scripts for one round of LLM self-fixing from test-run errors. The repo holds no result numbers; those are in the paper.

## Items

### 1. technique: One-round self-fix from execution feedback: run the generated tests under coverage, then feed the raw test output back in the same conversation (original prompt + first answer) and ask for the entire fixed test file
file: `generation/self_fix/generate_py_tests_claude_self_fix.py`
>         results = subprocess.run(["coverage", "run", "-m", "pytest"], text=True, capture_output=True)
file: `generation/self_fix/generate_py_tests_claude_self_fix.py`
>     fix_prompt = f"Here are the error messages from the tests:\n{error_messages}\n\nErrors exist in the generated unit tests.\n\nPlease fix the unit tests to address these errors and provide the entire unit tests."
>     messages = conversation_history + [
>         {"role": "user", "content": fix_prompt}
>     ]

### 2. technique: Fix-turn context budget for small-window models: keep the system prompt, first answer and fix prompt in priority order, give the original source code what is left, and reserve 2000 tokens for output
file: `generation/self_fix/generate_py_tests_open_self_fix.py`
>         # priority: system_prompt, generated_tests (initial response), fix_prompt, initial prompt
file: `generation/self_fix/generate_py_tests_open_self_fix.py`
>             token_nums = max_input_tokens - system_prompt_len - initial_response_len - fix_prompt_len - 2000
