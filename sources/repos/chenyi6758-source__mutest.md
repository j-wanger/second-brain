---
repo: chenyi6758-source__mutest
url: https://github.com/chenyi6758-source/mutest
commit: a22a563032efa73b8073ffd82a54fc3f06cbf09a
studied: 2026-11-16
files_read: [README.md, src/mutest/llm.py, src/mutest/cli.py]
---
A small Python mutation-testing tool that scores a pytest suite by killed mutants and asks an LLM to write tests for surviving mutants, accepting them only after they are run.

## Items

### 1. technique: LLM-generated tests are accepted only by execution: they must pass on the original code (else the whole generated file is discarded), then the targeted mutants are re-run to count which are actually killed
file: `src/mutest/cli.py`
>            # empirical check 1: generated tests must pass on ORIGINAL code
file: `src/mutest/cli.py`
>                print(f"warning: generated tests fail on original code — discarding file:\n{out[-800:]}",
>                       file=sys.stderr)
>                 gen_path.unlink(missing_ok=True)
>                 kept = []
>             else:
>                 # empirical check 2: re-run the targeted mutants with new tests
file: `README.md`
> With `--model`, mutest takes the top survived mutants, asks the LLM for one targeted test each, writes them to `tests/test_mutest_gen.py`, then **empirically verifies**: the new tests must pass on your original code and fail on the mutant. Score goes up only when the tests *provably* kill.

### 2. technique: an optional second model, meant to be a different provider, judges each generated test with a one-word YES/NO answer at temperature 0 before the execution check; a NO drops the test
file: `src/mutest/llm.py`
> "You are a strict test reviewer. Answer with exactly one word: "
> "YES or NO, followed by one short sentence of reasoning."
file: `src/mutest/llm.py`
>         resp = litellm.completion(model=model, messages=messages, temperature=0)
>         text = (resp.choices[0].message.content or "").strip()
>         ok = text.upper().startswith("YES")
file: `src/mutest/cli.py`
>                 if not ok:
>                     print(f"  -- judge rejected test for {m.id}: {reason}")
>                     continue

### 3. technique: the generation prompt gives the model the exact target (operator, line, original and mutated snippet) plus the module truncated to 6000 characters and existing tests truncated to 4000 as a style reference
file: `src/mutest/llm.py`
>     src = module_source[:6000]
>     tests = existing_tests[:4000]
file: `src/mutest/llm.py`
> "Write ONE pytest test function that PASSES on the original code "
> "and FAILS on the mutated code. Name it test_mutest_<something>. "
