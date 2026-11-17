---
repo: winnin__farol
url: https://github.com/winnin/farol
commit: 28a309d5605fb1b6f7d6f8fc407303d31f01d0f7
studied: 2026-11-16
files_read: [README.md, CLAUDE.md, docs/SPEC.md, docs/PROGRESS.md, docs/DECISIONS.md, docs/how-it-works.md, src/report/merge-score.ts, src/report/verdict.ts, src/review/calibration.ts]
---
A CLI and GitHub Action that triages pull requests (largely AI-written and AI-reviewed) for the human approver: static analysis of what a change reaches, a 0-100 merge risk score and a review verdict. Its own spec is the long-running autonomous-agent prompt it was built from.

## Items

### 1. idea: When agents write and review code, human approval is the scarce resource; spend it by the risk of each change, using deterministic analysis to complement probabilistic AI review.
file: `README.md`
> Agents write the code and agents review it. The last call is still a person's: approve the merge or not. That
> approval is the scarce part, and spread evenly over every pull request it turns into a skim, which is how a one-line
> change to a shared hook takes down forty pages.
file: `README.md`
> | **Answers are** | probabilistic: worded differently on every run | deterministic: the same PR gives the same report, and every claim comes with its call chain |
> | **When unsure** | may sound confident anyway | says `unknown` and asks for a careful review |

### 2. technique: Merge risk score combines per-item weights as noisy-OR, 100 x (1 - product of (1 - w)); thresholds 25 and 60 set quick and careful review tiers.
file: `src/report/merge-score.ts`
>   return Math.round(100 * (1 - items.reduce((p, i) => p * (1 - i.weight), 1)))
file: `src/report/verdict.ts`
> export const QUICK_SCORE = 25
> export const CAREFUL_SCORE = 60
file: `docs/how-it-works.md`
> **Merge risk score**, 0–100. Every risky item has a weight *w* in [0, 1], and the score is `100 × (1 − Π(1 − w))`: the
> chance that at least one item breaks something, if they were independent. Adding an item never lowers it, and

### 3. technique: Fail closed: when the analyzer cannot read part of a change it classifies it `unknown`, which forces a careful review rather than a fast track.
file: `src/report/verdict.ts`
>   if (o.classification === 'unknown') careful.push('farol could not read part of the change (unknown): nothing here is guaranteed')
file: `CLAUDE.md`
> - Fail closed: when in doubt, `unknown` or `touches-existing`, never `isolated`. Never swallow exceptions.

### 4. finding: Calibrated against reverts and follow-up fixes on 528 commits in 3 repos, the score's AUC was 0.81, 0.83 and 0.57; fast track had 2 problems in 60 commits (3%) vs a 31–51% base rate; over 662 commits in 4 repos, 2/64 (3%).
file: `docs/DECISIONS.md`
>   - 528 first-parent commits from the past 180 days: python-services (Python, 264), go-service (Go, 106) and frontend-app (TypeScript, 158 readable; older commits used another routes file).
file: `docs/DECISIONS.md`
>     | AUC of the score | 0.81 | 0.83 | 0.57 |
file: `docs/DECISIONS.md`
>   - "Fast track" had 2 problems in 60 commits (3%), against a 31–51% base rate, at every window.
file: `docs/DECISIONS.md`
>   - All 4 repositories (662 commits): fast track 2/64 (3%); careful 57% vs quick 49% at 14 days, dominated by python-services's noisy labels.
file: `docs/DECISIONS.md`
>   - The label is a proxy: a fix may target older code, and a defect may be fixed without a "fix" subject.
>   - History runs have no coverage or lint reports.
>   - The weights stay hand-set; the report is the evidence to tune them.
limits: labels are a proxy (a "fix" commit within 14/7/3-day windows touching the same files, or a revert); history runs had no coverage or lint reports; weights hand-set; python-services base rate is high and Go's signal is weak on 106 commits; the 4-repo combined result is dominated by noisy python-services labels; internal repositories only.

### 5. instance: A spec written as a long-running unsupervised agent prompt: keep PROGRESS.md, CLAUDE.md and a dated DECISIONS.md, pick the conservative option instead of asking, and after three failed attempts record and fall back (unmeasured).
file: `docs/SPEC.md`
> You will work for hours without supervision. So that the result is verifiable when I come back:
file: `docs/SPEC.md`
> 4. When something is ambiguous, choose the most conservative option (the one that never classifies something doubtful as isolated), record it in DECISIONS.md and move on. Do not stop to ask.
file: `docs/SPEC.md`
> 7. If you get stuck on a problem after three different attempts, record it in PROGRESS.md, adopt a conservative fallback (for example, treat the construct as unsupported and classify as unknown) and continue.

### 6. instance: Automated review signal runs in shadow mode: it informs the human approver and never approves or blocks a merge (unmeasured).
file: `docs/how-it-works.md`
> - **Shadow mode:** farol informs. Nothing it produces approves or blocks a PR.
