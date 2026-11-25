# Consumption layer

Use this layer to connect the brain to a concrete project. General rules and evidence stay in `concepts/`, `evidence/` and `decisions/`; project purposes, choices and implementation results live here.

The owner reads and signs decisions in the [Concept Atlas](https://claude.ai/artifact/Mhf82dqFWad7Sg9HgoZ6aX). The owner chose agreement-time coverage on 25 November: a decision sign-off binds to what was filed when agreed; later additions await audit. Implementation is in progress under `review/specs/c1-decision-signoff-bundle.md`. An explicit item-level choice continues to override inherited coverage. An agent's recommendation, a verifier's result and an owner's agreement are different records.

The Atlas database is the authority for owner state. `agreed.json` is a pulled cache, not a place for agents to create approvals. Direct agreement holds only for the signed text. Pull current state before ingest and before relying on approval for a project decision. The latest complete raw export in `review/atlas-pulls/2026-11-25-2/` contains 186 state records and 23 proposal records, including all nine owner-question answers of 25 November and no decision sign-offs. Answers were imported into the separate append-only ledger and owner sources; existing cached sign-offs were unchanged. Until newer state says otherwise, proposed decisions remain proposals. Existing direct idea agreements remain usable when their text matches.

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
| `review/owner-questions.json` | Pending owner choices, with recommendations kept distinct from answers |

`./sb decisions check` checks placement and decision-file structure. `./sb lint` checks store constraints and reports governance warnings. `./sb decisions rollup` summarizes recorded feature statuses. None of these establishes the quality of a product or proves a feature's behavioral claim.

The current self-application example is `projects/second-brain/features/repair-completion.md`: six directly agreed ideas lead to a concrete verification choice, its trade-off and executed checks. It remains partial because the real-run result and subsequent feedback are pending. Owner-answer import, shared repair-status evaluation, effective-coverage consumers and retrieval packets have passed scoped review. The Atlas previously passed 189 browser cases. The current content, including this example and the question priority filter, is published as version 46; served-content readback matches the local build. Questions defaults to Blocking; all nine questions were subsequently answered in the live Atlas. The filter passed independent desktop/phone interaction checks; the full-suite and corrected focused-test results are recorded in the completion checklist. The nine actual owner answers were read and imported; live decision-signature writes remain untested. The approved removal of theme admission gates is implemented and independent lint reports zero errors. The remaining answer implementations precede one real owner-answer ingest batch for E1; its measured feedback remains pending. Track the bounded work and current publication in `review/completion-checklist.md`, and acceptance limits in `review/codex-review/implementation-gaps.md`. An implementation test does not authorize changing the owner's sign-off policy.

`./sb build` generates the Atlas from the store. Publishing and pulling owner state are separate operations. `state.md` is historical and superseded.
