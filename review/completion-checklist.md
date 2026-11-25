# Second Brain: bounded completion checklist (2026-11-25)

Goal: the agreed design and a usable process, from the store's current content: a project's purpose, then the relevant agreed decisions and ideas, explicit choices and trade-offs, implementation checks, and measured feedback into the store. The bar is not this test suite passing. Prepared by the orchestrator for independent review (Codex); owner choices are listed, not made. Inactive lanes and unadopted policies stay outside current operation. The nana-pi study stays closed.

Status key: **done** (implemented, with the evidence named), **review** (implemented, awaiting reviewer acceptance), **open** (not done), **owner** (needs an owner answer).

## A. Integrity of the active ingest workflow (review/workflows/ingest-one.js, scripts/batch.py, scripts/completion.py)
| # | Item | Status | Evidence |
|---|---|---|---|
| A1 | Validate-before-main merge (inactive lanes path) | done (r12) | review/codex-review/implementation-gaps.md "ACCEPTED (review r12)"; scripts/tests/test_batch.py merge cases |
| A2 | Revision binding (snapshot-v1): pinned target, every judgment validated, whole merged file recomputed, fail-closed binding mode | done (r15, dea682ec) | gaps file "ACCEPTED (review r15)"; test_batch.py binding, r12-r14 cases |
| A3 | Final state after repairs: separate final target, recomputed obligations (findings plus repair delta), freshness over judged and repair paths, unclear originals kept separate | done (r17-r18, fixture scope) | scripts/completion.py `final_check`, `batch_status`; test_batch.py final:, r16, r17, unclear-original cases; gaps file. Not yet run on a real batch: that is E1, still open |
| A4 | Audit invocation: `./sb batch audit B` decides completion, never the workflow | open (structural limit) | ingest-one.js returns `pending-audit` or `needs-placement`, never ok; a workflow script cannot run commands. review/e1-runbook.md step 4 records the audit exit code and JSON in runs/B.json. No trusted boundary enforces that the orchestrator runs it |
| A5 | Required retrieval evidence (VERIFY.md attachment and duplicate lens) | done (r22, tested scope) | `./sb batch retrieval B` (scripts/completion.py `retrieval_packets`, `retrieval_check`, `retrieval_mode`); audit `retrieval` check; test_batch.py retrieval cases; ingest-one.js runs it after close and points verifiers at review/retrieval/B/. Packets are material supplied, not proof a verifier read them |
| A6 | Unclear verdicts reported as unresolved | done for snapshot-v1 (r18) | completion `unresolved_original`; Atlas "verifier: unclear"; audit `owner_questions`. Legacy first-stage unclears are only counted |
| A7 | Historical metric label | done | consumption/projects/second-brain/features/measure.md: 4,101 tokens per confirmed-correct verdict (2026-11-25); 3,802 labelled historical (correct-or-unclear). Note: the edit landed in commit b9e0e867 under a pull message (gaps file) |

## B. Owner state (Atlas -> store)
| # | Item | Status | Evidence |
|---|---|---|---|
| B1 | Live sync | done | review/atlas-pulls/2026-11-25/ (177 state, 23 proposals, export.json); commits 1d3bb9f1, 2cb87a87. Two new sign-offs of 2026-11-22; no decision sign-offs; no question answers; latest owner action 2026-11-22 |
| B2 | Pull only from a complete snapshot; refuse when anything is staged or an owned file is dirty; stage only what it wrote | done (r19-r20, fixture scope) | review/atlas-pulls/README.md; test_batch.py pull: cases |
| B3 | Owner answers: ledger, flat owner sources, honest changes and withdrawals, card snapshot meaning | done (r19-r20, fixture scope) | batch.py `pull_answers`; site/template.html `answerText`; test_batch.py answers cases; atlas_actions.mjs older-card case. No live answers exist yet |
| B4 | Decision sign-off storage: '/' in decision keys | done (r21, mock database) | site/template.html `dbId`/`fromDbId`; pull decodes '~'; test_batch.py decision-key case; atlas_actions.mjs mock that rejects '/'. Live database write untested |
| B5 | Effective coverage under the existing rule, distinct from direct signed text and from implementation results | done (r21, tested cases) | scripts/coverage.py, `./sb coverage`; test_coverage.py (10); lint governance consumer (test_lint_coverage.py, 4); Atlas parity on all 8,806 items with the real agreed.json and proposal decisions. Direct-only consumers are documented in coverage.py. Text protection for covered children is owner question C1 |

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
| D1 | One current example in second-brain's own consumption layer: purpose, agreed ideas, a design choice with its trade-off, implementation and check, measured result back | done except the measured feedback | consumption/projects/second-brain/features/repair-completion.md: six directly agreed ideas (home decisions proposed), choice, alternative, trade-off, change condition, check runs with revisions. Its measured feedback comes from E1's audit as a separate retrospective record, not E1's input |
| D2 | Stale active guidance | done | PROCESS.md theme list and home-decision step; features/workflow-gates.md; features/concept-atlas.md; root docs reconciled by the reviewer (69fc051d). concept-atlas "no disagree state" is still true |

## E. One meaningful real run
| # | Item | Status | Acceptance |
|---|---|---|---|
| E1 | A real snapshot-v1 batch through the active workflow on a meaningful source | prepared, unstarted (blocked on C2) | review/e1-runbook.md: b191 on sources/runs/exp-verifier-remeasure.md (never ingested; bears on independent-verifier, agreed). Unstarted: the runbook's lint preflight stops it before open while the 2 theme-cite-gate errors remain, so no resolver run is spent rediscovering them. No gate is dropped and no approval removed to get a green run |

## Outside current operation (explicit)
- Parallel lanes (scripts/workflows/lanes-ingest.js): inactive; the sandbox blocks worktrees; the full flow is not integration-tested.
- Proposed decisions, unanswered owner questions and the versioned sign-off bundle: not adopted.
- The nana-pi navigation study: closed (review/runs/exp-navigation/step3/RESULTS.md).

## Publication
- Atlas https://claude.ai/artifact/Mhf82dqFWad7Sg9HgoZ6aX: version 43 (1795634148-ef6a) from 189ef814, page tests 189/189 on that build; version 44 (1795634272-317d) from ad716b82, a content-only rebuild adding the D1 feature, with a focused check (the feature node with six governing links and its project; codec, saved-card wording and tooltip markers) and no browser-suite rerun. Both readbacks contain the local page verbatim. Existing database capability and access carried forward; private to the owner. No live answers or sign-offs were created.
- Version 45 (1795634516-ea37) from e44d6e45: context-only correction to the theme-cite-gate card (names the two uncited ideas behind the lint errors and the E1 dependency; question, ids and options unchanged; no answer recorded). Focused readback: local page verbatim, new context present, option wording unchanged.
- Version 46 (1795637512-3c4e) from 759f8677: Questions priority filter (owner request: too many questions). Only theme-cite-gate is blocking; Blocking is the default, All questions shows all nine blocking first. Tests: full browser run on this build 207/213, node exit 1, the only failure being the default-filter check placed after queue navigation (6 layouts); moved to first entry on a fresh page, focused rerun 6/6, node exit 0; reviewer's independent desktop and iPhone 13 probe exit 0. Readback contains the local page verbatim. Capabilities and access carried forward. No answer recorded; E1 unstarted.
- Version 47 (1795642553-5633) from cf089eb2 (buildCommit 13f99e29): C1 decision sign-off bundles, assessed-since-agreed labels, answer-accepted rewording, removed theme gates in force. Full browser run on this build 243/243, node exit 0; reviewer's independent desktop and phone probe (8,806-item parity, signing, replaced payload, withdrawal) exit 0. Readback contains the local page verbatim. Capabilities and access carried forward. No live approvals created.
