---
repo: ShengranHu__ADAS
url: https://github.com/ShengranHu/ADAS
commit: 2702bee8fefda42255efc5be9f60e3bd3db96ae4
studied: 2026-11-16
files_read: [README.md, _mgsm/search.py, _mgsm/mgsm_prompt.py, results/mgsm_gpt3.5_results.json, results/mgsm_transfer_domains_results.json, results/drop_gpt3.5_results.json, results/arc_gpt3.5_results.json]
---
Code for Automated Design of Agentic Systems (Meta Agent Search, ICLR 2025): a meta agent writes new agent designs as Python `forward()` functions, each is executed and scored on a benchmark, and the scored archive is fed back to the meta agent for the next design.

## Items

### 1. idea: Represent agent designs as code, so a meta agent can search the whole space of prompts, control flow and tool use by programming new agents from an archive of earlier discoveries
file: `README.md`
> In Meta Agent Search, a "meta" agent iteratively *programs* interesting new agents in code based on previous discoveries.

### 2. technique: Each generation puts the full scored archive into the meta agent's prompt, asks for a new design, then runs two self-reflection turns (interestingness vs archive, implementation mistakes) before evaluation
file: `_mgsm/mgsm_prompt.py`
> archive_str = ",\n".join([json.dumps(sol) for sol in current_archive])
> archive_str = f"[{archive_str}]"
> prompt = base.replace("[ARCHIVE]", archive_str)
file: `_mgsm/search.py`
> # Reflexion 1
> msg_list.append({"role": "assistant", "content": str(next_solution)})
> msg_list.append({"role": "user", "content": Reflexion_prompt_1})
> next_solution = get_json_response_from_gpt_reflect(msg_list, args.model)
> # Reflexion 2
file: `_mgsm/mgsm_prompt.py`
> 1. **Interestingness**: Assess whether your proposed architecture is interesting or innovative compared to existing methods in the archive.

### 3. technique: Generated agent code is exec'd and evaluated; on an exception or near-zero accuracy (<0.01) the error is appended to the conversation and the meta agent debugs, up to debug_max (default 3) times; a context-overflow error is turned into a design instruction
file: `_mgsm/search.py`
> if np.mean(acc_list) < 0.01 and SEARCHING_MODE:
> raise Exception("All 0 accuracy")
file: `_mgsm/search.py`
> msg_list.append({"role": "user", "content": f"Error during evaluation:\n{e}\nCarefully consider where you went wrong in your latest implementation. Using insights from previous attempts, try to debug the current code to implement the same thought. Repeat your previous thought in 'thought', and put your thinking for debugging in 'debug_thought'"})
file: `_mgsm/search.py`
> parser.add_argument('--debug_max', type=int, default=3)
file: `_mgsm/search.py`
> raise AssertionError("The context is too long. Please try to design the agent to have shorter context.")

### 4. technique: Fitness is reported as a bootstrap confidence interval plus median, computed on a 128-example validation split during search and on a held-out 800-example test split afterwards
file: `_mgsm/search.py`
> fitness_str = bootstrap_confidence_interval(acc_list)
file: `_mgsm/search.py`
> parser.add_argument('--valid_size', type=int, default=128)
> parser.add_argument('--test_size', type=int, default=800)
file: `_mgsm/search.py`
> examples = examples[args.valid_size:args.valid_size + args.test_size] * args.n_repreat

### 5. finding: On MGSM the best discovered agent (Dynamic Role-Playing Architecture, generation 4) reached a test median of 53.4% (CI 49.9-56.9%) against 39.0% for the best hand-designed baseline (LLM Debate), and transferred to GSM8K at 69.5% vs Chain-of-Thought's 34.9%
file: `results/mgsm_gpt3.5_results.json`
> "name": "LLM Debate",
file: `results/mgsm_gpt3.5_results.json`
> "test_fitness": "95% Bootstrap Confidence Interval: (35.6%, 42.4%), Median: 39.0%"
file: `results/mgsm_gpt3.5_results.json`
> "name": "Dynamic Role-Playing Architecture",
file: `results/mgsm_gpt3.5_results.json`
> "test_fitness": "95% Bootstrap Confidence Interval: (49.9%, 56.9%), Median: 53.4%"
file: `results/mgsm_transfer_domains_results.json`
> "test_fitness_gsm8k": "95% Bootstrap Confidence Interval: (66.2%, 72.6%), Median: 69.5%",
file: `results/mgsm_transfer_domains_results.json`
> "test_fitness_gsm8k": "95% Bootstrap Confidence Interval: (31.6%, 38.1%), Median: 34.9%",
file: `_mgsm/search.py`
> role='helpful assistant', model='gpt-3.5-turbo-0125', temperature=0.5) -> None:
limits: none stated in the repo; one search run per domain; the result files are named gpt3.5 and the agent model default is gpt-3.5-turbo-0125, with the meta agent defaulting to gpt-4o-2024-05-13; the search is not monotonic (later MGSM generations score 6.8% to 47.4%), and the best design was found at generation 4 of 30.

### 6. instance: The repo warns that the search executes untrusted model-generated code and ships no sandbox around the exec call (unmeasured)
file: `README.md`
> The code in this repository involves executing untrusted model-generated code. We strongly advise users to be aware of this safety concern.
file: `_mgsm/search.py`
> exec(forward_str, globals(), namespace)
