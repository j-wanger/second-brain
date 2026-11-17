---
repo: reSHARMA__ContextCov
url: https://github.com/reSHARMA/ContextCov
commit: b4e4a4e04afd3c9f7da9a5861a15e584320442bc
studied: 2026-11-16
files_read: [README.md, AGENTS.md, examples/README.md, src/router.py, src/contextual_compression.py, src/stable_id.py, src/static_check_generator.py, src/static_runner.py, src/contextcov_runtime/check_process.py]
---
ContextCov compiles the rules in an agent instruction file (AGENTS.md, CLAUDE.md, copilot-instructions) into executable checks: static analyzers, import-graph queries, LLM review and PATH shims that block commands. It is a companion paper artifact (arXiv:2603.00822).

## Items

### 1. idea: Rules in agent instruction files are only suggestions; compile each one into an executable check routed to the cheapest mechanism that can decide it, and report rules that could not be compiled.
file: `README.md`
> Your `AGENTS.md` says "never use tab indentation" and "the web layer must not import
> from core directly." Nothing enforces that. Coding agents read those files as
> suggestions, and reviewers are left checking by hand.
file: `README.md`
> This writes `owner_repo_AGENTS.mapping.json` containing every generated check.
> Rules that could not be compiled into a check are reported so you know they are
> not being enforced.

### 2. technique: An LLM router with few-shot examples maps each compressed rule to one or more of four enforcement engines (source, process, deterministic architecture, LLM-as-judge architecture), and returns an empty list for vague rules.
file: `src/router.py`
> **Classification rule for architecture:** If the rule describes a specific file path, import pattern, or directory structure, classify as ARCH_DETERMINISTIC. If the rule describes a subjective quality, design pattern, or clean-code principle that requires reasoning, classify as ARCH_SEMANTIC.
file: `src/router.py`
> - If the constraint is vague or unenforceable (e.g., "Write clean code" with no specifics), return {"strategies": []}.

### 3. technique: Each markdown section is rewritten by an LLM from its header breadcrumb plus leaf text into one self-contained constraint ("backward slicing"), falling back to the raw text when the model returns nothing.
file: `src/contextual_compression.py`
> - The last part of the content (the leaf) is the main instruction; the headers are context.
> - Remove anything not relevant to that main instruction (backward slicing).
file: `src/contextual_compression.py`
>     if not content:
>         content = segment.content

### 4. technique: Sections get content-addressed IDs (sha256 of header path, normalized text and a dedup index), so re-running after an edit regenerates only changed sections and costs no LLM calls for the rest.
file: `src/stable_id.py`
>     key = f"{header_path}||{normalized_content}||{dedup_index}"
>     return hashlib.sha256(key.encode("utf-8")).hexdigest()
file: `README.md`
> updates **incrementally**: each section is keyed by a content hash of its heading
> path plus its text, so only sections you actually edited are recompressed,
> rerouted and regenerated. Everything else keeps its existing checks and costs no
> LLM calls.

### 5. technique: LLM-generated check code is validated by ast.parse plus a dry-run exec with empty inputs; on failure the error is appended as a user message and generation is retried (default 1 retry).
file: `src/static_check_generator.py`
>     max_validation_retries: int = 1,
file: `src/static_check_generator.py`
>             ok, last_validation_error = validate_generated_check(code)
>         if ok:
>             break
>         if attempt < max_validation_retries:
>             messages.append(

### 6. technique: The check-generator prompt tells the model to run its draft check against the real repository, sample flagged files for false positives, and narrow trigger or fail condition before answering.
file: `src/static_check_generator.py`
> **In-prompt self-validation loop (required):** Before finalizing your output, run your draft check against the real repository using the provided script/venv command (when available in this environment). If your draft flags many legitimate files, revise it by (a) narrowing trigger scope and/or (b) tightening fail conditions, then run it again.

### 7. technique: A check whose parser backend is broken is recorded as skipped instead of run with no AST, because running it would report a pass that was never evaluated.
file: `src/static_runner.py`
>             # The check targets this file's language but the tree-sitter backend is
>             # broken. Running it with tree=None makes it report a pass it never
>             # evaluated, so skip it and record that it was skipped instead.
file: `AGENTS.md`
> - A check that cannot be evaluated must be reported as skipped, never as passed.

### 8. technique: Command rules are enforced at runtime by PATH shims that run generated Python checks on the command's args and block (exit 1) before the real binary runs; an agent is pointed at a wrapping shell.
file: `src/contextcov_runtime/check_process.py`
> Loaded by the shim dispatcher. Reads .contextcov/compliance_db.json (relative to this
> script's parent directory), finds all checks where type=PROCESS and trigger=command_name,
> executes each check's code with args and env in scope. Blocks (exit 1) if any check
> sets result = (False, message); otherwise exits 0 and the dispatcher runs the real binary.
file: `README.md`
> Point your coding agent at `.contextcov/runtime/agent_shell.sh` to run it under
> the same interception.

### 9. instance: Generated checks are executed with exec() in-process with user privileges, so the mapping must be reviewed before enforcement; the process shim fails open, allowing commands when no check DB exists. (unmeasured)
file: `README.md`
> **ContextCov generates Python with an LLM and then executes it.** Generated
> checks run via `exec()` in your own process with your privileges
file: `src/contextcov_runtime/check_process.py`
>     if not db:
>         sys.exit(0)  # No DB: allow command
