---
repo: cn-eveer__Agentic-PRs-Analysis
url: https://github.com/cn-eveer/Agentic-PRs-Analysis
commit: c6354fcfd5cd0156222e1fd1eb0d30887769da88
studied: 2026-11-16
files_read: [README.md, code_book.md, index.html, script/table2_table3.py, "data/csv/MSR Mining Challenge 2026 Data - Manual Annotations - Reject Summary.csv", "data/csv/MSR Mining Challenge 2026 Data - Manual Annotations - Approved Summary.csv"]
---
Replication package (data, codebook, scripts, poster) for an MSR 2026 Mining Challenge study that manually codes why pull requests opened by coding agents (Codex, Devin, Copilot, Cursor, Claude Code) were rejected or merged.

## Items

### 1. finding: Of 353 manually coded rejected agentic PRs, only 35.7% (126) were agentic failures; 31.2% (110) had non-agentic workflow causes and 33.1% (117) had no recoverable reason.
file: `index.html`
> sub:"Only about one-third of rejected PRs reflect observable technical failures."
file: `index.html`
> e(Leg,{items:[{l:"Agentic failure",c:C.AF,v:"35.7%"},{l:"Non-agentic cause",c:C.NonAF,v:"31.2%"},{l:"Unknown reason",c:C.Unk,v:"33.1%"}]}),
file: `data/csv/MSR Mining Challenge 2026 Data - Manual Annotations - Reject Summary.csv`
> Devin,37,69,47,153
> OpenAI_Codex,54,19,40,113
> Grand Total,126,110,117,353
file: `index.html`
> {v:"11,048",l:"Closed PRs",c:C.navy},{v:"9,799",l:"Human-reviewed",c:C.sage},
> {v:"717",l:"Manually coded",c:C.wine},
limits: stratified sample of 717 from 9,799 human-reviewed closed PRs in repos with at least 500 stars (AIDev dataset); two coders per PR, Cohen's kappa about 0.90 stated on the poster; per-agent cells are small (Claude Code 8 rejected); one third of rejections are Unknown, so the agentic-failure share is a lower bound of observable failures; results come from a poster and annotation tables, not a full paper in the repo.

### 2. finding: Of 364 merged agentic PRs, 79.1% (288) merged with no feedback loop; only 15.4% showed human involvement (28 agent-revised after review, 28 with human commits); Codex 165 of 167 merged without iteration.
file: `index.html`
> sub:"Most merged PRs are autonomous; only 15.4% show clear human involvement."
file: `index.html`
> e(Leg,{items:[{l:"Feedback loop",c:C.FL,v:"7.7%"},{l:"Human commits",c:C.HI,v:"7.7%"},{l:"No feedback loop",c:C.NoFL,v:"79.1%"},{l:"Unknown",c:C.UnkM,v:"5.5%"}]}),
file: `data/csv/MSR Mining Challenge 2026 Data - Manual Annotations - Approved Summary.csv`
> OpenAI_Codex,0,1,165,1,167
> Grand Total,28,28,288,20,364
limits: same stratified sample and coding procedure as the rejected set; "Unknown" (5.5%) includes PRs whose comments came from bots rather than humans; per-agent differences may reflect repository workflow norms rather than agent capability, as the authors note ("Agent differences align with repository practices such as CI gating and iterative review norms").

### 3. idea: Merge or rejection rate is an unreliable measure of a coding agent's quality; judging it needs the review comments, CI signals, commit history and authorship changes around the outcome.
file: `index.html`
> "PR outcomes alone are unreliable indicators of agent performance."
file: `index.html`
> "Evaluation should incorporate review comments, CI signals, commit history, and authorship changes."
file: `index.html`
> {n:"C3",t:"Shows that outcome metrics conflate capability with workflow."}

### 4. instance: Outcome labelling keeps an explicit Unknown category, also used when coders cannot reach consensus, so missing evidence is not counted as agent failure (unmeasured).
file: `README.md`
> * Unknown cases are treated as a separate category to avoid conflating missing evidence with confirmed failure.
file: `code_book.md`
> - If consensus cannot be reached, the PR is labeled as `Unknown`.
