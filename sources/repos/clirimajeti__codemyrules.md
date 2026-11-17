---
repo: clirimajeti__codemyrules
url: https://github.com/clirimajeti/codemyrules
commit: db8352b0a48aac14a5aab0628a0d4bc1e81eb515
studied: 2026-11-16
files_read: [README.md, skills/codemyrules/SKILL.md, skills/codemyrules/references/feedback-loop.md, skills/codemyrules/agents/openai.yaml, skills/codemyrules/scripts/core/loop.mjs, skills/codemyrules/scripts/core/lib.mjs, skills/codemyrules/scripts/core/checks.mjs, skills/codemyrules/scripts/lint-turn.mjs, skills/codemyrules/scripts/measure.mjs, evals/claude-md-to-rules/case.yaml, evals/claude-md-to-rules/prompt.md, evals/claude-md-to-rules/graders/06-report-only-storage-line-becomes-a-rule.md, evals/claude-md-to-rules/graders/09-no-feedback-loop-files.md]
---
An agent skill plus hook package that turns prose rules in agent docs (CLAUDE.md, AGENTS.md, ADRs) into lint rules, slims the docs those rules cover, and feeds lint failures back to the coding agent through harness hooks (Claude Code, pi, opencode).

## Items

### 1. finding: Prose rule in a linked file left broken in most runs (Sonnet 8 of 8, Haiku 5 of 8); lint rule plus one-line folder pointer: 0 broken, about 22% lower cost; always-loaded prose: 0 of 12 broken, rule adds +6%
file: `README.md`
> The defaults come from an experiment: 124 headless Claude Code sessions on two isolated copies of a real Kotlin/Spring backend.
> It compared a rule written as prose with the same rule as a lint rule plus the feedback loop.
> The tested rule was design-shaping (time through an injected `Clock`); a second, mechanical rule (lowercase log messages) was tested alongside.
file: `README.md`
> | Prose in a linked instructions file | most runs (Sonnet 8 of 8, Haiku 5 of 8) | baseline |
> | Rule only, prose deleted | 0 | higher: the agent writes the wrong shape first and reworks it |
> | Rule plus a one-line pointer in the folder's `CLAUDE.md` | 0 | about 22% lower, with a third fewer turns |
> | Prose always loaded (root `AGENTS.md`), same batch as the row below | 0 of 12 | baseline for this comparison |
> | Rule plus pointer, the rest of that prose kept | 0 of 12 | about the same (+6%, inside the spread) |
file: `README.md`
> - Prose repeated the same break in every follow-up session, copying its own earlier code.
> - Prose the agent always loads is followed too: there the rule adds a guarantee at no measurable cost, and every always-loaded line it lets you delete saves about $0.009 per 1,000 tokens per Sonnet session.
> - So the token saving comes from slimmer always-loaded docs and from avoided fix rounds where prose is not seen, not from rules making a session cheaper by themselves.
> - Limits: one module, two rules, 8-12 runs per setup with a wide spread, and an idealised review.
limits: one module, two rules, 8-12 runs per setup with a wide spread, idealised review; 124 sessions total; models Sonnet and Haiku (versions not stated); the +6% is inside the spread.

### 2. idea: Move mechanical rules out of always-loaded agent prose into deterministic checks; keep a one-line pointer, scoped to the folder it applies to, only for design-shaping rules
file: `README.md`
> Every prose rule in `CLAUDE.md`, `AGENTS.md` or an instructions file is read in every agent session, whether the task needs it or not.
> The agent can still ignore it.
> A lint rule costs nothing until it is broken, and then it says exactly what is wrong.
file: `README.md`
> So codemyrules recommends: for a mechanical rule, the rule only; for a design-shaping rule, the rule plus a one-line pointer in the folder-level `CLAUDE.md`.
file: `skills/codemyrules/SKILL.md`
> An agent-doc rule the agent does not load today (a linked file, a folder doc outside where it works) is where a rule changes the most, and an always-loaded line is where deleting prose saves context in every session.

### 3. technique: Stop hook lints only files edited this turn, keeps errors on lines changed since HEAD, blocks the turn once with exit 2, and after that one retry reports remaining failures to the user instead of looping
file: `skills/codemyrules/scripts/core/loop.mjs`
> // End of turn: all linters on the files edited this turn.
> // action 'block': send the findings back once (retried: the turn was already sent back);
> // 'report': still failing after that retry, tell the user; 'pass': nothing to block (notes may still be set).
file: `skills/codemyrules/scripts/core/loop.mjs`
>   const mine = onChangedLines(findings, changed);
>   if (!mine.length) return pass(notes);
>   if (retried) return done({ action: 'report', findings: mine, notes });
file: `skills/codemyrules/scripts/lint-turn.mjs`
>   const { action, findings, notes } = lintTurn(cwd, input.session_id, !!input.stop_hook_active);
>   if (action === 'block') {
>     if (notes.length) console.log(notes.join('\n'));
>     console.error(formatFindings(findings));
>     return 2;
>   }

### 4. technique: Feedback is silent when clean, capped at 20 findings plus "...and N more", and carries its behavioural instruction (ask the user, never add ignore comments) only in the failure footer, so it needs no CLAUDE.md line
file: `skills/codemyrules/scripts/core/lib.mjs`
> export function formatFindings(findings, limit = 20) {
>   if (!findings.length) return '';
>   const out = findings.slice(0, limit).map((f) => `${f.file}:${f.line} ${f.ruleId} ${f.message}`);
>   if (findings.length > limit) out.push(`…and ${findings.length - limit} more`);
>   out.push(FOOTER);
file: `skills/codemyrules/scripts/core/lib.mjs`
> export const FOOTER = 'Fix these before you finish. If you think a case is legitimate, ask the user and show the rule, its message and why you think so. If they agree, propose a change to the rule (an exclusion or a narrower pattern, plus a test case), not to the code. Never add an ignore comment or change lint config on your own. With nobody to ask, finish the rest of the task and list these in your final report.';
file: `skills/codemyrules/references/feedback-loop.md`
> That instruction arrives only when a rule fails, so it needs no line in CLAUDE.md.

### 5. technique: Pre-edit guard turns any added or moved lint-suppression comment, lint-config or protected-path edit into a user permission prompt; Bash changes are snapshotted before and checked after, since they cannot be asked about first
file: `skills/codemyrules/scripts/core/checks.mjs`
> // Harness-neutral checks for one change to one file: protected paths, added or moved lint suppressions,
> // and lint settings inside shared build files. Each returns a reason the user must approve, or null.
file: `skills/codemyrules/references/feedback-loop.md`
> It turns these into a permission prompt (`permissionDecision: "ask"`), so only the user can approve them:
file: `skills/codemyrules/references/feedback-loop.md`
> Before, it stores the content of every file that differs from `HEAD`, plus the codemyrules setup, in git's object store; after, it finds every file the call changed and checks it like an edit, including the protected paths.
> The change has already happened, so it cannot ask first: it tells the agent to undo the change or ask the user (a `PostToolUse` block, or added context after a failed command), and shows the user the same list.

### 6. technique: One time budget shared by all linters per hook (10 s after an edit, 60 s at turn end); a missing, crashing or over-budget linter never blocks and is reported as one note
file: `skills/codemyrules/scripts/core/lib.mjs`
> // one time budget per hook run, shared by all its linters, so several linters cannot add up past the hook's own timeout
> export const BUDGET_MS = { edit: 10000, turn: 60000 };
file: `skills/codemyrules/references/feedback-loop.md`
> A linter that is missing, crashes or runs past the time budget never blocks: the hook prints one line, `codemyrules: <name> failed: <reason>`, and treats that linter as clean.
> The budget is shared by all linters of one check, 10 seconds after an edit and 60 at the end of the turn, so several linters cannot add up; a linter that starts after the budget is used up is skipped with a note.

### 7. technique: Baseline measures agent-doc tokens (characters / 4) split into always-loaded and on-demand docs, so later runs report context growth that every session pays
file: `skills/codemyrules/scripts/measure.mjs`
>       files.push({ path: p, tokens: Math.ceil(fs.readFileSync(path.join(cwd, p), 'utf8').length / 4), loaded: always ? 'always' : 'on-demand' });
file: `skills/codemyrules/scripts/measure.mjs`
>     out.push(`always-loaded agent docs grew by ${now.always - b.alwaysTokens} tokens since ${since}, which every session pays: check whether the new lines could be rules.`);

### 8. technique: Skill eval case pairs an LLM grader on the final message with file-existence graders that check the agent did not do forbidden things (here: install the feedback loop when told not to)
file: `evals/claude-md-to-rules/graders/06-report-only-storage-line-becomes-a-rule.md`
> type: llm
> focus: last_message
file: `evals/claude-md-to-rules/graders/09-no-feedback-loop-files.md`
> type: file_exists
> path: '**/.claude/codemyrules/**'
> exists: false
file: `evals/claude-md-to-rules/prompt.md`
> Our CLAUDE.md in shop-web keeps growing. Turn whatever a linter can enforce into lint rules. Don't set up the agent feedback loop for now. I'm not around to answer questions, so go with your recommendations and write down what you decided and why.
