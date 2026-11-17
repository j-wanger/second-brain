---
repo: Niruthiha__AI-AI-CodeReviews
url: https://github.com/Niruthiha/AI-AI-CodeReviews
commit: f3d01cd621b4e231e25835c59ecbb851c8269f10
studied: 2026-11-16
files_read: [README.md, results/tables.txt, config/signatures.yaml]
---
Replication package for an ESEM 2026 empirical study of GitHub pull requests where an AI coding agent wrote the PR and an AI review bot reviewed it, mined from GHArchive with signature-based agent attribution.

## Items

### 1. technique: Attribute agent-authored work by tiered signatures: the agent's own body trailer (S1), a vendor-controlled bot login (S2), and branch prefix (S3) recorded but never sufficient alone
file: `config/signatures.yaml`
> #   S1 — body trailer / URL the agent itself emits      (definitive)
> #   S2 — bot account login that opens the PR            (strong)
> #   S3 — branch-name prefix only                        (weak; never alone)
file: `config/signatures.yaml`
>         - '(?i)Co-Authored-By:\s*Claude\s*<noreply@anthropic\.com>'

### 2. finding: Of 2,830,284 agent-authored PRs, 248,640 got at least one AI review; same-product review (208,144 PRs) far outnumbers cross-product review (45,269 PRs); Copilot PRs are 95.7% same-product
file: `README.md`
> | unique agent-authored PRs | 2,830,284 |
> | PRs with ≥1 AI review | 248,640 |
> | A×B-cross-product PRs | 45,269 |
> | A×B-cross-product author–reviewer pairs | 47,259 |
> | A×B-same-product PRs | 208,144 |
file: `results/tables.txt`
> Copilot          7,515  166,442   173,957    95.7%
limits: GHArchive public events 2024-01-01 to 2026-04-15; paper reports 248,641 and 208,145 (one-PR tie-break difference); attribution is the authors' own two passes, "an internal consistency check, not external validation"; agents with < 50 attributed PRs excluded from per-agent claims; product, not model or vendor, distinguishes same vs cross.

### 3. finding: CodeRabbit's comment mix differs by authoring agent: refactor suggestions are 35.0% on Claude Code PRs vs 10.5% on Copilot PRs, a 24.5 pp gap; omnibus Cramer's V 0.150
file: `results/tables.txt`
> Claude_Code             42.0     35.0     7.8           10.6       0.3            3.7          0.6   8,757
file: `results/tables.txt`
> Copilot                 49.0     10.5    12.9           18.9       6.1            2.5          0.1   4,260
file: `results/tables.txt`
>   refactor gap Claude_Code - Copilot: 24.5 pp, 95% Wald CI [23.1, 25.9] (N=8757, N=4260)
>   omnibus: N=35,248, Cramer's V=0.150, chi2=3177.5, df=24, p=0.0e+00
limits: authors with >= 200 comments only; labels are CodeRabbit's self-declared comment types from a regex classifier, not a graded severity scale; one reviewer bot only.

### 4. finding: Review bots comment more on their own product's PRs: Copilot 2.35 comments/PR same-product vs 1.49 cross-product, Amazon Q 8.08 vs 4.94; Codex shows no gap (0.89 vs 0.91)
file: `results/tables.txt`
>     reviewer cross_PRs mean_cross self_PRs mean_self        p cliff_delta
>      Copilot    21,022       1.49  166,442      2.35 4.9e-293        0.15
> OpenAI_Codex     5,485       0.91   37,247      0.89  2.0e-03        0.02
file: `results/tables.txt`
>     Amazon_Q       522       4.94      535      8.08  2.2e-14        0.27
limits: reviewers with >= 200 PRs in both groups; effect sizes small (Cliff's delta 0.02 to 0.27); observational, PRs are not matched between groups; tables.txt is from the original build, which differs by one PR in some cells.

### 5. finding: Cross-product AI reviews arrive faster than same-product ones: median 1.166667 vs 4.716667 minutes from PR open to first review
file: `results/tables.txt`
>  same_vendor     n  p25_min  median_min   p75_min
>        False 37420 0.400000    1.166667  4.433333
>         True 66500 2.366667    4.716667 38.183333
limits: aggregated over reviewer bots, which differ widely in latency (median 0.5 min for Gemini Code Assist to 17.68 for Copilot), so the gap mixes bot identity with same/cross status; no confound control stated.
