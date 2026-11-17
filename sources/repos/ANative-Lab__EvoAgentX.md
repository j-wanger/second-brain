---
repo: ANative-Lab__EvoAgentX
url: https://github.com/ANative-Lab/EvoAgentX
commit: e3df900662443e94dd92141be5633b040a69a70a
studied: 2026-11-16
files_read: [README.md, docs/tutorial/evoprompt_optimizer.md, docs/tutorial/sew_optimizer.md, evoagentx/memory/context_manager.py, evoagentx/memory/memory_manager.py, evoagentx/optimizers/textgrad_optimizer.py, evoagentx/optimizers/sew_optimizer.py, evoagentx/optimizers/map_elites_optimizer.py]
---
EvoAgentX is a Python framework that generates multi-agent workflows from a goal, runs them with tools and memory, and optimizes their prompts and structure against a benchmark with plugged-in algorithms (TextGrad, AFlow, MIPRO, EvoPrompt, SEW, MAP-Elites).

## Items

### 1. finding: Optimizing the same agent system raised HotPotQA F1 from 63.58 to 71.02 (TextGrad), MBPP pass@1 from 69.00 to 79.00 (AFlow) and MATH solve rate from 66.00 to 76.00 (TextGrad); no method won on all three tasks.
file: `README.md`
> To evaluate the performance, we use them to optimize the same agent system on three different tasks: multi-hop QA (HotPotQA), code generation (MBPP) and reasoning (MATH). We randomly sample 50 examples for validation and other 100 examples for testing. 
file: `README.md`
> | Original | 63.58              | 69.00               | 66.00                    |
> | TextGrad | 71.02              | 71.00               | 76.00                    |
> | AFlow    | 65.09              | 79.00               | 71.00                    |
> | MIPRO    | 69.16              | 68.00               | 72.30       
limits: 50 validation and 100 test examples per task, randomly sampled; number of runs or seeds and the model used are not stated

### 2. finding: EvoPrompt on four BIG-Bench Hard tasks: differential evolution beat the CoT baseline on all four (ruin_names 0.5150 to 0.7400, +43.7%), while the genetic algorithm lost 6.3% on geometric_shapes.
file: `docs/tutorial/evoprompt_optimizer.md`
> | **geometric_shapes** | 0.3950 | 0.3700 | 0.4250 | -6.3% | +7.6% |
> | **multistep_arithmetic_two** | 0.9450 | 0.9850 | 0.9750 | +4.2% | +3.2% |
> | **ruin_names** | 0.5150 | 0.6850 | 0.7400 | +33.0% | +43.7% |
limits: four tasks; model, sample size and number of runs not stated; improvements are relative percentages

### 3. technique: Prompt optimization with rollback: evaluate the workflow every n steps and, if the mean metric falls below the best snapshot so far, restore that snapshot before continuing.
file: `evoagentx/optimizers/textgrad_optimizer.py`
> if current_average_score >= best_average_score:
>                             # If the current average score is better than the best average score, update the best snapshot
>                             best_snapshot = self._snapshot[-1]
>                             best_average_score = current_average_score
>                         else:
>                             # If the current average score is worse than the best average score, roll back to the best snapshot

### 4. technique: Workflow structure evolution by serializing the workflow to text (python, yaml, code, core or BPMN), having an LLM rewrite it under a mutation prompt (either LLM-generated from a random thinking style or picked from a fixed list), and parsing it back.
file: `evoagentx/optimizers/sew_optimizer.py`
> prompt = "Task Description: " + graph.goal + "\n\nWorkflow Steps: " + graph_repr + output_format
>         new_graph_repr = self._prompt_breeder.generate_prompt(task_description=graph.goal, prompt=prompt, order=self.order)
>         new_graph = graph_scheme.parse_from_scheme(scheme=self.repr_scheme, repr=new_graph_repr)
file: `evoagentx/optimizers/sew_optimizer.py`
> if order == "zero-order":
>             mutation_prompt = self.generate_mutation_prompt(task_description=task_description)
>         elif order == "first-order":
>             mutation_prompt = random.choice(mutation_prompts)

### 5. technique: Context assembly switches per model between native function calling (tools passed as API schema, results as role:tool messages, tool text stripped from the prompt) and prompted tool calls parsed from a textual block, with results fed back as a user message.
file: `evoagentx/memory/context_manager.py`
> # "native": pass tools to the model and exchange structured tool_calls /
>         # role:tool messages. "default": describe tools in the prompt and parse a
>         # textual <tool_call> block from the response. Decided per-LLM by whether the
>         # provider supports the native function-calling protocol.

### 6. technique: LLM-gated long-term memory writes: an LLM returns a JSON add, update or delete decision for incoming memories, validated for required fields, falling back to a plain add when the reply is invalid. In the add path no retrieved neighbours are passed to the LLM.
file: `evoagentx/memory/memory_manager.py`
> """Prompt the LLM to decide memory operation (add, update, delete) and return structured JSON."""
file: `evoagentx/memory/memory_manager.py`
> except Exception as e:
>             logger.error(f"LLM failed to generate valid memory operation: {str(e)}")
>             return input_data  # Fallback to input data on error
file: `evoagentx/memory/memory_manager.py`
> if self.use_llm_management and self.llm:
>                 llm_decisions = await self._prompt_llm_for_memory_operation(input_data)

### 7. technique: Quality-diversity search over agent configs (MAP-Elites): keep the best config per cell of binned behaviour features, mutate a random elite, and sample a fresh random config with probability 0.2.
file: `evoagentx/optimizers/map_elites_optimizer.py`
> exploration_ratio: float = 0.2,
file: `evoagentx/optimizers/map_elites_optimizer.py`
> if archive and random.random() > self.exploration_ratio:
>                 parent = random.choice(list(archive.values()))
>                 cfg = self._mutate_cfg(parent.cfg)
>                 source = "mutate"
>             else:
>                 cfg = self._random_cfg()
>                 source = "random"
