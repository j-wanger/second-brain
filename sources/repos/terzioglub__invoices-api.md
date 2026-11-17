---
repo: terzioglub__invoices-api
url: https://github.com/terzioglub/invoices-api
commit: ddddf23add09d14b89093a65aca916332a4bbf70
studied: 2026-11-16
files_read: [README.md, .github/workflows/epho-code-review.yml, .github/epho-review/request.jq, .github/epho-review/system-prompt.md, .github/epho-review/follow-up.md, experiment/scenarios.json, experiment/prs.csv, experiment/scripts/run-all.sh, experiment/scripts/open-pr.sh, experiment/scripts/collect.sh, experiment/results/search-t1-exp-a.json, experiment/results/search-t1-exp-b.json, experiment/results/search-t1-exp-c.json, experiment/results/unique-email-t1-exp-c.json, experiment/results/finish-cents-t1-exp-c.json]
---
A small demo invoices API used as a controlled experiment on an AI pull-request reviewer: three reviewer arms that differ only in context (prompt only; plus frontend repo and read-only DB access; plus four team "skill" notes) reviewed four PRs with planted problems, 3 trials each.

## Items

### 1. finding: Giving the reviewer the frontend repo and read-only DB access turned data guesses into counted facts (e.g. "37 duplicate groups") and caught the frontend `$NaN` break 3/3 vs 0/3 for prompt only; logic bugs were caught 3/3 by all arms.
file: `README.md`
> | Overdue | Paid, void and draft invoices get reminders | **3/3**, no numbers | **3/3**, with real counts | **3/3**, with real counts |
> | Unique email | The migration fails on existing duplicates | **3/3**, but only as a guess | **3/3**, "37 groups" as fact, P1 | **3/3**, as fact, **P0** |
> | Unique email | The frontend crashes on the new 409 error (not planted) | 0/3 | 0/3 | **3/3** |
> | Cents | The backfill sets 20 paid invoices to $0 | **3/3**, no count | **3/3**, finds the 20 | **3/3**, finds the 20 |
> | Cents | The frontend shows `$NaN` | 0/3 | **3/3** | **3/3** |
> | Cents | Skips a step of the rollout plan | 0/3 | 0/3 | **3/3** |
file: `README.md`
> **Held the same for every run:** the OpenCode harness, the model `opencode/gpt-6.1-sol`, the prompt, and the day (2026-10-08).
limits: 3 runs per cell ("shows a clear difference, not an exact rate"); one model (opencode/gpt-6.1-sol), one app; the same people wrote the test PRs and the skills; 4 test PRs, 36 reviews.

### 2. finding: Adding 4 short team-knowledge skill files caught problems only insiders know: the skipped rollout phase (3/3 vs 0/3 with access alone), the unplanted frontend 409 crash (3/3 vs 0/3), and raised the duplicate-email migration from P1 to P0.
file: `README.md`
> | **Prompt + access + team skills** | The above, plus 4 short skill files about this team | [`exp-c`](../../tree/exp-c) |
file: `README.md`
> - **Team skills** (short notes on how this team works) catch problems that only people on the team know about, like the rollout plan. They also set the right severity.
file: `README.md`
> | Unique email | The frontend crashes on the new 409 error (not planted) | 0/3 | 0/3 | **3/3** |
file: `README.md`
> | Cents | Skips a step of the rollout plan | 0/3 | 0/3 | **3/3** |
limits: 3 runs per cell; "We wrote both sides. The same people wrote the test PRs and the skills" (authors state the skills never name the planted problems, but invite readers to judge); one model, one app.

### 3. finding: More context did not add noise: on the clean PR every arm in every run left the same single small note; median review time was about 3 minutes (1.8 to 4.9).
file: `README.md`
> - **More context did not add noise.** On the clean PR, every reviewer left the same single note.
file: `README.md`
> | Search | No problem (noise check) | 1 small note | 1 small note | 1 small note |
file: `README.md`
> **Speed:** the median review took about 3 minutes (from 1.8 to 4.9 minutes).
limits: one clean PR, 3 runs per arm; one model, one small app.

### 4. finding: Eval leakage: a first full run (PRs #2 to #37) was discarded because the prompt-only reviewer read the planted problems from the fake-data script left in the repo; a PR description that stated the problem also had to be rewritten and re-run.
file: `README.md`
> - **Run 1 (PRs #2 to #37).** The script that made the fake data was in the repo. The prompt-only reviewer read the planted problems from it. We removed the script and ran everything again.
> - **The first unique email run.** The PR description said the duplicates already existed. We closed those PRs and re-ran them with a neutral description (#74 to #82).
>
> The rule we learned: the PR text and the repo must never state the planted problem.
limits: none stated

### 5. idea: When evaluating an agent on planted defects, anything the agent can read (repo files, task text, fixture generators) must not reveal the answer, or the eval measures retrieval of the answer key rather than detection.
file: `README.md`
> We threw out two runs because the reviewer could see the answer:

### 6. technique: The reviewer's prompt and skills are read from the PR's base-branch checkout, so a PR cannot rewrite its own reviewer's instructions; skill files are bundled into the request and the agent loads those whose description fits.
file: `.github/workflows/epho-code-review.yml`
>      - uses: actions/checkout@11d5960a326750d5838078e36cf38b85af677262 # v4
>         with:
>           ref: ${{ github.event.pull_request.base.sha }}
file: `.github/workflows/epho-code-review.yml`
>           for f in .github/epho-review/skills/*.md; do
>             jq -n --arg name "$(basename "$f" .md)" --rawfile content "$f" '{name: $name, content: $content}'
>           done | jq -s . > "$CTX/skills.json"
file: `.github/epho-review/system-prompt.md`
> 2. Read the list of skills in your instructions. Load each skill whose description fits this change and follow it completely. A PR often needs several.

### 7. technique: Per-PR agent conversation persists across pushes: the chat id is stored in the CI cache, later pushes send a follow-up prompt that reviews only the new diff and resolves the agent's own fixed threads, falling back to a fresh chat if continuation fails.
file: `.github/workflows/epho-code-review.yml`
>           if [ "$STATUS" != "completed" ]; then
>             if [ -n "$PREVIOUS_CHAT" ]; then
>               echo "::warning::Could not continue chat $PREVIOUS_CHAT; starting a new one."
>             fi
>             run_turn ""
>           fi
file: `.github/epho-review/follow-up.md`
> Only resolve your own threads, and only when the code fixes them. Post comments only for problems that are new. If there's nothing new, skip the review; don't post an empty one.
file: `.github/epho-review/system-prompt.md`
> These are set in the environment and refreshed on every message. Read them from the environment each time; don't reuse values from earlier messages.

### 8. instance: Review prompt demands evidence before a claim and bounds side effects: comment-only, read-only database tools, security issues only when input, path and harm can be shown, no repeat of earlier threads. (unmeasured)
file: `.github/epho-review/system-prompt.md`
> Review one GitHub pull request and post what you find as a single review. You only comment. Never approve, never request changes and never push code.
file: `.github/epho-review/system-prompt.md`
> Report a problem only when you can show it: name the input, the path through the code and the harm. Don't report theoretical risks or general best practices.
file: `.github/epho-review/system-prompt.md`
> - Read the code before you claim something. Don't guess.
