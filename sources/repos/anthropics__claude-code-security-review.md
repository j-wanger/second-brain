---
repo: anthropics__claude-code-security-review
url: https://github.com/anthropics/claude-code-security-review
commit: 0c6a49f1fa56a1d472575da86a94dbc1edb78eda
studied: 2026-11-16
files_read: [README.md, claudecode/evals/README.md, claudecode/findings_filter.py, claudecode/claude_api_client.py, claudecode/prompts.py, claudecode/github_action_audit.py, claudecode/constants.py, action.yml, .claude/commands/security-review.md]
---
A GitHub Action and Claude Code slash command that runs an agent over a PR diff to find security vulnerabilities, then passes each finding through deterministic exclusion rules and a second per-finding LLM judgment to cut false positives.

## Items

### 1. technique: Two-stage false-positive filter: regex hard-exclusion rules drop low-signal finding classes (DoS, rate limiting, memory safety outside C/C++), then each surviving finding gets its own LLM call returning keep_finding plus a 1-10 confidence.
file: `claudecode/findings_filter.py`
> # If file doesn't have a C/C++ extension (including no extension), exclude memory safety findings
> if file_ext not in c_cpp_extensions:
file: `claudecode/findings_filter.py`
>             for orig_idx, finding in findings_after_hard:
>                 # Call Claude API for single finding
>                 success, analysis_result, error_msg = self.claude_client.analyze_single_finding(
>                     finding, pr_context, self.custom_filtering_instructions
>                 )
file: `claudecode/claude_api_client.py`
> Assign a confidence score from 1-10:
> - 1-3: Low confidence, likely false positive or noise
> - 4-6: Medium confidence, needs investigation  
> - 7-10: High confidence, likely true vulnerability

### 2. technique: The per-finding verifier fails open: if the judging LLM call fails, the finding is kept with a default confidence of 10.0 rather than dropped.
file: `claudecode/findings_filter.py`
>                     # Claude API call failed for this finding - keep it with warning
>                     logger.warning(f"Claude API call failed for finding {orig_idx}: {error_msg}")
>                     enriched_finding = finding.copy()
>                     enriched_finding['_filter_metadata'] = {
>                         'confidence_score': 10.0,  # Default high confidence

### 3. technique: Context fallback on overflow: when Claude Code reports "Prompt is too long", the audit is retried with the PR diff removed and the agent told to explore changed files with its tools instead.
file: `claudecode/github_action_audit.py`
>         # If prompt is too long, retry without diff
>         if not success and error_msg == "PROMPT_TOO_LONG":
file: `claudecode/prompts.py`
> NOTE: PR diff was omitted due to size constraints. Please use the file exploration tools to examine the specific files that were changed in this PR.

### 4. instance: Slash-command version orchestrates sub-agents: one sub-task finds vulnerabilities, then one parallel sub-task per finding filters false positives, and findings under confidence 8 are dropped. The Python action instead uses the verifier's keep_finding flag, not a threshold of 8. (unmeasured)
file: `.claude/commands/security-review.md`
> 1. Use a sub-task to identify vulnerabilities. Use the repository exploration tools to understand the codebase context, then analyze the PR changes for security implications. In the prompt for this sub-task, include all of the above.
> 2. Then for each vulnerability identified by the above sub-task, create a new sub-task to filter out false-positives. Launch these sub-tasks as parallel sub-tasks. In the prompt for these sub-tasks, include everything in the "FALSE POSITIVE FILTERING" instructions.
> 3. Filter out any vulnerabilities where the sub-task reported a confidence less than 8.

### 5. instance: Precision-over-recall prompting for review agents: scope to issues newly added by the change, require >80% confidence of exploitability, and list explicit exclusion classes. (unmeasured)
file: `claudecode/prompts.py`
> 1. MINIMIZE FALSE POSITIVES: Only flag issues where you're >80% confident of actual exploitability
file: `claudecode/prompts.py`
> Focus on HIGH and MEDIUM findings only. Better to miss some theoretical issues than flood the report with false positives. Each finding should be something a security engineer would confidently raise in a PR review.

### 6. instance: Re-running an LLM reviewer over the same code on every commit is expected to raise false positives, so the action caches a per-PR marker and runs once by default. (unmeasured)
file: `action.yml`
>     description: 'Run ClaudeCode on every commit (skips cache check). Warning: This may lead to more false positives on PRs with many commits as the AI analyzes the same code multiple times.'

### 7. instance: An agent that reads untrusted PR content is declared not hardened against prompt injection; the mitigation is a human gate (maintainer approval) before the workflow runs. (unmeasured)
file: `README.md`
> This action is not hardened against prompt injection attacks and should only be used to review trusted PRs.
