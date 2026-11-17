---
repo: cynthia247__MSR-Mining-2026
url: https://github.com/cynthia247/MSR-Mining-2026
commit: ea7399926ef81f70ad55ff836101375c8871fa54
studied: 2026-11-16
files_read: [README.md, Scripts/SonarAnalysis.ipynb, Scripts/result-analysis.ipynb, dataset/python_fix_prs.csv]
---
Replication package for an MSR 2026 Mining Challenge study that runs SonarQube static analysis over merged bug-fix pull requests authored by AI coding agents (AIDev dataset: Codex, Copilot, Devin, Cursor, Claude Code) in Python repositories, and compares issue incidence, severity, density and technical debt by agent.

## Items

### 1. technique: Judge agent PRs only on the code they add: scan base SHA then merge SHA into one SonarQube project with New Code period PREVIOUS_VERSION, then fetch only issues since the leak period. Scanner call sets no projectVersion, so the split is unverified.
file: `Scripts/SonarAnalysis.ipynb`
>     "    # Configure New Code period to use previous version\n",
>     "    # This ensures metrics compare the two analyses\n",
file: `Scripts/SonarAnalysis.ipynb`
>     "        \"/api/new_code_periods/set\",\n",
>     "        {\n",
>     "            \"project\": PROJECT_KEY,\n",
>     "            \"type\": \"PREVIOUS_VERSION\"\n",
file: `Scripts/SonarAnalysis.ipynb`
>     "        run(f\"git fetch origin {base_sha} && git checkout -b base_{pr_number} {base_sha}\", cwd=repo_path)\n",
file: `Scripts/SonarAnalysis.ipynb`
>     "        run(f\"git fetch origin {merged_sha} && git checkout -b merged_{pr_number} {merged_sha}\", cwd=repo_path)\n",
file: `Scripts/SonarAnalysis.ipynb`
>     "                \"sinceLeakPeriod\": \"true\",\n",

### 2. finding: Of 1210 merged agent fix PRs in Python repos (206 repos), 181 introduced SonarQube issues: 1107 issues, 48 BUG and 1059 CODE_SMELL. Share of PRs with issues ranged from 53.33% (Claude_Code, 15 PRs) to 13.17% (OpenAI_Codex, 949 PRs).
file: `Scripts/SonarAnalysis.ipynb`
>       "1210\n",
>       "number of repos: 206\n"
file: `Scripts/SonarAnalysis.ipynb`
>       "Loaded 1210 PR results from '4.All_PR_Sonar_Results.json'\n",
file: `Scripts/SonarAnalysis.ipynb`
>       "Number of PRs with issues > 0:  181\n",
>       "Total issues across all pull requests: 1107\n",
>       "Total BUG issues: 48\n",
>       "Total CODE_SMELL issues: 1059\n"
file: `Scripts/result-analysis.ipynb`
>       " Claude_Code         15                8                   7              53.33            69  4.60     1.0     9.56    0   35 0.0 2.5  2.5         3\n",
>       "     Copilot        106               22                  84              20.75           235  2.22     0.0    10.14    0   94 0.0 0.0  0.0        22\n",
>       "      Cursor         40                9                  31              22.50           331  8.28     0.0    38.19    0  233 0.0 0.0  0.0         9\n",
>       "       Devin        100               26                  74              26.00            99  0.99     0.0     2.77    0   22 0.0 1.0  1.0        12\n",
>       "OpenAI_Codex        949              125                 824              13.17           456  0.48     0.0     2.58    0   30 0.0 0.0  0.0       125\n",
limits: none stated; one SonarQube run per PR, merged fix-type PRs from AIDev only, per-agent samples are very unequal (15 to 949 PRs).

### 3. finding: Normalized for PR size, issue density (issues per KLOC, 189 PRs with issues) did not differ by agent (Kruskal-Wallis H 3.0450, p-value 5.5032e-01), while technical debt did (H 38.4903, p-value 8.8769e-08).
file: `Scripts/result-analysis.ipynb`
>       "  Total PRs analyzed: 189\n",
file: `Scripts/result-analysis.ipynb`
>       "H-statistic: 3.0450\n",
>       "p-value: 5.5032e-01\n",
>       "\n",
>       "✗ No significant difference detected (p ≥ 0.05)\n",
file: `Scripts/result-analysis.ipynb`
>       "H-statistic: 38.4903\n",
>       "p-value: 8.8769e-08\n",
limits: none stated; the density test covers only PRs that had at least one issue (189 of 1210); debt is SonarQube's remediation-effort estimate.
