---
repo: AlexITC__portfolio
url: https://github.com/AlexITC/portfolio
commit: 4dcca19f2515f56b61e059b726d72816abd94ff3
studied: 2026-11-16
files_read: [README.md, src/content/blog/2026-11-02-trading-speed-for-correctness-with-claude.md, src/content/blog/2026-10-16-opensourcing-my-expense-tracker.md, src/content/blog/2026-10-23-from-27-minutes-to-4-cutting-ci-build-time-by-85-percent.md, src/pages/llms.txt.ts, src/components/AskAI.astro]
---
A personal Astro portfolio and blog; its relevant content is a post on "reviewer-gates" (blocking per-concern reviewer agents for coding-agent output, implemented in the author's expense-tracker repo) and an llms.txt resume endpoint.

## Items

### 1. idea: Rules in CLAUDE.md or skills are suggestions an agent can ignore; enforce them as blocking review gates that stop the agent from marking work done until they pass
file: `src/content/blog/2026-11-02-trading-speed-for-correctness-with-claude.md`
> The usual move is to write these rules into `CLAUDE.md` or a skill. It isn't enough; those are suggestions the model is free to ignore, not gates.
>
> So I stopped repeating myself and found a way to enforce the rules instead. I call these "reviewer-gates": strict checks that block the agent from marking work as complete until they pass. When I catch a new offending pattern, I don't argue with the agent. I add a rule, and it never gets through again.

### 2. idea: A dedicated reviewer agent per area beats self-review by the coding agent: fresh context, adversarial stance, no incentive to defend its own code
file: `src/content/blog/2026-11-02-trading-speed-for-correctness-with-claude.md`
> Each reviewer runs as its own agent. A dedicated reviewer with a single job beats asking the developer agent to review its own work. It brings fresh context, an adversarial stance, and no incentive to defend code it just wrote.

### 3. finding: Reviewer-gated agent PRs take 30 to 120 minutes each; the author reports 50+ PRs built this way with satisfying results, and pays the latency by running features concurrently
file: `src/content/blog/2026-11-02-trading-speed-for-correctness-with-claude.md`
> By now I have 50+ PRs built this way where I'm very satisfied with the result.
file: `src/content/blog/2026-11-02-trading-speed-for-correctness-with-claude.md`
> Every PR now takes 30 to 120 minutes. That annoyed me at first, until I changed how I work around it:
>
> - I dispatch several features concurrently instead of babysitting one.
file: `src/content/blog/2026-11-02-trading-speed-for-correctness-with-claude.md`
> It’s a real trade, so it’s worth being honest about when it pays off. Reviewer-gates earn their cost on a long-lived codebase where you keep re-asserting the same opinions. For a throwaway prototype or a small bugfix, I skip them (the overhead isn’t worth it).
limits: one author's self-report on one personal codebase; "very satisfied" is a subjective judgment, no comparison against ungated runs; the author says he skips gates for prototypes and small bugfixes.

### 4. instance: Reviewer rules are mined from human PR review comments, with raw API JSON kept on disk and only reduced slices read into context, and a stop if fewer than ~20 reviewed PRs exist (unmeasured)
file: `src/content/blog/2026-11-02-trading-speed-for-correctness-with-claude.md`
> Work in a scratch directory and follow one rule throughout: **do the I/O in shell, keep
> the raw JSON out of your context.** Write every API response to a file and read back
> only reduced, comment-level slices. If a raw PR payload would land in your context,
> you've done it wrong.
file: `src/content/blog/2026-11-02-trading-speed-for-correctness-with-claude.md`
> If fewer than ~20 PRs clear that bar, **stop**: this repo doesn't have enough review
> history to mine conventions from, and reviewers are better written by hand. Report the
> number and don't fabricate rules from a handful of comments.
file: `src/content/blog/2026-11-02-trading-speed-for-correctness-with-claude.md`
> Not: <the legitimate cases a reviewer must NOT flag — derive these from reviewers'
> own "this is fine because…" replies, so the rule doesn't fire on false positives.>

### 5. technique: The site generates an /llms.txt endpoint that flattens bio, experience and projects into one LLM-readable markdown file, and a button pre-fills a chat prompt pointing a model at it
file: `src/pages/llms.txt.ts`
> export const GET: APIRoute = async () => {
file: `src/components/AskAI.astro`
>   "Read https://alexitc.com/llms.txt, the LLM-friendly resume of a software engineer. Ask me to paste the job description I'm hiring for, then tell me where he's a strong match, where he's thin, and what's worth digging into. If I don't have one, instead give me one line each on how he maps to Senior, Staff or Principal, Tech Lead, and Head of Engineering, and name the biggest stretch. Cite specific projects. If something isn't evidenced in the file, say so plainly instead of guessing. Keep it short."
