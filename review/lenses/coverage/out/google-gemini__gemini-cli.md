---
repo: google-gemini__gemini-cli
lens: coverage
---
## Items

### instance: Gemini CLI's behavioral-eval guide asks for small evals (its good example has 2-3 files) that fail before the prompt or tool change: observe a failure, reproduce it reliably, change, then confirm it passes (unmeasured)
file: `evals/README.md`
> - **Maintainable Size**: Evals should be small enough to reason about and
>   maintain. We probably can't check in an entire repo as a test case, though
>   over time we will want these evals to mature into more and more realistic
>   scenarios.
>   - _Good_: A test setup with 2-3 files (e.g., a source file, a config file, and
>     a test file) that isolates the specific behavior being evaluated.
>   - _Bad_: A test setup containing dozens of files from a complex framework
>     where the setup logic itself is prone to breaking.
file: `evals/README.md`
> - **Fail First**: Have tests that failed before your prompt or tool change. We
>   want to be sure the test fails before your "fix". It's pretty easy to
>   accidentally create a passing test that asserts behaviors we get for free. In
>   general, every eval should be accompanied by prompt change, and most prompt
>   changes should be accompanied by an eval.
>   - _Good_: Observing a failure, writing an eval that reliably reproduces the
>     failure, modifying the prompt/tool, and then verifying the eval passes.
>   - _Bad_: Writing an eval that passes on the first run and assuming your new
>     prompt change was responsible.
decision: evaluation/8 (supports): States the reason for turning observed failures into cases (a fresh eval often asserts behaviour the agent already had) and a size bound that keeps cases comparable.
