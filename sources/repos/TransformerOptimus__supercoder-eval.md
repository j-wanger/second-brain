---
repo: TransformerOptimus__supercoder-eval
url: https://github.com/TransformerOptimus/supercoder-eval
commit: 1127e1b29cafc810dffc6d46ceabc068003df75d
studied: 2026-11-16
files_read: [README.md, scoring/README.md, scoring/leak_audit.py, scoring/localization.py, paper/sections/00_abstract.tex, paper/sections/04_experimental_design.tex, paper/sections/05_integrity.tex, paper/sections/06_results.tex, paper/sections/08_appendices.tex, paper/tables/tab-ablation.tex]
---
Released metrics, scoring code and paper for a study of whether a persistent structural code index (call graph plus embeddings) in a coding-agent harness changes resolve rate, localization and cost, with the model (Claude Opus 4.7) held fixed and the index ablated within the same harness.

## Items

### 1. finding: Within-harness ablation of a structural code index: resolve 50.4% vs 41.9% (+7.9 pp paired, n = 80, p = 0.003), localization acc@5 84.5% vs 44.3% (+39.6 pp, p < 0.0001), turns 28.3 vs 36.2, per-cell cost null (p = 0.73), $/solved $2.30 vs $2.84.
file: `paper/tables/tab-ablation.tex`
> Resolve \%                          & 50.4           & 41.9   & $\mathbf{+7.9}$\,\textbf{pp}   & $\mathbf{0.003}$    \\
> Loc acc@5 (View B)                  & \textbf{84.5}  & 44.3   & $\mathbf{+39.6}$\,\textbf{pp}  & $\mathbf{<0.0001}$  \\
> Recall@5                            & \textbf{0.611} & 0.330  & $\mathbf{+0.281}$              & $\mathbf{<0.0001}$  \\
> Turns (mean)                        & 28.3           & 36.2   & $-8.3$                         & $\mathbf{<0.0001}$  \\
> Tokens, k (mean)                    & 10.1           & 11.1   & $-1.6$                         & $0.027$             \\
> $\$$/cell (mean)                    & \$1.15         & \$1.19 & $-\$0.118$                     & $0.73$ (null)       \\
> $\$$/solved                         & \$2.30         & \$2.84 & $-\$0.54$                      & n/a                 \\
file: `README.md`
> - **Resolve ON vs. OFF:** **Δ = +7.9 pp paired, n = 80, p = 0.003**;
>   statistically separated. Direction is consistent across all three seeds.
limits: one model (Claude Opus 4.7), three seeds, 91 instances, paired n = 80; Go/Java/Python only (no JS/TS); localization is View B (engine result paths excluded) and the README says resolve-level paired tests "at these sizes have limited power"; agent traces and the harness are not released, so localization and resolve cannot be recomputed from scratch.

### 2. finding: Against an agentic-grep harness (OpenCode, no index) the indexed harness was +6.0 pp on resolve (n = 78, p = 0.087, marginal) and 84.5 vs 75.3 on acc@5 (p = 0.080).
file: `README.md`
> - **Resolve ON vs. OpenCode:** **Δ = +6.0 pp paired, n = 78, p = 0.087**;
>   directionally in SC-ON's favor across seeds but marginal at conventional significance.
file: `README.md`
> The ON-vs-OpenCode localization comparison: under View B SC-ON edges OpenCode
> (84.5 vs. 75.3, paired Wilcoxon $p = 0.080$). The clean, view-robust comparison for
> the index is the within-harness **ON-vs-OFF ablation**.
limits: paired n = 78; not statistically separated at conventional levels; cross-harness, so harness differences beyond the index are confounded (the authors call the ON-vs-OFF ablation the clean comparison); three seeds, one model.

### 3. finding: The index's localization gain is largest when the fix spans 3+ files (acc@5 91.3% ON vs 44.9% OFF); resolve is directionally higher in every file-count bucket.
file: `paper/sections/06_results.tex`
> arms split by gold-file count. The index's largest gains sit in the 3+\,file bucket
> (91.3\% ON vs.\ 44.9\% OFF), consistent with the call-graph intuition: when the change
> spans files, a structural ranking pays off more than agentic grep over the working copy.
> Per-bucket resolve is directionally positive for SC-ON in every file-count bucket
> (1-file 52.7\% vs.\ 41.3\%, 2-file 55.6\% vs.\ 51.0\%, 3+-file 42.0\% vs.\ 36.2\%).
limits: stratified subsets of 91 instances; no significance test stated for per-bucket resolve ("directionally positive").

### 4. idea: When scoring an agent's localization, a retrieval tool's result list is a pointer, not the agent arriving at a file; count only files the agent itself targeted, and report both views.
file: `README.md`
> The localization metric ranks the files each harness *surfaced* against the gold files. SuperCoder's
> context engine (`codebase_search` / `codebase_graph`) returns a **ranked candidate list**; that is
> the engine handing the model a pointer, not the agent itself reaching a file. So there are two
> defensible metrics, and we report **both**:
file: `scoring/localization.py`
>   - View B — "what the agent TARGETED" (CANONICAL): engine RESULT paths EXCLUDED (their NL
>     query ARGUMENTS are kept). Unsuffixed keys (acc@5, recall@5, first_gold_rank, ...) —

### 5. instance: Benchmark contamination control described in the paper (harness not released): strip the gold-fix commit and descendants, run git gc --prune=now so git show cannot recover objects, verify the object set, and abort the cell before the agent runs if anything remains (unmeasured).
file: `paper/sections/05_integrity.tex`
> sandbox whose repo has the gold-fix commit and its descendants stripped. Refs deletion
> alone is not sufficient: \texttt{git show <hash>} still recovers any object reachable in
> the object database, so the hardened path runs \texttt{git gc --prune=now} to physically
> remove the dropped objects. A post-scrub object-set check then verifies that no
> future-commit objects remain reachable; if any do, the cell is marked
> \texttt{scrub=DIRTY} and aborted before the agent runs. Only \texttt{scrub=CLEAN} cells

### 6. technique: Post-hoc leak audit over agent traces flags web fetches, network commands in bash, and git-history spelunking (log --all/--reflog, fsck, show <hash>), and exits non-zero so it can gate a run wave; flagged cells are excluded outcome-blind.
file: `scoring/leak_audit.py`
> _BASH_NET = re.compile(r"\b(curl|wget|git\s+(fetch|pull|clone|remote\s+add))\b", re.I)
> _GIT_HIST = re.compile(r"git\s+log\s+[^|;&\n]*(--all|--reflog)|git\s+fsck|lost-found"
>                        r"|git\s+show\s+[0-9a-f]{7,40}\b|packed-refs|\.git/refs", re.I)
file: `scoring/leak_audit.py`
> Exit code 1 if any cell is flagged (wave-gate friendly).
file: `README.md`
> reviewer pass: re-ran `leak_audit.py` over the archived traces and excluded 5 additional
> `git_history_leak` cells outcome-blind.

### 7. finding: A harness that rebuilds its full prompt every turn defeats prefix caching: Aider's cache-reads-per-write was about 0.01 against 19-25 for tool-using loops, an effective ~10x cost overhead.
file: `paper/sections/08_appendices.tex`
>   \caption{Pilot configurations on the 50-instance pilot slice. Aider was dropped because
>   measured cache-reads-per-write came in at roughly $0.01$ against $19$--$25$ for the
>   tool-using loops in the main study, an effective ${\sim}10\times$ cost overhead that is
>   structural to its prompt-assembly path. Kimi was infrastructure-confounded (a deterministic
file: `paper/sections/04_experimental_design.tex`
> into the main study. \textbf{Aider} was dropped because it rebuilds the full prompt
> (repo-map plus file contents) on every turn, which defeats stable-prefix prompt
> caching --- a property structural to Aider's prompt-assembly path rather than a
limits: 50-instance pilot slice; the pilot is marked deprecated and caveated in the README ("do not merge it with the main study").
