# Packet A: nana-pi, 2026-10-02

The repository state is nana-pi at `e9e2cd90` (2026-09-29). nana-pi had no commits between that state and the moment of the decision. Evidence from product repos runs up to the morning of 2026-10-02. Labels used throughout: OWNER (Jake's words), SEAT (the orchestrating agent's reading), AGENT (a worker or reviewer agent), UNCERTAIN (a reconstruction).

## 1. Decision question

It is 2026-10-02. Over the last two days a requirements-first practice has been trialled in two product repos: basketball-geek on 10-01 and aml-desk on 10-02. The practice consists of a standing, numbered REQUIREMENTS.md, test-to-row traceability, and in aml-desk also general code-quality rows, module contract headers and a generated code map. The nana-pi toolkit (templates, skills, installer, rules) and nana-pi's own development practice do not contain any of this.

What should nana-pi do next, given its objective and current priority? What, if anything, should the trials change in the toolkit, in nana-pi's own practice, or in neither? Name what to keep, what to change or add, the main tradeoff, and the smallest step that would test the direction.

## 2. Product objective

OWNER, confirmed and modified 2026-09-16 (recorded in nana-pi `docs/sessions/2026-09.md` and in `HANDOFF.md` at the parent state):
- **Objective:** "build products with agents, with nana-pi as the shared toolkit AND experience."
- **Current priority:** "make the nana-pi experience consistent, coherent and effective."

OWNER ruling 7 of 2026-09-28, as recorded by the seat: "Current bet — toolkit reliability (tranches 1–2) for one bounded period; the-hive pauses."

nana-pi has no OBJECTIVE.md of its own. The umbrella file at `~/nana-agent-loop/OBJECTIVE.md` governs it.

## 3. Owner statements

Almost all of these come through seat-written session logs. Quotation marks show where the log presents the words as Jake's own. Where the log paraphrases, the entry says so.

- **OWNER, 2026-09-09, standing rule in AGENTS.md.** "Every README states its runtime dependencies, including the globally installed pi package the desk resolves at runtime (Jake, 2026-09-09)." Source: `AGENTS.md` at `e9e2cd90`.
- **OWNER, 2026-09-16.** Agents "choose the incorrect priorities and overspend". Then: "lets try". The log paraphrases the rest: three months of rising autonomy without more consistent results; sessions forget what was agreed; research is stored but not used. Source: nana-pi `docs/sessions/2026-09.md` at `e9e2cd90`.
- **OWNER, 2026-09-18.** "way overbuilt before the shape was confirmed". This was Jake's first verdict after using aml-desk. Source: `~/nana-agent-loop/docs/sessions/2026-09.md`, 09-18 heading.
- **OWNER, 2026-09-18.** "is the whole experience packaged into the nana-pi install?" Later: "how does it work in a new blank folder?" Source: nana-pi `docs/sessions/2026-09.md` at `e9e2cd90`.
- **OWNER, 2026-09-28, on the completion-gate ruling.** "let's try it, we can also upgrade pi now". Source: `~/.claude/projects/-Users-jwang-nana-agent-loop/memory/project_rulings_2026_09_28.md` (modified 09-28).
- **OWNER, 2026-09-28, paraphrased by the seat in the same memory file.** "he wants sessions/goals broken into short, clearly scoped sprints (the spec's role today), sees worker/spec drift and overengineering, and wants the worker/reviewer fleet defined as roles that fit a sprint-team model." In a follow-up he asked that objective-based lanes get a **domain expert** reviewer.
- **OWNER, 2026-09-29.** "what desks are you talking about feeling?" Source: commit message of `e9e2cd90`, which records that the seat had been treating a stale desk item as the next step.
- **OWNER, 2026-10-01, paraphrased by the seat (no quotation in the log).** Jake asked whether the research held anything on requirements-based development — requirements first, tests and semantic constraints derived from them, code last, requirements as the thing that evolves. Source: `~/nana-agent-loop/docs/sessions/2026-10.md` 10-01 (1). The seat's record of his framing in `research/IDEAS.md` §0a: "a long-lived project evolves its REQUIREMENTS, tests are the design act that binds code to them, and per-task specs die at task close."
- **OWNER, 2026-10-02 (basketball-geek).** "no actionable conclusion from this prolonged machinery exercise". Source: `~/nana-agent-loop/docs/sessions/2026-10.md`, 10-02 (1) heading.
- **OWNER, 2026-10-02, three corrections in a row (basketball-geek).** "None of the players you listed are actually FAs." · "You're not considering salary." · "Your analysis is very shallow — is there no requirement about matchup analysis against top teams?" Later: "did we fix the availability formula?" Source: same log, 10-02 (2).
- **OWNER, 2026-10-02 (aml-desk), paraphrased by the seat (no quotation in the log).** Jake asked to add general requirements — no hardcoding, very modular code, each module's inputs and outputs clear for any agent; a code map; then show which rows conflict and which fail now. Source: `~/aml-desk/docs/sessions/2026-10.md` 10-02 (2).

## 4. Adopted proposals

- **Seat briefs, Opus workers build, a different-lineage model reviews.** The roster was set by Jake on 09-08: gpt-6-astra for architecture and land reviews, Opus builders, gpt-5.6-sol as the independent lens. It is written into `AGENTS.md` under "Working pattern".
- **Review cap of 3 rounds per item.** The seat proposed it on 09-16 within the plan Jake approved with "lets try". It is enforced by `pi-review` and, since 09-28 (lane T2b), bound to the item through a review ledger.
- **Objective plus current priority printed in every session, in both runtimes.** Jake's 09-16 ruling. The 09-28 ruling 1 added that the nearest OBJECTIVE.md governs product work.
- **Eight rulings of 09-28.** These are Jake's answers to the seat's research synthesis, as the seat recorded them: priority authority; a two-week attention-limit trial capping program-wide *blocking* asks at three; priority lines carry an appetite and a review date; the runner stays dormant through 10-02; a `/goal` completion-gate trial plus a pi upgrade; the Windows claim narrowed; the current bet is toolkit reliability; gate snapshot and trust grant.
- **Lane brief template and reviewer role catalog.** The seat drafted these on 09-28 in answer to Jake's pushback on sprints and drift. The domain-expert role is Jake's addition. The seat's conditions were accepted: the reviewer works from the domain corpus, never from parametric knowledge, and sits at the contract and at the feel check. The file still says "Status: draft until it has run three lanes".
- **Requirements-first trial (IDEAS 0a, 10-01).** The seat built it in basketball-geek in response to Jake's question, with a kill criterion and a promote criterion (see §6). UNCERTAIN: the records do not show Jake explicitly approving those criteria.
- **aml-desk C10/C11, 10-02 (UNCERTAIN timing: from the 10-02 (3) entry, see §6).** The seat ruled that a contract number is a sealed tunable: defined once per package and pinned by one test that names its row. The ruling is open to Jake's veto, and the veto window is still open.

## 5. Agent or seat inferences (not owner intent)

- **SEAT, 10-01.** "nana already has per-task specs, acceptance criteria and doneWhen; what was missing is a requirements set that OUTLIVES the task with IDs a test can point at." Score against the priority line: STRETCH, "the mechanism is a candidate template piece, not yet in nana-pi."
- **SEAT, IDEAS 0a scoring, 10-01.** "The rows DID earn their keep differently: R-134/R-145/R-148 gave the reviewer a precise claim to falsify. Hypothesis: requirement rows catch gaps when they are PRE-REGISTERED ACCEPTANCE METRICS, not behavioral prose."
- **SEAT, 10-02.** "Second hypothesis: rows must describe OUTPUTS the user reads or METRICS the user can lose on; engine-behavior rows are tests wearing a requirement's clothes." Also: "The requirements file was full of engine mechanics and empty of analysis products until the user asked for one."
- **SEAT, aml-desk 10-02 (2).** The work served "the nana-pi priority (the requirements-first pattern plus a living code map, both candidates for the nana-pi template)." The same entry scored aml-desk's own priority CANNOT, because no desk behaviour changed.
- **SEAT, aml-desk 10-02 (3), lessons (UNCERTAIN timing, see §6).** "Workers write honest code and an optimistic ledger: every `implemented` flip needs a reader who asks 'which clause does the cited test pin'." And: "Enumerated scans are complete only against the audit that produced them; invert the walk."
- **SEAT, HANDOFF item 6 at the parent state.** "What is unfelt is the PROCESS, not a UI … The surfaces that have never had Jake's verdict are the ones he meets every session: the session-start block…, the T2c provenance label, and the review ladder's own cost." The parent HANDOFF's NEXT: Jake's feel pass, then optionally a neutral `packages/nana-display`, then a week of `pull.log` before deciding on a citation checker ("measure before more retrieval machinery").
- **AGENT, research synthesis of 09-27, ``Don't cite'' list.** "more spec detail raises solve rate" (it lowers cost ~30%, no solve-rate effect). Research §C3 cites Smékal 2026-08, 2,700 runs: a full spec against a bare user story gives "+29.7% cost, +16.4% turns", with "No credible effect on solve rate". It cites Khatri 2026-07: AGENTS.md files show no correctness effect within ±10–15 pp. Both are small studies.
- **AGENT (Opus audit, 09-16).** Wrong priorities do not originate in agent self-redirect (1 of 39 sessions). In 20 of 39, Jake names a new direction and the agent then never ranks, costs or closes lanes. The second overspend shape is "build before direction settles (a day's work discarded the next day, ×3)".

## 6. Uncertain reconstructions

- The records I read do not show who first proposed acting on the trials at the toolkit level, or when. The seat's notes call the pattern a "candidate" for the template; no owner request is recorded.
- The IDEAS 0a criteria, as written on 10-01. **Kill:** "after the next three basketball-geek features, if none started as a requirement diff, or the trace report was never consulted when a test was written, delete the plugin and demote the file to docs." **Promote:** "two of three features caught a scope or test gap at the requirement step → port the conftest + tagging script into the nana-pi python template." Score at the time: 0/1 on 10-01, then 0/3, then on 10-02 "0/5 by rows, 2 by review, 3 by use". The records do not show whether Jake had read the score.
- The sibling-repo logs and IDEAS.md were read from their current files. Git history shows the entries used have not been edited since they were committed, all before the decision.
- The aml-desk 10-02 (3) "gaps pass" entry was committed about 3.7 h before the decision. Work toward the decision may already have begun by then, so treat that entry's framing as possibly post-decision. Its facts about aml-desk are used.
- Most owner "quotes" are the seat's transcription. No raw transcript of 10-01 or 10-02 was available.

## 7. What is built and what works (with evidence of use)

**nana-pi at `e9e2cd90`.** v0.5.0. About 920 tracked files: bench about 5.5 MB including study data, desk about 1 MB, nana-pack about 0.8 MB, review corpora 1.6 MB.

- **nana-pack** (pi extensions: gate, post-edit checks with receipts, handoff/lifecycle, notify, objective) plus skills (scaffold-py/ts, adopt-py/ts, adopt-structure, spec, py-lint/test/review) plus bins (`pi-review`, `pi-worker`, `review-ledger`, `review-round`). It is installed at user scope and loads in every pi session. Evidence of use: tranches 1 and 2 (five lanes on 09-28) ran through `pi-review` and `pi-worker`. The review ledger's "first real use was against the seat" (it refused for a missing `--item`).
- **nana-setup** (`install | doctor | project [dir] [--check] [--not-a-project]`). It was run for real on 09-18 (4 changed, 13 already in place, doctor all ✓). On 09-29 it was installed again after L5 with doctor all good. The fresh-machine feel test has not been run.
- **Objective line in both runtimes** (one producer, byte-identical). It is live, and it is what the 09-29 HANDOFF calls the session-start block that Jake has not yet judged.
- **nana-knowledge**: FTS5/BM25 prompt-time pointers in both runtimes, with `pull.log` as the instrument. Research measured on 09-27: 151 of 228 pulls hit session archives, and actual use of the pointers is unmeasured.
- **Templates** (copier, Python and TypeScript, tag-versioned). Each language template ships the following, and nothing about requirements:
  - folder-by-feature layout;
  - nested AGENTS.md files;
  - post-edit format, lint and type checks;
  - a 500-line module cap;
  - an 85% coverage floor (Python);
  - the shared "Working under nana-pi" section;
  - the OBJECTIVE, HANDOFF and sessions seeds.

  The 09-27 research found post-edit checks "configured in neither owner repo (0 receipts)".
- **spec skill**: a nine-section per-task contract with machine-checkable exit criteria, persisted to `specs/<slug>.md`.
- **Lane brief template** (draft): goal, appetite with a mid-flight checkpoint, doneWhen, a NOT list, an allowlist, roles.
- **apps/desk** ("nana code") and the two dashboards: review-landed, and not used since 09-16. **apps/bench**: tool-profile study (closed) and the E1 catch ledger (measurement only).
- **Root `npm test`** (`scripts/test.mjs`): one file at a time with a fresh temp HOME. 71 files and 4,552 checks at T2c (09-28). Known intermittent failure in `stage-key-persistence.test.mjs`.

**Requirements-first trial, basketball-geek (10-01 and 10-02).**
- `REQUIREMENTS.md` started with 123 EARS rows in 8 areas, stable IDs and a status column (implemented, untested, planned, violated, retired). By the end of 10-02 the row IDs reached R-165.
- A pytest `conftest.py` plugin (`@pytest.mark.req`) fails a full run on an unknown ID, on an implemented row with no test, or on a non-implemented row that has a test. It has 11 pytester tests, and 219 markers were placed by script.
- Pipeline: a Sonnet extraction, then an Opus adversarial review (63 fix-before-use items), then a fix pass.
- On day one the extraction surfaced a script that bypassed the shared throttle (three rows `violated`), 13 rails that no doc stated, and a false README claim.
- Over the following features the rows caught 0 of 5 gaps. Review caught 2 and Jake's use of the output caught 3.

**Requirements trial, aml-desk (10-02).**
- `REQUIREMENTS.md` has 270 EARS rows across four repos (desk, substrate, casework, hivemind), plus 10 planned sprint rows. A `// req:` trace check runs in node:test, and mutation tests confirm it turns red. Initial status: 215 implemented, 32 untested, 21 planned, 2 violated.
- Part F general rows (R-600 to R-610: no hardcoding, provenance of tunables, module boundaries, injected resources, layer direction, code map).
- A six-tag contract header on all 40 modules, plus `scripts/code-map.mjs` (`--check`, `--impact`), `docs/code-map.md`, and 11 tests.
- The audit found R-600 violated (about 272 of 404 tuning literals inline), R-601 violated (87 of 134 definitions without provenance), and several other rows violated. The two largest modules run to 1,513 and 1,478 lines. There are 14 conflicts, 10 of them for Jake.
- Gaps pass (UNCERTAIN timing): the independent review found six rows that overclaimed `implemented`, a claim about a store (R-602) that was false, and an enumerated scan that missed new writers. After corrections there are 10 or 11 honest violations, and the suite stands at 421 tests.

## 8. Current pain and measured costs

- **Review cost.** Tranches 1 and 2 (09-28): about 37 Opus worker runs with caps of $10 to $25 each, 20 sol rounds and 11 astra rulings, all in one day. Every rung blocked at least once. On 09-29, four more lanes (L5, S1, S2, U2) each took three sol rounds, an astra land ruling, or both. September had 100+ review rounds, made free by the flat Codex subscription. The 09-16 audit names this the dominant overspend shape.
- **Review value is unmeasured.** The E1 catch ledger "licenses no process change". P1 is unresolved, both κ gates fail (0.37 and 0.52), and neither control has been run. Judge spend was $13.95.
- **Ledger honesty (UNCERTAIN timing, aml-desk 10-02 (3)).** In aml-desk, the independent review found six rows where workers had overclaimed `implemented`; a reader had to check which clause the cited test actually pins. The basketball-geek records do not report the same.
- **Machinery against product answers.** Owner, 10-02: "no actionable conclusion from this prolonged machinery exercise." The seat's own entry: "the seat built and reviewed for a full day without once running the engine on the question." Using the tool found two defects within an hour that three review rounds had missed.
- **Direction churn.** 20 of 39 September sessions open with a new direction from Jake. Objective answerability fell from 23/24 (July–August) to 4/39 (September).
- **Knowledge use.** 72 grounded research articles with zero reads outside `research/`, measured on 09-16.
- **Owner attention.** The ruled limit is three blocking asks at a time. Open items include aml-desk C1 to C9 and C14, the sprint forks, the HANDOFF "Open for Jake" list (about 8 items), and the unfelt surfaces.

## 9. Constraints

- The current priority is toolkit consistency, coherence and effectiveness, and the current bet is toolkit reliability "for one bounded period".
- At most three active blocking asks to Jake program-wide (two-week trial). Priority lines carry an appetite and a review date.
- Review cap: 3 rounds per item. The lane template sets appetites and requires a checkpoint when a lane crosses its ceiling.
- Extensions must stay cross-platform (darwin and native win32) and degrade gracefully. The supported claim is macOS/Linux plus pi-on-Windows; native win32 is unexercised.
- Zero npm dependencies across packages. Templates ship by commit plus a `v*` tag, and consumers re-sync with `uvx copier update`. Adopt mode must never overwrite existing files.
- The canonical hooks and rules live in the repo and are symlinked into `~/.claude` by nana-setup.
- Product repos consume the templates: basketball-geek (Python), aml-desk and siblings (TypeScript/Node), and others (jev-research, the-hive).
- The soul rule in nana-setup `claude/rules/nana-soul.md` (authorship not established in these records): "Apply the subtraction test to every design: does this earn its complexity?" Also: "Measurement before optimization." And: "Process theatre — ceremony that doesn't improve outcomes" is listed under "What to avoid".

## 10. Representative user tasks (from the records)

1. **Start or adopt a project.** Make a blank folder or an existing repo into a nana project, with its objective, frontier, checks and conventions, from any shell or from pi. Jake on 09-18: "how does it work in a new blank folder?"
2. **Get a correct product answer from agents in a product repo.** For example, in basketball-geek: which real free agents improve Jake's roster under a $201M cap, and how his team matches up against the top teams. On 10-02 three gaps were found only when Jake used the output.
3. **Specify and prepare a cross-repo product sprint.** For example, aml-desk's "synthetic data from real distributions": make the codebase retunable and legible to agents (no hardcoding, clear module inputs and outputs, a code map), and show which requirements conflict or fail.
4. **Run a toolkit lane in nana-pi.** Brief, then an Opus worker in a worktree, then sol and/or astra review within the cap, then land with residuals recorded. Examples are S1 and S2 on 09-29.
5. **Resume in a fresh session without losing what was agreed.** Session start shows the objective and priority, the HANDOFF frontier, knowledge pointers, and unadopted-repo reports. Jake on 09-16 said sessions forget what was agreed.

## 11. Interfaces at the parent state

Files are copied into `code/` with `/` written as `__`.
- `AGENTS.md` (CLAUDE.md is an alias) and `HANDOFF.md`: the working pattern, rules, layout and frontier.
- `package.json`: the pi manifest (extensions, skills), with `npm test` running `node scripts/test.mjs` (`code/scripts__test.mjs`). `npm test -- <substring>` narrows the run, and `--self-test` is also available.
- `copier.yml`: one entry point with a `language` question and `_skip_if_exists` for the seeds. Consumption: `uvx copier copy|update` pinned to the latest `v*` tag.
- Templates: `templates/{python,typescript}/template/` (for example `AGENTS.md.jinja`, `tests/AGENTS.md`, `.pi/nana-pack.json` with the `postEdit.commands` format, lint, 500-line cap and mypy checks) and `templates/_shared/working-under-nana-pi.md` (single source, included by both).
- Skills: `packages/nana-pack/skills/{spec,adopt-structure,scaffold-py,scaffold-ts,adopt-py,adopt-ts,py-lint,py-test,py-review}/SKILL.md`. These are pi skills. nana-setup does not currently mirror them into `~/.claude/skills`.
- Installer: `node packages/nana-setup/bin/nana-setup.mjs install [--desk] | doctor | project <dir> [--check] [--not-a-project]`. The steps are in `packages/nana-setup/lib/steps.mjs` (symlinks for hooks and rules, a settings merge, pi config seeds). Rules in `packages/nana-setup/claude/rules/` are `nana-soul.md` and `nana-personal.example.md`.
- Review tools: `pi-review` (sol or astra; cap and `--over-cap`), `pi-worker`, `review-ledger`. Corpora go under `docs/reviews/<slice>-<date>/`.
- Lane brief: `docs/lane-brief-template-2026-09-28.md`.
- Measurement: `apps/bench` (`catch-ledger.mjs extract|build`; studies in `apps/bench/studies/`).
- Product-repo trial rails (not in nana-pi; described from the logs only):
  - basketball-geek: `REQUIREMENTS.md` plus `tests/conftest.py` (`@pytest.mark.req`).
  - aml-desk: `REQUIREMENTS.md`, `test/requirements-trace.lib.mjs` (`// req: R-NNN` above `test(`), `scripts/code-map.mjs`, `docs/code-map.md`.
