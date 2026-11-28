# Consumption layer

Use this layer to connect the brain to a concrete project. General rules and evidence stay in `concepts/`, `evidence/` and `decisions/`; project purposes, choices and implementation results live here.

The owner reads and signs decisions in the [Concept Atlas](https://claude.ai/artifact/Mhf82dqFWad7Sg9HgoZ6aX). The owner chose agreement-time coverage on 25 November, now implemented: a decision sign-off binds to the decision and item contents served when agreed. Later additions or changes remain visible as such until a passing batch audit supplies the required revision-bound fit judgments; that result is labelled assessed since agreement, not owner-signed. An explicit item-level choice overrides inherited coverage. The implementation and its limits are in `review/specs/c1-decision-signoff-bundle.md`. An agent's recommendation, a verifier's result and an owner's agreement are different records.

The Atlas database is the authority for owner state. `agreed.json` is a pulled cache, not a place for agents to create approvals. Direct agreement holds only for the signed text. Pull current state before ingest and before relying on approval for a project decision. The latest complete export is `review/atlas-pulls/2026-11-28-1/`: 259 state records and 95 proposal records, exported at 2026-11-28T00:19:20.391Z. The Review surface closeout added five decision agreements and its theme agreement, and refreshed agent-boundaries/3, verification/8 and evaluation/8 for reviewed item revisions or title citations. All other state records and every proposal were preserved. The exact content, recording and export checks are in `review/codex-review/review-surface-closeout-audit-2026-11-27.md`; earlier snapshots preserve previous signed versions.

All 72 decisions across eight themes now have valid, current agreement-time bundles. They were recorded under the owner's explicit authorization (`sources/owner/2026-11-25-walkthrough-recording-authorization.md`), after each exact walkthrough answer and independent review of the final text. The records use the page's own shape and bundles derived from the served build; no speculative or test agreement was created. The walkthrough is complete. This establishes the adopted policy and its scope, not that every implementation satisfies it or that the brain improves every project.

Explicit item choices retain precedence over decision coverage. All 12 READ records and prior explicit choices remain preserved; use `./sb coverage <slug>` to distinguish direct agreement, accepted rewording, inherited coverage and changed text for the current item. The local cache contains 250 records: 238 agreed and 12 read. Review surface has 29 unique bundled items, all effectively agreed. Theme agreement does not silently replace an item's explicit choice.

To use the brain for a project:

1. Read or create `projects/<project>/project.md` with its purpose and repository. Name the useful behavior the work must preserve and the outcome it is meant to improve. For a simplification, specify what still has to work after the cut; fewer files or a passing deletion check alone does not establish that.
2. Find the relevant design questions in `decisions/<theme>/`, then use `./sb find "<one specific design question>"` and `MAP.md` to locate candidate ideas. Read their statements, relevant evidence and limits. Select the few that actually decide something in this project. A search hit, a matching topic or a proposed decision is not an adopted requirement.
3. Record the concrete choice and its reason in the project layer. State which rules are agreed, which are proposed, what alternative was considered, and what result would change the choice. Keep task-specific details here. `applies.md` holds loose application notes until there is a concrete feature to check.
4. Create or update `projects/<project>/features/<slug>.md` using the existing feature format: `implemented_in` and `governed_by: [{concept, status, how, check}]`, with `met|partial|gap` per governing idea. Use `./sb coverage <slug>` to inspect direct agreement, inherited decision coverage and effective state separately. Cite the precise idea, even when its home decision supplied the question. Tie each check to observable behavior and inspect the implementation it names.
5. Run the checks appropriate to the change. Record the command or procedure, result, tested revision and durable evidence path in the feature record or a linked review record. A script path or a `met` label alone is a claim about a check, not proof that it ran. Keep untested paths, uncertainty and remaining gaps explicit. Recheck affected claims when their implementation or governing text changes.
6. Feed a reusable observation back through the normal ingest process. A controlled own-run record follows `RUNS.md`; an already completed observation is labelled retrospective, never retroactively preregistered. Preserve its setting, sample, failures and limits. A result from one project can inform a general rule without proving that every project benefits.

The relevant files are:

| Record | Purpose |
|---|---|
| `project.md` | The project's purpose, repository and current status |
| `features/*.md` | A concrete capability, its governing ideas and implementation checks |
| `applies.md` | Application notes not yet embodied in a feature |
| `agreed.json` | Cached owner state from the Atlas |
| `review/owner-questions.json` | Question cards, with recommendations kept distinct from saved owner answers |

`./sb decisions check` checks placement and decision-file structure. `./sb lint` checks store constraints and reports governance warnings. `./sb decisions rollup` summarizes recorded feature statuses. None of these establishes the quality of a product or proves a feature's behavioral claim.

The current self-application example is `projects/second-brain/features/repair-completion.md`: six directly agreed ideas lead to a concrete verification choice, its trade-off and executed checks. The real owner-answer batch b191 passed the actual audit, independently reproduced by the reviewer: 11 material judgments, one support error repaired, both final obligations resolved and no unresolved owner questions. Its original failed attempt, amendments and raw review outputs are preserved; its measured feedback is a separate retrospective record. This demonstrates one process path, not general accuracy, efficiency or product quality.

Owner-answer import, agreement-time coverage, repair completion and retrieval packets have passed scoped review. The live decision-agreement branch is exercised by all 72 decisions with current bundles, including the three Review surface closeout refreshes; effective coverage respects explicit choices. Assessed-addition promotion has not been exercised and remains fixture-tested. Questions defaults to Blocking, and all nine current cards have saved owner answers. The owner-approved removal of theme admission gates retains link integrity and direct signed-text checks. Current publication, served-content readback and test receipts are in `review/completion-checklist.md`; remaining enforcement and validation limits are in `review/codex-review/implementation-gaps.md`. The walkthrough reviews policy and check consistency; it does not prove deployed runtime controls. The workflow still relies on the orchestrator to invoke the actual audit.

`./sb build` generates the Atlas from the store. Publishing and pulling owner state are separate operations. `state.md` is historical and superseded.
