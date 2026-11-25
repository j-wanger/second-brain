# Second Brain: bounded completion checklist (2026-11-25)

Goal: the agreed design and a usable process, from the store's current content: a project's purpose, then the relevant agreed decisions and ideas, explicit choices and trade-offs, implementation checks, and measured feedback into the store. The bar is not this test suite passing. Prepared by the orchestrator for independent review (Codex); owner choices are listed, not made. Inactive lanes and unadopted policies stay outside current operation. The nana-pi study stays closed.

Status key: **done** (implemented, with the evidence named), **review** (implemented, awaiting reviewer acceptance), **open** (not done), **owner** (needs an owner answer).

## A. Integrity of the active ingest workflow (review/workflows/ingest-one.js, scripts/batch.py, scripts/completion.py)
| # | Item | Status | Evidence |
|---|---|---|---|
| A1 | Validate-before-main merge (inactive lanes path) | done (r12) | review/codex-review/implementation-gaps.md "ACCEPTED (review r12)"; scripts/tests/test_batch.py merge cases |
| A2 | Revision binding (snapshot-v1): pinned target, every judgment validated, whole merged file recomputed, fail-closed binding mode | done (r15, dea682ec) | gaps file "ACCEPTED (review r15)"; test_batch.py binding, r12-r14 cases |
| A3 | Final state after repairs: separate final target, recomputed obligations (findings plus repair delta), freshness over judged and repair paths, unclear originals kept separate | review (r16-r18 accepted at a7c2a7e9; the unclear-original rule is in the same commit) | scripts/completion.py `final_check`, `batch_status`; test_batch.py "final:", "r16", "r17", "unclear original" cases |
| A4 | Audit invocation: `./sb batch audit B` decides completion, never the workflow | open (structural limit) | ingest-one.js returns `pending-audit`; a workflow script cannot run commands. Smallest step: the orchestrator's runbook (HANDOFF.md, owned by the reviewer) says the batch is done only on audit exit 0, and the real run (E1) records that exit code and its JSON in runs/B.json |
| A5 | Required retrieval evidence (VERIFY.md attachment and duplicate lens needs `./sb find`) | open | b190 showed verifiers without a shell skip it and the audit cannot see that (gaps file). Smallest step: the orchestrator runs `./sb find` per new or attached item before verification, saves the output under review/retrieval/B/ with the snapshot hash, and the verifier prompt points at those files (as done by hand in review/b190-retrieval/). The audit then checks that a retrieval file exists for every new/attach line at the pinned target. |
| A6 | Unclear verdicts reported as unresolved | review | completion `unresolved_original`; Atlas "verifier: unclear" stays unresolved; `owner_questions` count in the audit |
| A7 | Historical metric label | done | consumption/projects/second-brain/features/measure.md: 4,101 tokens per confirmed-correct verdict (2026-11-25); 3,802 labelled historical (correct-or-unclear). Note: the edit landed in commit b9e0e867 under a pull message (gaps file) |

## B. Owner state (Atlas -> store)
| # | Item | Status | Evidence |
|---|---|---|---|
| B1 | Live sync | done | review/atlas-pulls/2026-11-25/ (177 state, 23 proposals, export.json); commits 1d3bb9f1, 2cb87a87. Two new sign-offs of 2026-11-22; no decision sign-offs; no question answers; latest owner action 2026-11-22 |
| B2 | Pull only from a complete snapshot; refuse on dirty owned files; stage only what it wrote | review | review/atlas-pulls/README.md; test_batch.py "pull:" cases |
| B3 | Owner answers: ledger, flat owner sources, honest changes and withdrawals, card snapshot meaning | review | batch.py `pull_answers`; review/owner-answers.jsonl (none yet); test_batch.py "answers" cases; site/template.html `answerText` |
| B4 | Decision sign-off storage: '/' in decision keys | review | site/template.html `dbId`/`fromDbId`; pull decodes '~'; test_batch.py decision-key case; atlas_actions.mjs decision-id check. Before this fix a decision "Agree" most likely could not be saved (database ids cannot hold '/'); not confirmed live, since that would write to the owner's database |
| B5 | Effective coverage under the existing rule, distinct from direct signed text and from implementation results | review | scripts/coverage.py, `./sb coverage SLUG`; scripts/tests/test_coverage.py (9); build.py embeds the process's value and atlas_actions.mjs checks the page's state equals it for every item. Consumers still read direct records only: lint's signed-text protection, propose and consolidate.signed(). Whether a covered idea's text gets the same protection as directly signed text is part of owner question C1 |

## C. Owner-only choices (pending; nothing here is chosen for the owner)
| # | Question (review/owner-questions.json) | Effect on completion | Recommendation on the card |
|---|---|---|---|
| C1 | scope-of-decision-signoff | Decides whether coverage binds to what was filed at agreement (b) or follows current placement (a, the rule implemented now). Blocks only the protection semantics in B5; coverage reporting works under the current rule. | b |
| C2 | theme-cite-gate | **Blocks now**: main has 2 lint errors since the 2026-11-22 sign-offs (themes must cite newly signed ideas; editing a signed theme resets its sign-off). Every audit's lint check fails until answered. | a (drop the gate; decisions are audited) |
| C3 | severity-exception-for-harness-trials | Process policy; does not block the workflow | b |
| C4 | single-report-is-a-finding, rerank-blend-not-a-signal, strong-models-rarely-complete-injections, limits-detail-same-item, notes-and-word-cap, interrupt-mode-is-steer | Classification and source interpretation; do not block | see cards |
| C5 | Lockfile rewording (review/rewording-proposals.jsonl, parallel-tasks-collide-in-shared-files@review-2026-11-24) | Wording only; does not block | on the card |
| C6 | 72 proposed decisions (zero agreed) | Not to be adopted wholesale. The project-use path (D1) uses agreed ideas plus clearly labelled proposed defaults | none |

## D. Project use (the store guiding real work)
| # | Item | Status | Evidence / acceptance |
|---|---|---|---|
| D1 | One current example in second-brain's own consumption layer: purpose -> agreed ideas (and proposed defaults, labelled) -> a design choice with its trade-off -> implementation and check -> measured result back into the store | open | Basis: consumption/README.md project-use sequence (reviewer, 7e1cda03). Candidate, real and current: the final-state repair check (feature record: a new or updated features/*.md citing agreed ideas such as bind-check-to-hash, score-final-state, guard-fails-closed by `governed_by`, with status and `check:` commands), measured on the real batch E1 and recorded as an own-run source. Acceptance: the feature record's checks run green; an applies line exists; the run's result is in sources/runs/ and attached through the normal batch path. |
| D2 | Stale active guidance | partly done | Done: PROCESS.md theme list and home-decision step; features/workflow-gates.md (lanes inactive; active path); features/concept-atlas.md (repair labels). Reviewer-owned: HANDOFF.md, consumption/README.md, FRAMEWORK.md intro (7e1cda03). Not stale: concept-atlas "no disagree state" (still true: the Atlas has none) |

## E. One meaningful real run
| # | Item | Status | Acceptance |
|---|---|---|---|
| E1 | A real snapshot-v1 batch through the active workflow with real tools and meaningful sources | open | `./sb batch open` (writes binding snapshot-v1) on 1-3 unprocessed sources the plan already lists; ingest-one.js; `./sb batch audit B` exit 0 with revision_binding and completion confirmed, or an honest failure recorded; the Atlas shows the batch's labels from `batch_status`. Needs C2 resolved first, or lint fails every audit. |

## Outside current operation (explicit)
- Parallel lanes (scripts/workflows/lanes-ingest.js): inactive; the sandbox blocks worktrees; the full flow is not integration-tested.
- Proposed decisions, unanswered owner questions and the versioned sign-off bundle: not adopted.
- The nana-pi navigation study: closed (review/runs/exp-navigation/step3/RESULTS.md).
