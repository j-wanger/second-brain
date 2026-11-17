---
repo: Infini-AI-Lab__hermit
url: https://github.com/Infini-AI-Lab/hermit
commit: 9681c3d49e2305808bb34f5ca884e6ac3c1d0864
studied: 2026-11-16
files_read: [README.md, CHANGELOG.md, docs/methods/mwm.md, docs/framework/adapter-manifest.md, examples/officeqa/README.md, examples/clbench_database/README.md, examples/servelearnbench/README.md, examples/officeqa/skillopt/adapter/.hermit/CARD.md, hermit/agent/evolver/methods/mwm/materials/patterns/tools/windowed-output/CARD.md, hermit/trainer/trainer.py, hermit/spec.py, hermit/hosts/codex.py]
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
