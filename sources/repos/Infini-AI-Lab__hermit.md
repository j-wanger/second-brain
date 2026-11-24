---
repo: Infini-AI-Lab__hermit
url: https://github.com/Infini-AI-Lab/hermit
commit: 9681c3d49e2305808bb34f5ca884e6ac3c1d0864
studied: 2026-11-16
deepened: 2026-11-16
files_read: [README.md, CHANGELOG.md, docs/methods/mwm.md, docs/framework/adapter-manifest.md, examples/officeqa/README.md, examples/clbench_database/README.md, examples/servelearnbench/README.md, examples/officeqa/skillopt/adapter/.hermit/CARD.md, hermit/agent/evolver/methods/mwm/materials/patterns/tools/windowed-output/CARD.md, hermit/trainer/trainer.py, hermit/spec.py, hermit/hosts/codex.py, hermit/agent/evolver/methods/mwm/materials/core.md, hermit/agent/evolver/methods/mwm/materials/agenda.md, hermit/agent/evolver/methods/mwm/materials/patterns/README.md, hermit/agent/evolver/methods/mwm/materials/patterns/DECIDE.md, hermit/agent/evolver/methods/mwm/materials/patterns/tools/return-echo/CARD.md, hermit/agent/evolver/methods/mwm/materials/patterns/tools/preflight-checklist/CARD.md, hermit/agent/evolver/methods/mwm/materials/patterns/subagents/verifier-delegate/CARD.md, hermit/agent/evolver/methods/mwm/materials/patterns/subagents/attached-delegation/CARD.md, hermit/agent/evolver/methods/mwm/materials/patterns/tools/stateful-batch-planner/CARD.md, hermit/agent/evolver/methods/mwm/materials/patterns/tools/raw-input-classifier/CARD.md, hermit/agent/evolver/methods/mwm/materials/skills/failure-discipline/SKILL.md, hermit/agent/evolver/methods/mwm/materials/skills/curate-brief/SKILL.md, hermit/agent/evolver/methods/mwm/materials/skills/audit-consumption-path/SKILL.md, hermit/agent/evolver/methods/mwm/materials/skills/decide-executable/SKILL.md, hermit/agent/evolver/methods/mwm/materials/skills/decide-executable/references/two-decisions.md, hermit/agent/evolver/methods/mwm/materials/skills/create-subagent/SKILL.md, hermit/agent/evolver/methods/mwm/materials/skills/author-tool/SKILL.md, hermit/agent/evolver/methods/mwm/materials/skills/keep-journal/SKILL.md, hermit/adapter/templates/mwm/mwm_core/brief.py, hermit/adapter/templates/mwm/mwm_core/sandbox.py, hermit/adapter/templates/mwm/mwm_core/wm_tools.py, hermit/adapter/templates/mwm/mwm_core/staleness.py, docs/methods/harness2.md, docs/methods/reharness.md, docs/methods/continual_harness.md, docs/methods/meta_harness_adapter.md, examples/clbench_poker/README.md, examples/lean_swarm/README.md, hermit/agent/evolver/methods/reharness/evolver.py, hermit/agent/evolver/methods/meta_harness_adapter/evolver.py]
---
A framework for training, evaluating and deploying "harness adapters": an external, learnable layer (instructions, skills, memory, tools, sub-agent logic) that adapts a black-box agent harness and model to new tasks, with several harness-evolution methods (GEPA, SkillOpt, ACE, ReHarness, MWM, Harness², Meta-Harness Adapter) behind one Trainer.

## Items

### 1. instance: Learn in an external adapter layer (context, skills, tools, memory) deployed through the host's extension points, leaving the harness and model fixed, so learned changes survive closed harnesses and transfer across hosts (unmeasured)
file: `README.md`
> A **harness adapter** is a **trainable external harness** (like a plugin with built-in training support). Just as a **model adapter** adapts a model, a harness adapter adapts an existing agent to new scenarios **without modifying its original harness or model.**

### 2. finding: On OfficeQA (172 test questions, GLM 5.3 Flash), adapter evolution lifts accuracy from 0.541 (no skill) and 0.576 (initial skill) to 0.580 GEPA, 0.600 SkillOpt, 0.634 ReHarness and Continual Harness, 0.640 Meta-Harness Adapter, 0.651 Harness²
file: `examples/officeqa/README.md`
> <tr><td>no skill</td><td>0.541</td><td>0.308</td></tr>
> <tr><td>initial skill</td><td>0.576</td><td>0.360</td></tr>
> <tr><td><b>GEPA</b></td><td>0.580</td><td>0.600</td></tr>
> <tr><td><b>SkillOpt</b></td><td>0.600</td><td>0.546</td></tr>
> <tr><td><b>Meta-Harness Adapter</b></td><td>0.640</td><td>not run</td></tr>
> <tr><td><b>Continual Harness</b></td><td>0.634</td><td>0.477</td></tr>
> <tr><td><b>ReHarness</b></td><td>0.634</td><td>0.517</td></tr>
> <tr><td><b>Harness²</b></td><td>0.651</td><td>0.611</td></tr>
file: `examples/officeqa/README.md`
>   the fixed final adapter on 172 test questions. Accuracies are means of four independent trainings, with one
>   evaluation pass per final adapter. Configs: [`gepa/run_codex_flash.yaml`](gepa/run_codex_flash.yaml) and
file: `examples/officeqa/README.md`
> Agent and learner: GLM 5.3 Flash or GPT-5.6-Luna (reasoning effort medium), with Codex CLI 0.162.0 or 0.164.0 and one
limits: one pass over 172 questions; GEPA/SkillOpt means of four trainings, Meta-Harness Adapter one training; Continual Harness and Harness² are test-streaming scores measured during adaptation, not on a held-out split; ReHarness stream paired vs initial skill +5.8 points with 95% interval [−1.2, +13.4].

### 3. finding: With GPT-5.6-Luna, every method's gain over no skill is almost all answer form: the share of answers with the right value stays 0.66–0.71 in every cell
file: `examples/officeqa/README.md`
> and gains more from every method, most from GEPA, SkillOpt and Harness², and almost all of the gain is the answer's
> form: a check of every answer finds the share with the right value at 0.66–0.71 in every cell of the column. What
file: `examples/officeqa/README.md`
> Agent and learner: GLM 5.3 Flash or GPT-5.6-Luna (reasoning effort medium), with Codex CLI 0.162.0 or 0.164.0 and one
limits: OfficeQA, exact-match scoring, one pass; same protocol as the GLM column with only the model changed.

### 4. finding: On CL-Bench database exploration (40-question stream with schema drift), MWM world-model adapter scores 0.795 and ReHarness reflection bank 0.780 vs 0.400 stateless, 0.580 ICL, 0.470 prompt-only rewriting
file: `examples/clbench_database/README.md`
> | stateless: no memory, clbench's own baseline | 0.400 |
> | ICL: clbench's in-context baseline | 0.580 |
> | **prompt-only** (`prompt_only/`) | 0.470 |
> | **MWM** (`mwm/`) | 0.795 |
> | **ReHarness** (`reharness/`) | 0.780 |
file: `examples/clbench_database/README.md`
> Host: GLM 5.3 Flash (reasoning effort high), unlimited queries, five orders of the stream, one run per order.
file: `examples/clbench_database/README.md`
> The `database_exploration` venue of [CL-Bench](https://github.com/pgasawa/continual-learning-bench) ([site](https://continual-learning-bench.com/), [paper](https://arxiv.org/abs/2606.05661)): a stream of 40 questions about an undocumented SQLite database whose
limits: five stream orders, one run per order; GLM 5.3 Flash; no paired differences because stateless and ICL rows are clbench's own systems; ReHarness per-order sd 0.041.

### 5. finding: On ServeLearnBench retail_l3 (hidden policy that changes across windows), MWM reaches 45.3 on hidden-policy tests vs 18.8 prompt-only, 28.7 best leaderboard method, 4.5 no learning and 89.2 oracle
file: `examples/servelearnbench/README.md`
> | Blind (leaderboard: no learning) | 4.5 | 94.3 |
file: `examples/servelearnbench/README.md`
> | CH (leaderboard) | 28.7 | 92.0 |
> | **prompt-only** (`prompt_only/`) | 18.8 | 97.1 |
> | **MWM** (`mwm/`) | 45.3 | 98.4 |
> | Oracle (leaderboard: the policy given) | 89.2 | 95.5 |
file: `examples/servelearnbench/README.md`
> retail_l3: 624 serving requests in 8 windows, 537 held-out tests. Host: GLM 5.3 Flash (reasoning effort high),
> the benchmark's own loop and budgets. H is the benchmark's score on the tests that need the hidden policy, F on
> the fully specified ones; one run each.
limits: one run each; leaderboard rows are the benchmark's published numbers, not rerun here; GLM 5.3 Flash only.

### 6. technique: Deployment refuses an AGENTS.md larger than Codex's project_doc_max_bytes (32 KiB default) instead of letting Codex silently truncate the learned context
file: `CHANGELOG.md`
> - The Codex deployment refuses an `AGENTS.md` longer than Codex reads (`project_doc_max_bytes`, 32 KiB unless set),
>   which Codex would cut without a word; `hermit deploy --context-limit` and the agent's `project_doc_max_bytes` set
file: `hermit/hosts/codex.py`
>     check_context_size(context_path, context_text, context_limit, "Codex's project_doc_max_bytes")

### 7. technique: The learner (Evolver) may not edit the adapter's own metadata and limits; a spec check flags any change under .hermit/ and repair restores it from the template root, so an adapter cannot loosen its own constraints
file: `hermit/spec.py`
>             issues.append(Issue(rel, 1, "metadata file is missing: .hermit/ is not the learner's to change"))
file: `hermit/spec.py`
>             issues.append(Issue(rel, 1, "metadata file was changed: .hermit/ is not the learner's to change"))
file: `docs/framework/adapter-manifest.md`
> parent). Because `structure` and `check` are always read from the template root, an adapter cannot loosen its own

### 8. technique: The Trainer warns (never blocks) on settings that undermine trust in a self-improvement run: unsandboxed Evolver, inherited env keys, open network, and validation data given to the learner that may hold answers
file: `hermit/trainer/trainer.py`
>     if not d["sandbox"]["enabled"]:
>         out.append("sandbox.enabled is false: what the Evolver starts runs unconfined; it can read anything on this "
>                    "machine, including the test split, and reach the network.")
file: `hermit/trainer/trainer.py`
>     if val_given and d["data"].get("val"):
>         out.append("validation data is given to the Evolver with whatever it contains; if it contains answers, the "
>                    "Evolver may overfit to the validation split.")

### 9. idea: When one broad tool return floods context and evicts working state, make the tool ration its own output (paging with a hard cap and a "narrow or next page" hint); asking the agent to request less does not hold over long interactions
file: `hermit/agent/evolver/methods/mwm/materials/patterns/tools/windowed-output/CARD.md`
> Evidence shows a single tool return dominating the context — a full-file
> read, an unanchored search — after which the actor forgets earlier
> commitments or re-asks settled questions. The volume was legal but
> ruinous. The fix makes the TOOL ration its own output; asking the actor
> to request less does not survive long interactions.

### 10. technique: A context budget stated only in the prompt drifted (briefs reached 30,170 chars against a promised 30000 cap), so the cap is now enforced where the text is served: truncated with a visible seam, the file left for the learner to trim.
file: `hermit/adapter/templates/mwm/mwm_core/brief.py`
> For four generations the contract said "Budget 30000 chars, truncated
> past that" while nothing measured or cut anything — v90 briefs drifted
> to 30,170 chars against a promise with no enforcement behind it. The
> budget is now real at the point of consumption: the venue serves the
file: `hermit/adapter/templates/mwm/mwm_core/brief.py`
> CAP = 30000

### 11. finding: Learner-built tools can hurt the acting agent invisibly: episodes that called a meta-agent-built tool scored 55–77% against 86–100% for episodes that read memory, because a wrong branch in a tool is invisible to the host that obeys it.
file: `hermit/adapter/templates/mwm/mwm_core/sandbox.py`
> ours could not — a meta-built tool was the only way a computation reached
> a host, and a wrong branch in such a tool was invisible to the host that
> obeyed it (measured 2026-09-15, banking b4: episodes that called a
> meta-built tool scored 55–77% against 86–100% for those that read
> memory). This channel changes none of that layer; it gives the host its
limits: one venue (banking) and one block (b4), single measurement date; episode counts not stated; observational (episodes self-select into calling the tool).

### 12. technique: Two-channel memory delivery: push a catalog of one authored brief line per entry (≤300 chars, up to 100 entries, most recently edited first by git commit time) into context, and pull a full entry by id on demand; editing an entry is the priority knob.
file: `hermit/adapter/templates/mwm/mwm_core/wm_tools.py`
>   PUSH — a snapshot catalog of the whole memory: every entry's id and its
>   authored `brief:` line (up to CATALOG_MAX_ENTRIES, most recently edited
>   first), injected into the host's context. It carries existence and
>   outline, never the knowledge itself, so its cost is bounded.
file: `hermit/adapter/templates/mwm/mwm_core/wm_tools.py`
> CATALOG_MAX_ENTRIES = 100
> BRIEF_MAX_CHARS = 300
file: `hermit/adapter/templates/mwm/mwm_core/wm_tools.py`
>     """Ordering key for the catalog: the file's last git commit time,
>     falling back to filesystem mtime for uncommitted edits. Editing an
>     entry — its brief line included — bumps it toward the catalog's top,
>     which is the learner's priority knob."""

### 13. technique: Learned memory entries carry a last_confirmed_t stamp bumped only on re-verification, never on edit; the wrapper lists entries unconfirmed for over 40% of the run so staleness is treated as risk.
file: `hermit/agent/evolver/methods/mwm/materials/core.md`
> - The environment may be non-stationary: hold every fact as a fact-AT-a-time.
>   A claim confirmed early is not knowledge later — it is a candidate. Track
>   `last_confirmed_t` honestly; treat staleness as risk, not safety.
file: `hermit/agent/evolver/methods/mwm/materials/agenda.md`
>    Nothing computes expiry for you, so a stamp is only as honest as the
>    session that set it: bump it when you RE-VERIFIED the content, never
>    because you edited the file. Revise, demote (keep old values and their
file: `hermit/adapter/templates/mwm/mwm_core/staleness.py`
> OLD_TICKS_FRAC = 0.4      # "old" = last confirmed more than 40% of the run ago

### 14. idea: Admit to learned memory only claims checkable against the environment, never advice about how a model should behave; and record what is unknown as one hypothesis per quantity, so a verdict on one quantity does not void a whole rule.
file: `hermit/agent/evolver/methods/mwm/materials/core.md`
> - Admission criterion: something belongs here only if its correctness can be
>   judged against the ENVIRONMENT alone. Facts about the environment: yes.
>   Advice about how some model should behave: no. Never mention host models.
file: `hermit/agent/evolver/methods/mwm/materials/core.md`
>   Not a rule. "Above threshold X, action A with outcome R" is three
>   quantities and a rule; as hypotheses it is three files — the
>   threshold's bracket, the action above it, the outcome above it — so
>   that a verdict on one says nothing about the other two.

### 15. idea: A failure refutes only the submitted action in the observed state: list every reading it is consistent with, keep the survivors, and separate "the entry was wrong", "the environment moved" and "the host mis-executed" before editing memory.
file: `hermit/agent/evolver/methods/mwm/materials/skills/failure-discipline/SKILL.md`
> A failed episode refutes exactly the ACTION SUBMITTED in exactly the
> STATE OBSERVED, and nothing wider. If the environment grades pass/fail,
file: `hermit/agent/evolver/methods/mwm/materials/skills/failure-discipline/SKILL.md`
> 2. Write down the bound the failure actually established — which reading
>    is excluded, in which state — and the readings that survive, as a
>    candidate set in the entry. Writing "X is never right" from a handful of
>    zeros is a collapse the evidence never forced.
file: `hermit/agent/evolver/methods/mwm/materials/skills/failure-discipline/SKILL.md`
> Before rewriting the entry a failure implicates, separate three shapes:
> the entry was wrong; the entry was right and the environment has moved
> since it was confirmed; the host had the right entry and mis-executed
> it. Only the first two are facts about the environment, and only they

### 16. idea: A deployed rule silences its own counter-evidence: once agents obey a prohibition the forbidden action stops being tried, so silence after deployment is not confirmation.
file: `hermit/agent/evolver/methods/mwm/materials/skills/failure-discipline/SKILL.md`
> Once a rule reaches the hosts — in the briefing or compiled into a tool
> — they act on it, so the actions the rule forbids stop being tried, and
> the evidence that could refute it stops being produced. Silence after
> deployment is NOT confirmation. For any rule that forbids an action,

### 17. idea: Keep uncertainty in the memory store but serve the acting agent a labelled working default; exporting "unresolved" turns the learner's uncertainty into the agent's coin flip.
file: `hermit/agent/evolver/methods/mwm/materials/skills/failure-discipline/SKILL.md`
> An entry may honestly say that a reading is unresolved; the briefing may
> not stop there. Where the evidence favours one reading, every rule a host
> must act on ships a WORKING DEFAULT — that reading — labelled as working,
> while the entry carries what is still open and the surviving alternatives.
> Exporting "unresolved" to the hosts converts your uncertainty into their
> coin flip: a briefing that leaves a choice open makes hosts guess between

### 18. idea: Learned rules need explicit exclusion scopes: a rule that fixes hard cases but does not say where it must not fire is applied to cases already handled correctly and pays back its gains.
file: `hermit/agent/evolver/methods/mwm/materials/core.md`
> 2. **A claim that changes behaviour on episodes ALREADY handled correctly is a
>    liability.** Where most episodes need no special knowledge, a claim whose
>    scope does not say where it must NOT fire will be applied there too.

### 19. idea: Agents execute every sentence they read, hedges included ("do not assume X" reads as a ban on X), so context text should state evidence, not advice; and a briefing tightened for its own sake silently loses routes, so evict to a store instead of compressing.
file: `hermit/agent/evolver/methods/mwm/materials/skills/curate-brief/SKILL.md`
> it knows. Budget ~30000 chars. It also means hosts tend to execute every
> sentence they read, hedges included — "do not assume X" reads to a host
> as a prohibition on X.
file: `hermit/agent/evolver/methods/mwm/materials/skills/curate-brief/SKILL.md`
> the turns a host would burn rediscovering it. Compression bias is real — a
> briefing that keeps getting tightened for its own sake loses old routes
> without anyone deciding to evict them; the fix is eviction to /world-model,
> not tighter prose.

### 20. idea: Do not rely on an agent pulling from an optional channel: most will never ask, so the pushed context must carry the load on its own.
file: `hermit/agent/evolver/methods/mwm/materials/core.md`
> 4. **Do not assume a host will ask.** Suppose hosts are given an optional
>    channel back to the world model: most will never use it, and anything that
>    only works if someone asks does not work for those. The briefing must
>    carry the load on its own.

### 21. instance: Learner session memory split by lifecycle: a rolling journal (last five entries in full, older ones collapse to a digest line) and a never-rolling docket of open investigations, so open questions do not roll away and get paid for twice. (unmeasured)
file: `hermit/agent/evolver/methods/mwm/materials/skills/keep-journal/SKILL.md`
> needs to stay findable. What is still UNSETTLED must stay in front of
> you until it settles — if open questions live inside session entries,
> they roll into one-line digests with the entries, the archive is rarely
> read back, and the same wrong reading gets paid for twice. So:
file: `hermit/agent/evolver/methods/mwm/materials/skills/keep-journal/SKILL.md`
> - `meta/journal.md` — the RECORD. Rolls: only the last five entries
>   stay in full, older ones collapse to their Digest line.
> - `meta/cases/` — the DOCKET. Never rolls: one file per open
>   investigation, in front of every session until you delete it.

### 22. idea: Choose the form of learned knowledge by its specification: exact input-to-output work becomes a tested tool, multi-step judgement a sub-agent, and knowledge whose definition of correct keeps moving stays dated prose; a tool returns a negative verdict as a value and raises only when it could not run.
file: `hermit/agent/evolver/methods/mwm/materials/skills/decide-executable/SKILL.md`
> Counter-shape: knowledge whose CONTRACT drifts (what "correct" means keeps
> moving) stays prose, dated. The litmus for tool vs delegate: write the steps
> as a script — a step that reads "look at it and decide" needs a model.
file: `hermit/agent/evolver/methods/mwm/materials/core.md`
>   re-executed by a reader every time and gets it wrong sometimes; the same
>   formula as a tested program is right every time.
file: `hermit/agent/evolver/methods/mwm/materials/skills/author-tool/SKILL.md`
> not by a human. A negative verdict is a value in the result ("valid":
> false, with the reason); an exception is reserved for "could not run",
> so the caller can tell an answer from a breakage.

### 23. instance: Learned tools carry a repair counter; on the third repair the tool is deleted with every briefing line that routes to it and its content goes back into prose. (unmeasured)
file: `hermit/agent/evolver/methods/mwm/materials/agenda.md`
>    A tool was WRONG when an episode failed because of what it returned.
>    Each time, repair it and add one to the `repairs:` line of its
>    TOOL.md. The third time, delete it instead — its directory, and every
>    briefing line that sends hosts to it — and put what it encoded back
>    into prose, with one journal line saying so.

### 24. idea: Match mechanism strength to failure cost and certainty: a fact in text is weaker than a callable tool, which is weaker than a tool the context routes to for a named situation; route from the observed failure shape before building.
file: `hermit/agent/evolver/methods/mwm/materials/patterns/DECIDE.md`
> Mechanisms differ in how much they constrain the actor: a fact in text <
> a tool the actor may call < a tool the briefing routes to for a named
> situation. Nothing here can interpose itself before the actor's own
> actions or refuse to let it proceed — the actor calls what it chooses.
> Stronger is not better — it is more expensive to build and to be wrong
> with. Match strength to how costly the failure is and how certain you
> are of the rule.

### 25. idea: When early state stops influencing late decisions in long interactions, append a compact state echo (open items, counts, last action) to every tool return, rendered fresh at return time; advice to re-read a worksheet decays.
file: `hermit/agent/evolver/methods/mwm/materials/patterns/tools/return-echo/CARD.md`
> early — an open item forgotten, a count misremembered — while the true
> state sat in a file nobody re-read. Advice to "check the worksheet"
> decays; state that arrives unasked, riding the output of whatever
> tool was called anyway, does not.
file: `hermit/agent/evolver/methods/mwm/materials/patterns/tools/return-echo/CARD.md`
> render_echo(worksheet) -> <= 6 lines: open items (ids), counts,
>                           last action taken

### 26. idea: Gate irreversible actions with a preflight tool holding per-action prerequisite lists in code, where every failure mode (unparseable facts, unknown action) resolves to NO-GO.
file: `hermit/agent/evolver/methods/mwm/materials/patterns/tools/preflight-checklist/CARD.md`
> Three commitments: every failure mode resolves to NO-GO; the GO line
> names what was checked, so a stale checklist is visible; the gate reads
> supplied facts, never gathers them — cheap enough to run every time.

### 27. idea: When late decisions in long interactions go wrong and same-context re-checks keep agreeing, delegate verification to a sub-agent that never saw the host's reasoning and answers in one parseable verdict line.
file: `hermit/agent/evolver/methods/mwm/materials/patterns/subagents/verifier-delegate/CARD.md`
> when: decisions made late in long interactions are wrong more often than early ones, and re-checking within the same conversation keeps agreeing with them
file: `hermit/agent/evolver/methods/mwm/materials/patterns/subagents/verifier-delegate/CARD.md`
> Before the step, the host delegates: a sub-agent that has not seen the
> host's reasoning re-derives the decision from the raw material in the
> task text (requester's words, tool outputs verbatim) and from what it
> can check in the environment itself, and answers in ONE
> machine-parseable line:

### 28. idea: Delegated sub-tasks should carry raw material verbatim rather than a retelling, and the sub-agent should trust the attachment over the retelling and report contradictions instead of resolving them silently.
file: `hermit/agent/evolver/methods/mwm/materials/patterns/subagents/attached-delegation/CARD.md`
> 1. trust the attached material over any retelling in the task text;
> 2. if the task statement contradicts the attachments, report the
>    contradiction instead of silently resolving it.
file: `hermit/agent/evolver/methods/mwm/materials/patterns/subagents/attached-delegation/CARD.md`
> Attach sources verbatim — the requester's exact words, tool outputs as
> printed — never a summary of them. Where the sub-agent can reach the

### 29. idea: Move classification and running arithmetic out of the model's head into tools: a strict-grammar classifier that refuses paraphrased records, and an ordered batch planner whose accepted lines carry copy-ready write arguments.
file: `hermit/agent/evolver/methods/mwm/materials/patterns/tools/raw-input-classifier/CARD.md`
> Two design rules: (1) the grammar is strict enough that a retyped or
> paraphrased row cannot pass as data; (2) every verdict carries its
> reason, so a wrong parameter shows up in the output, not in silence.
file: `hermit/agent/evolver/methods/mwm/materials/patterns/tools/stateful-batch-planner/CARD.md`
> Accepted lines carry copy-ready write arguments — the actor
> transcribes, never re-derives; `used=n/limit` makes each verdict
> auditable alone.

### 30. instance: The learner ends every session with a mechanical audit that every path, link, address and advertised tool in the agent's context exists and passes its test, removing any promise the reader cannot reach. (unmeasured)
file: `hermit/agent/evolver/methods/mwm/materials/skills/audit-consumption-path/SKILL.md`
> The defect class this exists for: describing something the reader cannot
> reach. Examples: a briefing pointing at a directory that is not mounted
file: `hermit/agent/evolver/methods/mwm/materials/skills/audit-consumption-path/SKILL.md`
> If a check fails, fix it or remove the promise. Do not end the session with a
> known dangling reference.

### 31. technique: ReHarness reflection memory: retrieve the top-k reflections for the new input, revise each retrieved one from its own source trajectory with the new trajectory as feedback, then write a new reflection using the revised ones as demonstrations.
file: `hermit/agent/evolver/methods/reharness/evolver.py`
> 2. Backward revision (Eq. 2), here: R'_i = pi_R(R_i, tau_i; tau_t) for every i in I_t, each independently, with the
>    paper's RevisionAgent prompt: the source trajectory tau_i (kept in the Training State) is the sole source of
>    content, the new trajectory tau_t only feedback. The revised texts replace the retrieved ones; the rest of the
>    bank is untouched (h'_t).

### 32. finding: Revised reflection memories grow: on a 40-question CL-Bench stream reflections reached about 7 K characters each (longest 21 K), so five retrieved add about 35 K characters (38 K in the last quarter) to the agent's context; about 3 % of replies were not the requested JSON.
file: `docs/methods/reharness.md`
> For planning, the CL-Bench database runs with GLM 5.3 Flash (reasoning effort high; 40 questions per stream): a step
> took about a minute, about 40 seconds of it the learner's five revisions and one reflection side by side, at about
> USD 0.011 per step at the backend's prices; reflections grew under revision to about 7 K characters each on
> average after the stream (the longest 21 K), so the five retrieved ones add about 35 K characters to the decision
> agent's context on average over the stream (38 K over its last quarter). About 3 % of the agents' replies were not
> the JSON asked for at the first attempt.
limits: GLM 5.3 Flash, CL-Bench database venue, 40 questions per stream; stated as planning figures.

### 33. finding: Label-free trajectory refinement misses errors that leave clean trajectories: with the stronger model, Continual Harness without verdicts scored 0.477 vs 0.390 initial and 0.611 for Harness², because that model's errors are mostly answer form; with the Flash model it scored 0.634 vs 0.651 at about a quarter of the cost.
file: `docs/methods/continual_harness.md`
> 0.477 against 0.390 for the initial skill (+8.7 [+1.7, +15.7]) and 0.611 for Harness² (−13.4 [−20.3, −6.4]): what
> that model gets wrong is mostly the answer's form, which leaves a clean trajectory, so without the verdict the
> Refiner has little to see.
file: `docs/methods/continual_harness.md`
> the same order as the Harness² stream it scores 0.634, against 0.576 for the initial skill it starts from (+5.8
> [−1.2, +12.8] paired) and 0.651 for Harness² (−1.7 [−7.6, +4.1]), at about a quarter of Harness²'s cost
limits: OfficeQA 172 test questions as one stream, one run per configuration; paired intervals as given; the Luna run is on a ChatGPT login.

### 34. finding: On CL-Bench exploitable poker (opponent strategy changes along the stream), the MWM world-model adapter wins 3.08 bb/hand vs 2.51 for in-context learning, 1.76 stateless and 1.65 for prompt-only rewriting.
file: `examples/clbench_poker/README.md`
> | stateless: no memory, clbench's own baseline | 1.76 |
> | ICL: clbench's in-context baseline | 2.51 |
> | **prompt-only** (`prompt_only/`) | 1.65 |
> | **MWM** (`mwm/`) | 3.08 |
file: `examples/clbench_poker/README.md`
> Host: GLM 5.3 Flash (reasoning effort high), five orders of the stream, one run per order.
limits: five stream orders, one run per order; GLM 5.3 Flash; ReHarness has no reported number on this venue; baselines are clbench's own systems.

### 35. technique: Proposer search guards against a proposer that can write its own state: each stored candidate's files are digested, and one changed after storage is marked tampered and never evaluated or selected again.
file: `hermit/agent/evolver/methods/meta_harness_adapter/evolver.py`
>         """Whether a stored candidate's files are still the ones it was stored (and scored) with. The proposer's
>         sandbox can write state/, so a candidate changed in place is marked tampered and never handed back."""
file: `hermit/agent/evolver/methods/meta_harness_adapter/evolver.py`
>         c["status"] = "tampered"

### 36. instance: Harness² splits harness editing into an INV editor (how the agent works) and a DOM editor (what a practitioner knows), composes their probes, and keeps all measurement vocabulary out of editor prompts. (unmeasured)
file: `docs/methods/harness2.md`
> 2. an INV editor session (how the agent works: tool use, procedure, completion) and a DOM editor session (what a
>    practitioner knows) each edit a copy of H0; each candidate is executed on the same task through `run_agent`;
file: `docs/methods/harness2.md`
> `dom_levers`, `yardstick`, `domain_guidance`, `selection_checks`. They describe the work, never its measurement:
> upstream refuses the words benchmark, evaluation, grader, rubric and score there. Spell out the deliverable's exact

### 37. instance: Hermit learns only a harness adapter. It leaves weight training and methods needing log-probabilities or multiple samples outside scope, because base agents such as Codex do not expose them (unmeasured)
file: `docs/framework/agent-layers.md`
> - Learning a Base Agent itself: full Meta-Harness rewrites the agent's own loop; here only the adapter is learned.
> - Methods that need a model's internals, such as log-probabilities, several samples per call or training the
>   weights: Base Agents such as Codex do not expose them.
decision: improving-the-harness/2 (condition): When the product runs on a closed agent, scaffold is the only lever available, whatever the reasoning-versus-multi-step question.
