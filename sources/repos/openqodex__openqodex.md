---
repo: openqodex__openqodex
url: https://github.com/openqodex/openqodex
commit: 9227da68eba65fa52c1efe71b0acc2818324b7e7
studied: 2026-11-16
files_read: [README.md, AGENTS.md, docs/benchmark-results.md, docs/benchmark.md, packages/review/src/evidence-check.ts, packages/review/src/agents/claude.ts, packages/review/src/agents/codex.ts, benchmark/loop/decide.mjs]
---
OpenQodex: an open-source pre-push code reviewer for coding agents. It runs scanners, then spawns separate locked-down Claude Code or Codex reviewer sessions (finders, then verifiers) over the change, and it ships a benchmark with a statistical acceptance rule for changes to the reviewer.

## Items

### 1. technique: Finder candidates must quote code as evidence; a script rejects any quote not found within two lines of the cited line (or in the removed diff lines), and checks every hunk was examined
file: `packages/review/src/evidence-check.ts`
> const matches = normal(lines.slice(Math.max(0, c.line_number - 3), c.line_number + 2).join(" ")).includes(quote);
>   return matches ? null : `evidence ${at}: the quote is not within two lines of the cited line`;
file: `packages/review/src/evidence-check.ts`
> if (!answer.examined.includes(h.id)) errors.push(`hunk ${h.id} of ${h.path} was not examined`);
file: `README.md`
> Finder sessions read each part of the change, with the code that calls it, and propose candidates with a quoted line as evidence. A script checks every quote against the code. Verifier sessions then judge each candidate and each scanner finding against the code, and must confirm or refute every one with a reason.

### 2. idea: The agent that wrote a change should not be the one that reviews it; self-review is only a labelled fallback
file: `README.md`
> Then OpenQodex starts reviewers: separate Claude Code or Codex processes on your own login. By default, the agent that wrote the code does not review it.
file: `README.md`
> It also names a fallback command, `review --agent`. In that fallback, your coding agent reviews its own change.

### 3. technique: Reviewer sessions are launched with read/search tools only, no settings, CLAUDE.md, hooks, MCP servers or session persistence, and an allowlisted environment so developer tokens never reach the agent
file: `packages/review/src/agents/claude.ts`
> // Reading, searching and listing only (and the web, when allowed): no
>     // shell, no edits, no subagent.
file: `packages/review/src/agents/claude.ts`
> // No user, project or local settings: no CLAUDE.md, no hooks, no plugins,
>     // no permission rules of the developer's.
file: `packages/review/src/agents/claude.ts`
> // The reviewer's environment, from an allowlist: what Claude Code needs to
> // run and to find its login (the keychain needs USER on macOS) and nothing
> // else, so no token of the developer's (GITHUB_TOKEN, NPM_TOKEN, cloud keys)
> // reaches the agent.

### 4. technique: Before each Codex review, a model-free sandbox probe reads a canary outside the snapshot, reads inside, and tries a write; the review refuses to start unless only the inside read succeeds
file: `packages/review/src/agents/codex.ts`
> // The per-run proof of the boundary. The permission keys are Codex
> // configuration that a newer version could rename or ignore, and the event
> // stream would not show it, so before the first model run the same keys run
> // one command under `codex sandbox` (no model): it reads a canary file
> // outside the snapshot, reads a file inside it, tries to write inside it,
> // and prints a random completion marker as its last act.

### 5. technique: Changes to the reviewer are accepted only by a paired sign-flip test with a pre-registered primary metric and loss bounds, spending alpha 0.05 / (t (t + 1)) per look so repeated decisions never exceed 0.05 total
file: `benchmark/loop/decide.mjs`
> export const LOOP_ALPHA = 0.05;
> export const alphaAt = (t) => LOOP_ALPHA / (t * (t + 1));
file: `docs/benchmark.md`
> - Before any run, the change's record names one primary metric and an acceptable loss for every metric. The losses never change after that.
file: `docs/benchmark.md`
> - The test is a paired sign-flip test. If the change did nothing, either run's result for a case is as likely to be the other's, so swapping them case by case shows how large a change noise alone makes. A bootstrap is not used: it calls a change carried by a few cases significant however many cases there are.
file: `docs/benchmark.md`
> - Unresolved findings count against the change. The candidate's precision is read at its lower bound and the parent's at its upper bound, and a truth item an unresolved finding may have found counts as missed by the candidate and found by the parent.

### 6. finding: The acceptance rule accepted no do-nothing change in 1,000 simulated sequences, but with about 50 cases it accepted a real gain in only 4 of 40 tries (about half with 200 cases)
file: `docs/benchmark.md`
> No simulated change that does nothing was accepted in 1,000 sequences: the primary passed by chance at 1 of 10,000 looks, and a guard stopped it. The constructed harmful change was reverted, and the simulated gain was accepted in 4 of 40 tries. On the saved run, none of 18 decisions on changes that do nothing and none of 18 on harmful changes accepted anything, and all 18 harmful ones were reverted on evidence.
file: `docs/benchmark.md`
> With about 50 cases and 20 clean ones, the size of the laptop acceptance set, the rule accepted a gain that finds three quarters of what the parent missed in 4 of 40 tries: precision and severity agreement vary too much there for their 2 and 3 point losses at one ninth of a look's error budget. With 200 cases it accepted about half.
limits: simulated world shaped like the saved runs (50 cases with three truth items each, 20 clean cases, three repeats); saved-run check on one run, `2026-10-08-752b77f`, validation `VAL-0005`.

### 7. finding: On planted-bug cases, a Claude Code reviewer (claude-opus-5-5) found 150/153 issues (98.0%) at $0.4371 per review, against 115/153 (75.2%) for Codex (gpt-6.1-sol) and 32/51 (62.7%) for scanners alone; A/A noise was 7 issues over 3 repeats
file: `docs/benchmark-results.md`
> | Claude Code | claude-opus-5-5 | claude-graph-on, dev split, review mode, laptop path, rules 11 | 3 | 150/153 (98.0%) [92.3%, 100.0%] | 153/153 (100.0%) | 249/295 (84.4%) | 295/295 (100.0%) | 6/6 (100.0%) | $0.4371 | 51.7 s | [2026-10-27-76a4cd15-planted-claude-parent-opus](https://github.com/openqodex/openqodex/releases/download/benchmark-data/2026-10-27-76a4cd15-planted-claude-parent-opus.tar.gz) | 2026-10-27 |
file: `docs/benchmark-results.md`
> | Codex | gpt-6.1-sol | codex-graph-on, dev split, review mode, laptop path, rules 7 | 3 | 115/153 (75.2%) [62.8%, 92.8%] | 120/153 (78.4%) | 125/146 (85.6%) | 146/146 (100.0%) | 6/6 (100.0%) | not measured | 47.1 s | [2026-10-12-b43b25b-go126-codex](https://github.com/openqodex/openqodex/releases/download/benchmark-data/2026-10-12-b43b25b-go126-codex.tar.gz) | 2026-10-12 |
file: `docs/benchmark-results.md`
> | Scanner only | no model | scan, dev split, scan mode, laptop path, rules 1 | 1 | 32/51 (62.7%) [38.9%, 77.4%] | 34/51 (66.7%) | 35/45 (77.8%) | 40/45 (88.9%) | 1/2 (50.0%) | not measured | 8.7 s | [2026-10-11-adab00c-planted-scan-ci](https://github.com/openqodex/openqodex/releases/download/benchmark-data/2026-10-11-adab00c-planted-scan-ci.tar.gz) | 2026-10-11 |
file: `docs/benchmark-results.md`
> The difference is 7 issues across 3 repeats, or 2.33 per repeat.
file: `docs/benchmark.md`
> - How often real changes carry these bugs. The cases are small and synthetic; the share of bugs found here is not the share found in your repository.
limits: small synthetic planted-bug cases; rows ran under different scoring-rule versions (rules 11 vs 7 vs 1), so the authors say compare rows only on the same cases; 3 repeats ("three repeats show whether a result holds, not its exact rate"); precision is a range because unresolved findings are unruled; results are self-reported by the tool's authors.

### 8. finding: On real pull requests (AACR-Bench, dev-laptop subset) the gpt-6.1-sol library reviewer scored 22.8% semantic precision, 5.2% semantic recall and a 77.2% noise rate, far below its planted-bug numbers
file: `docs/benchmark-results.md`
> [2026-10-12-b43b25b-aacr-gpt61](https://github.com/openqodex/openqodex/releases/download/benchmark-data/2026-10-12-b43b25b-aacr-gpt61.tar.gz), model-gpt-6.1-sol-graph-on:
file: `docs/benchmark-results.md`
> | 22.8% | 5.2% | 8.5% | 77.2% | 49.4% | 11.3% |
file: `docs/benchmark-results.md`
> - Noise rate is the share of findings that match no reference comment. Board numbers never decide whether a run is accepted.
limits: one run, dev split, dev-laptop subset, 3 repeats; issue recall "not yet ruled" pending human rulings; board numbers come from AACR-Bench's own evaluator and judge, which counts a finding as noise when it matches no accepted reference comment.

### 9. finding: Giving the reviewer a code graph put every broken caller in the brief (15/15 vs 0/15) but barely changed what was found (96/111 vs 99/111 planted bugs), because on small repos the reviewer finds callers by search
file: `docs/benchmark.md`
> | Planted bugs found | 96/111 (86%) | 99/111 (89%) |
file: `docs/benchmark.md`
> | Callers the change breaks, listed in the brief | 0/15 | 15/15 |
file: `docs/benchmark.md`
> - The four cases whose bug is visible only through a caller outside the diff were found in every review, with the graph off as well as on: in repositories this small, the reviewer finds the callers with its own search. The graph put the callers in the brief every time; it did not change what was found.
file: `docs/benchmark.md`
> On the same run, graph off against graph on is inconclusive on recall (1.8 points better at the bound worse for the change, one-sided p 0.25)
limits: run `2026-10-08-752b77f`, 14 cases, 3 repeats, 84 reviews, Claude Code 2.1.294 with claude-opus-5-5; authors state "the graph's worth on a big codebase is not shown here"; three spec errors in this run's cases were later fixed.
