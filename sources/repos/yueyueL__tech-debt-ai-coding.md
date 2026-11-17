---
repo: yueyueL__tech-debt-ai-coding
url: https://github.com/yueyueL/tech-debt-ai-coding
commit: d8ab42ec45be402808d993a1190956bb3fea15f9
studied: 2026-11-16
files_read: [README.md, data/README.md, collection/README.md, collection/detection/scanner.py, src/filters.py, src/metrics/issue_survival.py, src/analyzers/debt.py, src/config/blocked_rules.py, results/out/aggregate_summary.json]
---
Replication package for an empirical study of technical debt in AI-authored commits on GitHub: it labels commits as written by coding assistants, runs static analysis before and after each commit, and tracks whether introduced issues survive to HEAD.

## Items

### 1. finding: Across 302.6K AI-authored commits in 6,299 repos (five assistants), 484K static-analysis issues were introduced and 22.7% still survive at HEAD, some introduced more than nine months earlier.
file: `README.md`
> We mined 302.6K AI-authored commits from 6,299 GitHub repositories across five
> AI coding assistants (GitHub Copilot, Claude, Cursor, Gemini, Devin), ran static
> analysis before and after each commit, and tracked whether the introduced issues
> still survive in the codebase today.
>
> **Key finding:** 484K issues were introduced; **22.7%** still survive at HEAD,
> including issues introduced more than nine months earlier.
limits: none stated in the repo beyond the setup (issues are static-analyzer findings from Pylint, ESLint, Semgrep; attribution validated on a 100+100 manually labelled sample with Cohen's kappa per data/README.md; the repo ships only two demo repos, full data on Hugging Face)

### 2. technique: Attribute a commit to a coding agent by priority: pushing bot actor login, then commit author name/email patterns, then a Co-authored-by trailer matching a known tool, recording sole-author vs coauthor role.
file: `collection/detection/scanner.py`
> # Priority 1: Actor-based detection (GitHub bot pushed)
file: `collection/detection/scanner.py`
> # Priority 3: Co-author detection (AI is listed as co-author)
> result = detect_ai_from_coauthor(commit_message)
> if result:
> tool_key, method, ai_identifier, ai_id_type = result
> return {
> "tool_key": tool_key,
> "detection_method": method,
> "author_role": "coauthor",  # AI is a co-author, human is primary

### 3. technique: Track whether an agent-introduced issue survives later edits by fingerprinting it as an MD5 of rule id plus whitespace-normalized surrounding lines, so the match tolerates line shifts.
file: `src/metrics/issue_survival.py`
> Create a stable fingerprint for an issue that survives nearby line shifts.
> """
> rule_id = _normalize_rule_id(issue)
> line = _coerce_line(issue.get("line"))
>
> lines = file_content.splitlines()
> start = max(0, line - 4)
> end = min(len(lines), line + 3)

### 4. technique: When judging agent code offline at scale without installing dependencies, drop analyzer rules that fire from missing environment (import-error, no-name-in-module) so they do not inflate debt counts.
file: `src/config/blocked_rules.py`
> # These are frequently false positives in large-scale offline analysis
> # where we do NOT install each repo's dependencies and do not run a full
> # project-aware type checker. Counting them would destroy metric credibility.
> "import-error",        # E0401: module not found (often dependency not installed)
> "no-name-in-module",   # E0611: name not in module (often stub/dependency mismatch)
