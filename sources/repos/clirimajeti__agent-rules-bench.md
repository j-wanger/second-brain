---
repo: clirimajeti__agent-rules-bench
url: https://github.com/clirimajeti/agent-rules-bench
commit: 1699c75d4df6cbe7852aaba047d6ad77c2ed9a5f
studied: 2026-11-16
files_read: [README.md, studies/README.md, studies/pooled.md, studies/ablation.md, studies/context-cost.md, studies/local-agents.md, studies/bulletproof-large-context/README.md, skill-eval/README.md, skill-eval/results-d307701/SCORE.md, skill-eval/results-d307701/bulletproof/claude/settings.local.json, skill-eval/results-d307701/bulletproof/claude/codemyrules/loop.json, skill-eval/results-d307701/bulletproof/claude/codemyrules/guard.mjs, skill-eval/results-d307701/bulletproof/claude/codemyrules/lint-edited.mjs, skill-eval/results-d307701/bulletproof/claude/codemyrules/lint-turn.mjs, skill-eval/results-d307701/bulletproof/claude/codemyrules/lib.mjs, bench/run.mjs, bench/config.mjs]
---
A benchmark harness and set of pre-registered studies measuring where a coding convention should live (linked doc, buried doc, always-loaded CLAUDE.md, or lint rule with a hook feedback loop) for headless coding agents to follow it, and what each placement costs.

## Items

### 1. idea: instruction text fails when the agent can miss it (buried or behind a link), not because it is text; a rule stated once in a short loaded or clearly linked place is followed
file: `README.md`
> - Rule as a short doc with one clear link from `CLAUDE.md`: followed in every run, at equal cost ([jhipster-clock-authorities](studies/jhipster-clock-authorities/README.md)).
>   So text fails when it is buried among other text, not because it is text.

### 2. finding: prose the agent can miss was broken in 17/56 runs vs 0/56 for lint rule + pointer + loop, at 14% lower cost (-22% to -5%); always-loaded prose 0/32 vs 0/32 at 0% cost change
file: `studies/pooled.md`
> | prose the agent can miss (linked or buried) | all | 7 | -14% | -22% to -5% | 17/56 | 0/56 |
file: `studies/pooled.md`
> | always-loaded prose | all | 4 | 0% | -11% to +12% | 0/32 | 0/32 |
file: `README.md`
> - Three public projects, seven rules and two tasks per project, with 8 runs per setup and model and a wide spread; the tasks are designed so that copying nearby code breaks a rule, so break rates are an upper bound for everyday work.
limits: exploratory (not pre-registered); Haiku and Sonnet only; 8 runs per setup and model; fastapi-crud-status/sonnet/prose_loaded excluded (with it, always-loaded all +10%, -1% to +22%); tasks designed so copying nearby code breaks a rule, so break rates are an upper bound; review-fix round idealised.

### 3. finding: ablation: without the edit-time lint loop 8/48 runs broke a rule vs 0/48 (p = 0.001), all a mechanical rule stated nowhere; without the one-line pointer runs cost 13% more (+3% to +24%), loop catches 115 vs 45
file: `studies/ablation.md`
> | H1: without the loop (`pointer_only`), more runs break a rule | 8/48 against 0/48; exact CMH p = 0.001 | supported |
> | H2: without the pointer (`rule_only`), runs cost more | +13% (95% interval +3% to +24%) | supported |
file: `studies/ablation.md`
> - Without the pointer, the loop catches the design-shaping rule 115 times against 45 with it, and runs cost 13% more: the pointer lets the agent write the right shape first, and the loop alone gets there through rework.
limits: confirmatory under a pre-committed analysis plan; 144 runs, 3 studies, Sonnet and Haiku, 8 runs per arm, model and study; H1 rests on one mechanical rule with no prose; some test steps passed only on retry (none changed a verdict).

### 4. finding: a large always-loaded CLAUDE.md (15.7k extra tokens) cost 20% more per run than lint rules (+1% to +42%, p = 0.016); rule breaks 3/16 vs 0/16 (p = 0.100, not significant)
file: `studies/bulletproof-large-context/README.md`
> | `prose_loaded_large` against `rules` (H5, H6) | 3/16 against 0/16, p = 0.100 | +20% | +1% to +42%, p = 0.016 |
file: `studies/bulletproof-large-context/README.md`
> Claude Code loads the whole large file: the first model request of every session carries 15.7k more tokens in the `_large` arms (about 33k against 17.2k), measured from the session transcripts.
limits: 16 runs per arm and comparison, so H5's null is not evidence of equal compliance; one project and one large file; back-to-back sessions share the prompt cache, so measured tax differs from derived; all 3 breaks were Haiku.

### 5. finding: 40 conventions as 1.9k tokens of short always-loaded prose vs lint rules: 3/32 vs 0/32 broken (p = 0.121), cost +1%; omitting the conventions made every run break one and cost 35% more (+21% to +50%)
file: `README.md`
> - 40 conventions, each once as a prose line in a short always-loaded `CLAUDE.md` (757 words, 1.9k tokens in every session) and once as a lint rule with the loop and pointers.
> - Prose and lint rules came out even: 3/32 runs broken against 0/32 (p = 0.121), cost +1% (-9% to +13%); neither hypothesis is supported.
> - Without the conventions every run broke one and cost 35% more (+21% to +50%), so stating them matters, as prose or as rules.
file: `README.md`
> - Exploratory, pooled with the 40-rules study after seeing both: prose broke a convention in 7 of 64 runs, lint rules in none (p = 0.007), at equal cost.
limits: confirmatory, 96 runs, one project (bulletproof-react); the 7/64 pooled result is exploratory, pooled after seeing both studies; only 4 of the 40 conventions were ever broken.

### 6. finding: the same always-loaded AGENTS.md behaved differently by harness with a local model: pi 8/8 runs broken, Codex 3/8; buried prose broke 16/16 in both, lint rules + loop 1/16
file: `studies/local-agents.md`
> | pi | prose_loaded | 8/8 | <0.001 | 3 | 0 | 65.0 | 834,979 | 3/8 |
file: `studies/local-agents.md`
> | Codex | prose_loaded | 3/8 | 0.285 | 0 | 0 | 32.3 | 253,729 | 4/8 |
file: `README.md`
> - With the rule only in the docs, every run broke it in both harnesses (16/16); with lint rules and the loop, 1 of 16 did.
limits: exploratory; one model (qwen3.6:35b-a3b-coding Q4_K_M), one study, 8 runs per cell; Codex has a shell and no guard, pi has neither, so the harnesses are not one setup; turn counts not comparable across harnesses.

### 7. technique: agent-hook feedback loop: PreToolUse asks the user before edits that add lint suppressions or touch protected config; PostToolUse lints the edited file's changed lines and blocks (exit 2); Stop lints the turn's files and blocks once
file: `skill-eval/results-d307701/bulletproof/claude/codemyrules/guard.mjs`
> return added ? { reason: `this edit adds or changes a lint suppression in ${rel}.` } : null;
file: `skill-eval/results-d307701/bulletproof/claude/codemyrules/lint-edited.mjs`
> const blocking = onChangedLines(findings, changedLines(cwd));
> if (notes.length) process.stderr.write(notes.join('\n') + '\n');
> if (!blocking.length) process.exit(0);
file: `skill-eval/results-d307701/bulletproof/claude/codemyrules/lint-turn.mjs`
> if (mine.length && !input.stop_hook_active) {
>   if (notes.length) console.log(notes.join('\n'));
>   logFindings(cwd, mine, 'turn');
>   console.error(formatFindings(mine));
>   process.exit(2);
> }
file: `skill-eval/results-d307701/bulletproof/claude/codemyrules/lib.mjs`
> export const FOOTER = 'Fix these before you finish. If you think a case is legitimate, ask the user and show the rule, its message and why you think so. If they agree, propose a change to the rule (an exclusion or a narrower pattern, plus a test case), not to the code. Never add an ignore comment or change lint config on your own. With nobody to ask, finish the rest of the task and list these in your final report.';

### 8. technique: agent-eval isolation: each arm runs in a fresh copy reset to a tagged base before every session, with project-only settings, and the harness refuses a workdir below any CLAUDE.md/AGENTS.md that would leak in as memory
file: `bench/run.mjs`
> git(copy, 'reset', '-q', '--hard', 'bench-base');
>   git(copy, 'clean', '-qfd');
file: `bench/run.mjs`
> '--permission-mode', 'acceptEdits', '--setting-sources', 'project,local', '--allowedTools', study.allowedTools.join(' ')];
file: `bench/config.mjs`
> // Copies live outside any project tree by default: Claude Code loads every CLAUDE.md in the folders above
> // a session's working directory, so copies below a project would carry that project's instructions.
file: `skill-eval/results-d307701/SCORE.md`
> 5. **Parent-folder memory leaked in:** the copies sat under a folder with its own `CLAUDE.md`, which every session loaded; bulletproof wrote a `notes/` folder because of it.

### 9. idea: in agent evals, prompts must be neutral: telling the agent to "follow the conventions" sends every arm to the docs and hides the difference being measured; arms must also start from identically prepared copies
file: `studies/README.md`
> - **Neutral prompts**: describe the task only. "Follow the project's conventions" sends every arm to the docs and hides the difference.
file: `studies/README.md`
> - **Fresh copies of the same kind** for every arm: an earlier study found a cost difference that came from a differently prepared copy, not from the setup under test.

### 10. finding: derived cost of 1000 always-loaded tokens is small per session ($0.0056 Sonnet at median 17 turns, $0.0004 Haiku), but behavioural effects need runs, not arithmetic
file: `studies/context-cost.md`
> Derived from 377 sessions: per-token prices fitted to each session's reported cost, then 1000 extra tokens in an always-loaded file priced as one cache write plus one cache read on every later turn.
file: `studies/context-cost.md`
> | claude-haiku-5-5 | 182 | 0.00% | 0.20 | 0.010 | 6 / 14 / 20 / 26 / 46 | $0.0004 | $0.0003 to $0.0005 |
> | claude-sonnet-5-5 | 195 | 0.00% | 4.00 | 0.100 | 5 / 13 / 17 / 21 / 33 | $0.0056 | $0.0052 to $0.0060 |
file: `studies/context-cost.md`
> This is the price of the tokens alone; whether always-loaded text also changes what the agent does (as in F7, where it skipped the linked docs) needs runs, not arithmetic.
limits: derived from 377 sessions; assumes one API call per turn reading the cached prefix; ancillary calls not priced; measured tax in the large-context study was smaller and noisier than derived.

### 11. finding: an agent skill that generated lint rules from docs found 6 of 6 known rules with correct hit counts, but only 1 of 6 reached the blocking loop, because rules already broken in existing code were set to warning
file: `skill-eval/results-d307701/SCORE.md`
> Found: 6 of 6, with correct hit counts. Enforced by the loop: 1 of 6.
file: `skill-eval/results-d307701/SCORE.md`
> 2. **Rules the existing code breaks end up outside the loop.** Rules with open hits are set to warning so CI stays green, the loop blocks only errors, and the doc lines for warning rules are kept. These are exactly the rules agents break by copying nearby code, which the studies show is where the loop matters most. The hand-written rules arm used error level with the loop checking changed lines only, so existing hits never blocked anything.
limits: one Opus session per target, three projects; superseded by a later run (results-96a98b7) with a suggestions layer in which all 6 known rules reach the loop.
