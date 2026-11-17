---
repo: plasma-umass__coverup
url: https://github.com/plasma-umass/coverup
commit: d9ca25b9282621d2779560f2be397ab0683a6733
studied: 2026-11-16
files_read: [README.md, src/coverup/coverup.py, src/coverup/prompt/prompter.py, src/coverup/prompt/gpt_v2.py, src/coverup/prompt/gpt_v2_ablated.py, src/coverup/segment.py, src/coverup/codeinfo.py]
---
CoverUp is a research tool (UMass PLASMA, FSE 2025) that drives an LLM in a generate-run-measure loop to write pytest tests that raise a Python project's line and branch coverage.

## Items

### 1. technique: Each code segment gets a bounded chat loop (default 3 attempts): failing test returns error, no coverage gain returns missing lines, and only tests that run and add coverage are saved.
file: `src/coverup/coverup.py`
>     ap.add_argument('--max-attempts', type=int, default=3,
>                     help='max. number of prompt attempts for a code segment')
file: `src/coverup/coverup.py`
>         if not gained_lines and not gained_branches:
>             state.inc_counter('U')
>             if not (prompts := prompter.missing_coverage_prompt(seg, seg.missing_lines, seg.missing_branches)):
>                 log_write(args, seg, "Test doesn't improve coverage")
>                 break

### 2. technique: Test-runner error output is trimmed to the failure section before it is fed back to the model, conservatively leaving unrecognised formats untouched, to cut tokens.
file: `src/coverup/coverup.py`
> def clean_error(error: str) -> str:
>     """Conservatively removes pytest-generated (and possibly other) output not needed by GPT,
>        to cut down on token use.  Conservatively: if the format isn't recognized, leave it alone."""

### 3. technique: Context is given on demand through a get_info tool that returns a symbol's definition, following imports, with class member bodies replaced by "..." to reduce noise and tokens.
file: `src/coverup/prompt/gpt_v2.py`
>                         "description": "class, function or method name, as in 'f' for function f or 'C.foo' for method foo in class C."
file: `src/coverup/codeinfo.py`
> def _summarize(path: list[Module|ast.stmt]) -> Module|ast.stmt:
>     """Replaces portions of Class elements with "..." to reduce noise and tokens."""

### 4. technique: The prompt carries a segment excerpt (default line limit 50) in which only the uncovered lines are prefixed with their line numbers, plus a sentence naming which lines and branches do not execute.
file: `src/coverup/coverup.py`
>     ap.add_argument('--line-limit', type=int, default=50,
>                     help='attempt to keep code segment(s) at or below this limit')
file: `src/coverup/segment.py`
>                 if tag_lines and (i in self.lines_of_interest):
>                     excerpt.extend([f"{i:10}: ", code[i-1]])

### 5. technique: Each generated test is executed 5 times by default to detect flakiness, and run isolated to work around state pollution, before it counts as good.
file: `src/coverup/coverup.py`
>     ap.add_argument('--repeat-tests', type=int, default=5,
>                     help='number of times to repeat test execution to help detect flaky tests')
file: `src/coverup/coverup.py`
>                     help='run tests in isolation (to work around any state pollution) when measuring suite coverage')

### 6. technique: An ablation prompter switches off one prompt ingredient at a time (coverage tagging, the get_info tool, imports, error-fixing turns) to measure each one's contribution.
file: `src/coverup/prompt/gpt_v2_ablated.py`
>         with_coverage: bool = True,
>         with_get_info: bool = True,
>         with_imports: bool = True,
>         with_error_fixing: bool = True

### 7. finding: On Flask, one CoverUp run with gpt-4o-2024-05-13 raised coverage from 90.9% to 94.4% in about a minute for ~$4.19, with 55 good, 122 failed and 20 useless test attempts.
file: `README.md`
> Prompting gpt-4o-2024-05-13 for tests to increase coverage...
> (in the following, G=good, F=failed, U=useless and R=retry)
> 100%|███████████████████████████████████████| 92/92 [01:01<00:00,  1.50it/s, G=55, F=122, U=20, R=0, cost=~$4.19]
> Measuring coverage...  94.4%
file: `README.md`
> In just over a minute, CoverUp increases Flask's test coverage from 90.9% to 94.4%.
limits: a single illustrative run on one package with one model; the full evaluation is in the FSE 2025 paper, not in the repo. The README's CodaMosa comparison is a graph only ("higher coverage than CodaMosa for most modules"), with no numbers in text.
