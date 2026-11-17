---
repo: aavetis__PRarena
url: https://github.com/aavetis/PRarena
commit: 06d2ec12607c91cc86b658d3c37c32ed857e1537
studied: 2026-11-16
files_read: [README.md, AGENTS.md, .github/copilot-instructions.md, collect_data.py, generate_chart.py, scripts/reconcile_codegen_merged.py, data.csv]
---
An auto-updated leaderboard that counts pull requests opened by cloud coding agents on public GitHub (via the GitHub search API) and reports what share of each agent's ready PRs got merged.

## Items

### 1. finding: Merge rate of ready (non-draft) agent PRs on public GitHub: Copilot 95.94%, Codex 90.63%, Cursor 98.39%, Devin 64.66%, Codegen 62.19%, Jules 83.41%.
file: `README.md`
> | Project | Ready PRs | Merged PRs | Success Rate |
> | ------- | --------- | ---------- | ------------ |
> | Copilot | 1,653,879 | 1,586,750 | 95.94% |
> | Codex | 8,655,100 | 7,843,760 | 90.63% |
> | Cursor | 1,415,924 | 1,393,142 | 98.39% |
> | Devin | 329,906 | 213,322 | 64.66% |
> | Codegen | 6,424 | 3,995 | 62.19% |
> | Jules | 247,670 | 206,585 | 83.41% |
file: `README.md`
> The statistics below focus on **Ready PRs only** to fairly compare agents across different workflows, measuring each agent's ability to produce mergeable code regardless of whether they iterate publicly (with drafts) or privately.
limits: a single auto-updated snapshot of public GitHub search counts; agents identified only by branch prefix or bot author; the authors' fairness note is that draft-first agents (Copilot, Codegen) and private-iteration agents (Codex) differ in workflow, so only ready PRs are compared.

### 2. technique: Agent PR outcomes are measured from public telemetry: GitHub search queries attribute PRs by branch prefix (copilot/, codex/) or bot author, and success rate is merged divided by non-draft PRs.
file: `collect_data.py`
>    "is:pr+head:codex/": "codex_total",
>    "is:pr+head:codex/+is:merged": "codex_merged",
>    "is:pr+head:codex/+-is:draft": "codex_nondraft",
file: `generate_chart.py`
>         ready_rate = (merged / nondraft * 100) if nondraft > 0 else 0

### 3. instance: An AGENTS.md onboarding checklist written as the "single source of truth" after a skipped step caused regressions, listing every hard-coded place a coding agent must touch (unmeasured).
file: `AGENTS.md`
> Follow every step below when we start tracking a new coding agent. Skipping items here is what caused the Jules onboarding fixes—treat this as the single source of truth.
