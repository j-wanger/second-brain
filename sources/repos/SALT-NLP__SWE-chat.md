---
repo: SALT-NLP__SWE-chat
url: https://github.com/SALT-NLP/SWE-chat
commit: 8465db2a234dffd02be2e118bf3437771963b095
studied: 2026-11-16
files_read: [README.md, swechat.py, analyses_and_figures.ipynb, requirements.txt]
---
Companion code for SWE-chat, a dataset of real coding-agent sessions from open-source developers (v2: 17,819 sessions, 707 repositories) with human vs agent code authorship; the repo holds loading helpers and a notebook that reproduces the paper's descriptive figures.

## Items

### 1. technique: Sessions are labelled by the agent-authored share of committed code: 0% is human-only, 99% or more is vibe coding, anything between is collaborative.
file: `swechat.py`
> VIBE_THRESHOLD = 99
> CODING_MODES = ["Human-only", "Collaborative", "Vibe coding"]
file: `swechat.py`
> def coding_mode(sessions: pd.DataFrame) -> pd.Series:
>     """Label each session Human-only / Collaborative / Vibe coding."""
>     pct = pd.to_numeric(sessions["agent_percentage"], errors="coerce")
>     mode = pd.Series("Collaborative", index=sessions.index, dtype="object")
>     mode[pct == 0] = "Human-only"
>     mode[pct >= VIBE_THRESHOLD] = "Vibe coding"

### 2. finding: In real developer sessions the 14-day rolling share of vibe-coding sessions (agent wrote nearly all committed code) rose from 18.3% in February to 52.6% on September 4.
file: `analyses_and_figures.ipynb`
> The 14-day rolling vibe-coding share rose from a February low of 18.3% to 52.6% on September 4 (Figure 25).
file: `analyses_and_figures.ipynb`
> Sessions              17,819
limits: v2 snapshot, open-source developers on 707 public GitHub repositories; behaviour analyses exclude one machine-generated repository and sessions without conversation rows (17,262 sessions); share depends on the 99% threshold.

### 3. finding: Of 2,028,951 agent tool calls in the wild, shell is the largest category (bash 15.7%, file-shell 12.3%, git/gh 10.5%), then read 14.7%, edit 14.0%, grep 7.7%, sub-agent 5.7%, MCP 1.4%.
file: `analyses_and_figures.ipynb`
> Agent tool calls   2,028,951
file: `analyses_and_figures.ipynb`
> bash             313,837  15.7
file: `analyses_and_figures.ipynb`
> bash:file        245,291  12.3
file: `analyses_and_figures.ipynb`
> git/gh           208,746  10.5
file: `analyses_and_figures.ipynb`
> read             294,394  14.7
file: `analyses_and_figures.ipynb`
> edit             279,413  14.0
file: `analyses_and_figures.ipynb`
> grep             154,160   7.7
file: `analyses_and_figures.ipynb`
> agent            113,675   5.7
file: `analyses_and_figures.ipynb`
> mcp               27,327   1.4
limits: categories come from the repo's own mapping of raw tool names and the first word of shell commands (grep/rg inside bash count as grep); mixture of agent harnesses; v2 snapshot through September 4, 2026.

### 4. technique: Shell tool calls are classified by the first non-comment word of the command into file, build, network, git and grep buckets, so shell use can be compared with dedicated tools.
file: `swechat.py`
> def _first_word(command: str) -> str:
>     for line in str(command).splitlines():
>         line = line.strip()
>         if line and not line.startswith("#"):
file: `swechat.py`
>         if word in ("git", "gh"):
>             return "git/gh"
>         if word in ("grep", "rg"):
>             return "grep"

### 5. finding: 87.5% of real coding-agent sessions score 50 or above on the dataset's session-success rating.
file: `analyses_and_figures.ipynb`
> 87.5% of sessions score 50 or above
limits: how session_success is rated is not stated in this repo; 17,262 sessions after exclusions.
