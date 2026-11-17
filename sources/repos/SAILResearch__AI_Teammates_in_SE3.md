---
repo: SAILResearch__AI_Teammates_in_SE3
url: https://github.com/SAILResearch/AI_Teammates_in_SE3
commit: 1ea6cd4f07a12bb7a2d2b59a7ebcfa34c329cd57
studied: 2026-11-16
files_read: [README.md, analysis/classify_pr.py, analysis/productivity.ipynb]
---
Example notebooks and replication material for AIDev, a dataset of pull requests authored by autonomous coding agents (Codex, Copilot, Claude Code, Cursor, Jules, Devin) on GitHub, with merge-rate and turnaround analyses.

## Items

### 1. finding: On AIDev v5 AIDev-pop (repos >100 stars), 361296 agent PRs merged at 68.30% overall; OpenAI Codex 75.22% (62731 PRs), Claude Code 71.75%, Copilot 60.59%, Cursor 57.91%, Devin 58.76%
file: `analysis/productivity.ipynb`
> "                 prs  pct_merged  pct_closed  pct_open  median_h_merge  \\\n",
> "agent                                                                    \n",
> "OpenAI Codex   62731       75.22       18.87      5.92            0.07   \n",
> "Copilot        98384       60.59       31.63      7.78            2.36   \n",
> "Claude Code   172597       71.75       19.26      8.99            0.98   \n",
> "Cursor         12908       57.91       32.62      9.47            1.24   \n",
> "Google Jules    3457       59.99       33.61      6.39            0.87   \n",
> "Devin          11219       58.76       36.17      5.07            1.60   \n",
> "Total         361296       68.30       23.70      8.00            0.88   \n",
file: `analysis/productivity.ipynb`
> "SCOPE = \"pop\"   # \"pop\" = AIDev-pop (repositories with > 100 stars, 362 MB)\n",
limits: observational merge rates, not task-matched across agents; notebook output for the AIDev v5 AIDev-pop subset (repos with more than 100 stars); merged share is not a correctness measure; paper numbers refer to the v3 snapshot, not this release.

### 2. finding: Agent PRs are merged fast but rejected slowly: median hours to merge 0.07 (Codex) to 2.36 (Copilot), while median hours to close unmerged PRs reach 91.70 for Devin and 33.87 for Jules
file: `analysis/productivity.ipynb`
> "              median_h_close  \n",
> "agent                                                                    \n",
> "OpenAI Codex            6.71  \n",
> "Copilot                 4.14  \n",
> "Claude Code            15.76  \n",
> "Cursor                 16.21  \n",
> "Google Jules           33.87  \n",
> "Devin                  91.70  \n",
file: `analysis/productivity.ipynb`
> "OpenAI Codex   62731       75.22       18.87      5.92            0.07   \n",
> "Copilot        98384       60.59       31.63      7.78            2.36   \n",
limits: AIDev v5 AIDev-pop subset; turnaround measured from PR creation to merge or close; differences vs the Codex baseline tested with Mann-Whitney U and Cliff's delta (closed-PR effect sizes negligible to small); observational.

### 3. technique: Cheap-first LLM labeling: regex matches Conventional-Commit prefixes in PR titles (confidence 10); only unmatched PRs go to gpt-4.1-mini with a strict JSON schema, body truncated to 10000 tokens, checkpointed every 50
file: `analysis/classify_pr.py`
> MODEL = "gpt-4.1-mini"  # Ensure this model supports response_format in your tier
file: `analysis/classify_pr.py`
> df["confidence"] = df["type"].apply(lambda x: 10 if pd.notnull(x) else None)
>
> title_labeled = df[df["type"].notnull()]
> llm_needed = df[df["type"].isnull()]
file: `analysis/classify_pr.py`
> # Truncate body to prevent context window overflow (conservatively 10k tokens)
> safe_body = truncate_to_tokens(body or "", 10000)
file: `analysis/classify_pr.py`
> # Checkpoint every 50
> if len(buffer) >= 50:
