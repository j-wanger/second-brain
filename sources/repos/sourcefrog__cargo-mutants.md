---
repo: sourcefrog__cargo-mutants
url: https://github.com/sourcefrog/cargo-mutants
commit: 6c720ae82a1784b84cfa06066f7b0d59ed1798d0
studied: 2026-11-16
files_read: [README.md, AGENTS.md, DESIGN.md, book/src/goals.md, book/src/vs-coverage.md, book/src/iterate.md, book/src/in-diff.md, book/src/performance.md, book/src/timeouts.md, src/timeouts.rs, src/process/unix.rs, src/in_diff.rs]
---
A mutation-testing tool for Rust: it injects plausible bugs into source code and reports which ones the test suite fails to catch. Relevant to agents as a check on whether a (possibly agent-written) test suite actually asserts behavior rather than merely executing code.

## Items

### 1. idea: Line coverage shows code was reached, not checked; injecting bugs and seeing which survive reveals tests that run code without asserting its behavior.
file: `book/src/vs-coverage.md`
> Coverage measurements tell you which lines of code (or other units) are reached
> while running a test. They don't tell you whether the test really _checks_
> anything about the behavior of the code.
file: `book/src/vs-coverage.md`
> For example, a function that writes a file and returns a `Result` might be
> covered by a test that checks the return value, but not by a test that checks
> that the file was actually written. cargo-mutants will try mutating the function
> to simply return `Ok(())` and report that this was not caught by any tests.

### 2. technique: Test timeout derived from the unmodified baseline run: max(minimum, ceil(baseline x multiplier)), default multiplier 5 and minimum 20 seconds, so hangs from injected changes are killed and the run continues.
file: `src/timeouts.rs`
>         let timeout = max(
>             options.minimum_test_timeout,
>             Duration::from_secs_f64(
>                 (baseline_duration.as_secs_f64() * options.test_timeout_multiplier.unwrap_or(5.0))
>                     .ceil(),
>             ),
>         );
file: `book/src/timeouts.md`
> The default test timeout is 5 times the baseline test time, with a minimum of 20 seconds.

### 3. technique: Each child command runs in its own process group so a timeout kills the whole grandchild tree with killpg, and Ctrl-C is intercepted and forwarded to that group.
file: `src/process/unix.rs`
> pub(super) fn configure_command(command: &mut Command) {
>     command.process_group(0);
> }
file: `src/process/unix.rs`
>     match killpg(pid, Signal::SIGTERM) {
file: `DESIGN.md`
> However, the test processes are then _not_ in cargo-mutants's process group. So
> if the user hits ctrl-c on `cargo mutants`, that signal will not get to the test
> processes: cargo mutants would stop but the test process that's actually chewing
> up the CPU will continue.
> 
> Therefore we need to also intercept the signal to cargo-mutants and manually
> pass it on to the subprocess group.

### 4. technique: Incremental verification scoped to a diff: only mutants whose line span intersects lines changed in the diff are tested, after checking the diff's new text matches the tree; docs warn it is no substitute for a full run.
file: `src/in_diff.rs`
>             for line in mutant.span.start.line..=mutant.span.end.line {
>                 if lines_changed.binary_search(&line).is_ok() {
file: `src/in_diff.rs`
>     if let Err(err) = check_diff_new_text_matches(&patches, &mutants) {
>         return Err(DiffFilterError::MismatchedDiff(err.to_string()));
>     }
file: `book/src/in-diff.md`
> `--in-diff` makes tests faster by covering the mutants that are most likely to be missed in the changed code. However, it's certainly possible that edits in one region cause code in a different region or a different file to no longer be well tested. Incremental tests are helpful for giving faster feedback, but they're not a substitute for a full test run.
