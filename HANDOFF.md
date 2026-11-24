# Handoff: 2026-11-24 → next session

**Update:** Atlas v39 (after b188 second sources: single-source ideas 16→10; b189 web wave 3: 21 findings on the 15 thinnest decisions, incl. agent-specific review-surface evidence; one rewording proposal on write-provenance-gate). Verifier wrong rate on web batches runs ~15-20%, mostly finding NAMES dropping scope/who/hedge: consider a name-vs-statement lint or a PROCESS rule.

**Earlier:** Atlas v38 published (decisions v2 `fbb74279`: 72 one-principle decisions incl. review-surface 5; reading queue = decisions + owner questions + rewordings; Questions tab; trace 141/141). Ingested: web wave b183/b184, expansion b185/b186, promotion b187 (6 new ideas, 5 review surface). Lint 0 errors, 340 ideas. v2 frozen with 14 'Open' checker notes and 8 conflicts in the decision files: first items for the periodic audit runs. Open owner calls: the second-source web pass for the ~113 single-source ideas; whether `themes/verification.md` (agreed) should drop its citations of the 6 ideas moved to review-surface (editing resets its sign-off).


**Latest (later 2026-11-24):** web wave ingested (b183/b184, fixes `069e477a`/`e3da157d`; 2 new ideas placed, `b983ea73`; lint 0 errors, 334 ideas, 8,399 evidence). v2 decisions: owner refined the rule to "one principle with serving rules" (§8d); current set `review/decisions-v2/v2-current.json` = 66 decisions, 57 pass the refuting check, 9 open + 3 conflicts listed there. Expansion wave staged (45 notes, 49 items) and ingesting as b185/b186 (run `wf_6f2a406f-2eb`, script `review/workflows/expand-ingest.js`); review-surface items are held with store_gap "review surface". Next: draft the review-surface theme + new decisions from the new ideas and holds, close the 9 open decisions and 3 conflicts in the same pass, then the Atlas.

**Progress after the restarts (same day):** Jake confirmed no prompts and turned off the background-session worktree guard (`980145b6`). A second restart cut the web ingest mid-b183; its partial edits were reverted and the ingest relaunched clean (run `wf_e9d4e195-007`). If cut off again: `git checkout -- concepts log.jsonl`, delete untracked files under evidence/, concepts/, hubs/, relaunch; never resume a resolver mid-batch. Jake said YES to an eighth theme "review surface" and to a ~60-65 decision cap (FRAMEWORK §8d). Round-3 decision redraft running (run `wf_90da04fe-41f`; inputs `review/decisions-v2/r3-*`; cross-references by question text, not number). Order after it: ingest the 49 passing expansion items (`review/lenses/expand/wave.json`) → draft the review-surface theme and the new decisions (rollout judgement, second agent, loop stop, person in a running loop) from the new ideas → Atlas.

Written at the end of a long session that was blocked by permission prompts. Jake found the cause; it needs a session restart. Check first: after the restart, run one compound shell command (e.g. a `for` loop) and one subagent shell command, and **ask Jake whether a prompt reached his phone** before running any shell-using workflow. One fast-finishing command is not proof (that mistake was made this session).

## State of the store

- Last commits: `4036d5c2` (web source notes) on top of `ef469afa`, `957c5467` (b184 preregistered), `410667dc` (b183 preregistered), `e133da51` (owner turned on `autoAllowBashIfSandboxed`; FRAMEWORK §8d decisions).
- Lint at `4036d5c2`: 0 errors, 116 warnings, 332 live ideas, 8,349 evidence items.
- **Uncommitted, written by file tools after `4036d5c2`:** `review/owner-questions.json` (new), `FRAMEWORK.md` is committed. Commit `review/owner-questions.json`.
- **Dirty from a stopped run: batch b183.** The web-ingest workflow (run `wf_f7ca1f08-2c6`) was stopped mid-resolve. Its resolver may have left edits in `concepts/`, `evidence/`, `log.jsonl` and `hubs/`. Before anything else: `git status`; if store files changed, `git stash` or `git checkout -- concepts evidence hubs log.jsonl INDEX.md` (look first; nothing there is owner-signed), then rerun b183 from the start. Sources and extraction files are committed, so nothing is lost.

## Where workflow results live (outside the repo; copy them in first)

- Session task outputs (may be cleared by a reboot): `/private/tmp/claude-501/-Users-jwang-second-brain/b07068a6-6441-435a-9399-22ebdf8ecae3/tasks/<task>.output` — `wcmgfyp40` (v2 revision + feature check + counter-evidence), `wjsub7zzl` (expansion research).
- Durable per-agent results: `~/.claude/projects/-Users-jwang-second-brain/b07068a6-6441-435a-9399-22ebdf8ecae3/subagents/workflows/<run>/journal.jsonl` — runs `wf_3101d858-970` (v2 revision etc.), `wf_04b03f13-774` (expansion), `wf_f7ca1f08-2c6` (stopped web ingest).

## v2 revision result (run wf_3101d858-970, task wcmgfyp40; finished 2026-11-24)

- 55 decisions (cap met); 22/55 passed the refuting checkers; 317 ideas placed, none twice, 14 loose; 15 conflicts left; longest principle 31 words.
- Two failure kinds: (1) **stale cross-references** after renumbering (e.g. "verification/10", "agent-boundaries/8", "harness-engineering/6" pointing at old numbers). Mechanical: fix with a code pass mapping old→new ids, not agents. (2) **Glued choices**: to meet the cap, drafters merged sub-choices with different trade-offs (e.g. evaluation/2 is a six-way merge; agent-boundaries/3 glues the operator's gate list with what counts as user consent). The cap and the one-choice rule pull against each other.
- Recommendation to put to Jake: the 50-55 target was Claude's estimate, not evidence. Let the count float (likely ~60-65) where a merge glues different trade-offs; keep the one-choice rule, which is the point.
- Feature check on the second-brain product: 53/55 apply; 2 met, 43 partial, 8 gap. **26/55 checks could not be applied without guessing**: the check lines need concrete pass/fail wording before they can govern features.
- Counter-evidence (7 decisions with no known change condition): 21 items, 13 pass (8 conditions, 5 against). Quote checkers caught 13/13 planted fakes; only 71/91 real quotes verbatim (78%, lower than wave 1's 98%), so keep the quote check.

## Decided by Jake this session (recorded in FRAMEWORK §8d)

1. WebSearch/WebFetch allowed for research. Credentials and personal folders denied in the sandbox (`sandbox.filesystem.denyRead`), not in `permissions.deny` (Read/Edit denies there made every compound command prompt).
2. **Jake reads and signs decisions, not ideas.** Agreeing a decision vouches for its ideas, findings and techniques; his own sign/reject on an idea overrides. Below decisions, governance is periodic audit runs.
3. **Decision shape (v2):** one sentence per decision (≤30 words, followable outside this store) + one-line check; split only real trade-offs; ≤55 decisions; map/3 precedence: safety and boundary controls outrank the improvement loop. Signed text changes only through his acceptance in the Atlas.
4. Expand scope to agentic coding, agent swarms, loop engineering, agentic UI, and UI/UX where relevant to agent products and his reading site.

## Work products waiting

| What | Where | Next step |
|---|---|---|
| Decisions audit (63 decisions; 44 bundles, 51 upheld misfiles, 3 upheld conflicts) | `review/decisions-audit/result.json` | done; basis for v2 |
| v2 first draft (75 decisions, 27/75 passed) | `review/decisions-v2/result.json` | superseded by the revision |
| **v2 revision (cap 55) + feature check + counter-evidence web pass** | workflow run `wf_3101d858-970`; output in the session task file `wcmgfyp40.output` (summary block `SUMMARY` first) | save the output to `review/decisions-v2/revised.json`; fix remaining failing checks/conflicts; write `decisions/` v2 as proposals; Atlas proposal view |
| Web wave 1 (64/72 items pass; checkers caught 50/50 planted) | `review/lenses/web/wave1.json`; 61 notes in `sources/web/`; `extract/b183`, `extract/b184` | rerun web-ingest (b183 then b184; resolve → 2 verifiers → fix) once prompts are fixed |
| Five-area expansion research | workflow run `wf_04b03f13-774`, task `wjsub7zzl.output` | score quotes/claims (planted catch rate), map candidate ideas onto v2, stage passing items as `sources/web/` notes, ingest |
| Owner questions as Atlas cards (7 open, 4 closed/moot) | `review/owner-questions.json` | add a questions view to the Atlas (db key `q:<id>`), answers pulled to `sources/owner/` |

Agentic coding and agent swarms researchers both recommend folding into existing themes, not new themes. Candidate decisions: judging an agent rollout (months not weeks; merge rate is not correctness; funnel yield); handoff size; one agent first, escalate on a checked failure; compare multi-agent at matched token budget; independent commitment before aggregation; typed handoff fields; refusal does not compose across agents. Loop engineering, agentic UI and UX results not yet read.

## Atlas work (not started; site/ must not change while an ingest agent runs)

- Reading queue = decisions + owner questions + proposed rewordings of signed text. Ideas leave the queue; an idea counts as covered when its decision is agreed. Queue code: `site/template.html` around `function queue()` (line ~457).
- Owner-question cards; v2 proposal view (accept replaces the decision text, resets that decision's sign-off).
- Then `./sb build`, `node scripts/atlas_actions.mjs` (must pass), publish index.html + detail.json to https://claude.ai/artifact/Mhf82dqFWad7Sg9HgoZ6aX.

## Rules learned this session

- Workflow and subagent prompts name their tools. Read-only agents: Read/Grep/Glob (+ WebSearch/WebFetch for research), never Bash.
- Never route around a permission or settings restriction (subagent, computer use, pi). Settings that loosen Claude's own permissions are Jake's to change.
- Score workflow results inside the workflow script (pure JS) when shell is unavailable; resume with `resumeFromRunId` replays finished agents from cache.
- `sources/web` notes are recognised by store.py/showcase.py. Quotes from the web are verified by an independent re-fetch, with planted altered quotes to measure the checkers.
- The sandbox feature's lethal-trifecta governance is `partial`: research agents read private notes and can reach the web; only the brief keeps note content out of URLs.
