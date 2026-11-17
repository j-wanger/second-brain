---
repo: sola-st__RepairAgent
url: https://github.com/sola-st/RepairAgent
commit: 5d9dc8de427f47ccea20b373513be07c79f6e4a2
studied: 2026-11-16
files_read: [README.md, data/buggy-lines/README.md, repair_agent/versions_history.md, repair_agent/states_description.json, repair_agent/cycle_instruction_text.txt, repair_agent/hints.txt, repair_agent/prompt_settings.yaml, repair_agent/commands_interface.json, repair_agent/hyperparams.json, repair_agent/autogpt/agents/base.py, repair_agent/autogpt/agents/agent.py, repair_agent/autogpt/commands/defects4j_static.py, repair_agent/autogpt/commands/defects4j.py]
---
An AutoGPT-derived autonomous program-repair agent for Java (Defects4J): a three-state loop (understand bug, collect info for fix, try fixes) with a structured, rebuilt-every-cycle prompt, budget and repetition controls, and LLM-generated patch mutants that are test-validated.

## Items

### 1. finding: RepairAgent correctly fixed 164 Defects4J bugs, vs ChatRepair 162, SelfAPR 110, ITER 107, AlphaRepair 100, Recoder 68.
file: `README.md`
> | **RepairAgent** | **164** | 2024 |
> | ChatRepair | 162 | 2024 |
> | SelfAPR | 110 | 2023 |
> | ITER | 107 | 2023 |
> | AlphaRepair | 100 | 2022 |
> | Recoder | 68 | 2021 |
file: `README.md`
> Note: RepairAgent encountered middleware exceptions on 29 bugs, which were not re-run.
file: `repair_agent/autogpt/commands/defects4j_static.py`
>         lines_info = "The bug is located at exactly these lines numbers: (the format is file-name#line-number# line-code):\n" + bug_lines
limits: 29 bugs hit middleware exceptions and were not re-run; README does not state the model, number of runs or cost here. Not stated in the README but visible in code: the run_tests output and the mutation prompt inject ground-truth buggy lines from data/buggy-lines (perfect fault localization), which the comparison table does not mention.

### 2. technique: Agent is a state machine with three states; each state swaps in its own description and command subset, and transitions fire when a command's result text contains a fixed marker string (e.g. hypothesis discarded returns to the understand state).
file: `repair_agent/autogpt/agents/base.py`
>         self.prompt_dictionary["current state"] = self.descriptions[state_name]
>         self.prompt_dictionary["commands"][2] = self.cmds_by_state[state_name]
>         self.current_state = state_name
file: `repair_agent/autogpt/agents/base.py`
>                 if "Hypothesis discarded! You are now back at the state 'collect information to understand the bug'" in self.history[i+1].content:
file: `repair_agent/states_description.json`
>     "collect information to fix the bug": "## Current state\n collect information to fix the bug: Within this state, the emphasis lies in collecting additional information necessary for addressing and resolving the identified bug. It is permissible to remain in this state for multiple cycles to gather the required information. However, once a sufficient amount of information has been gathered, it is advisable to transition to suggesting fixes by calling the command write_fix.",

### 3. technique: Instead of replaying chat history, each cycle rebuilds one user message of typed sections (bug report, hypotheses, files read by range, extracted methods, fixes tried, searches, banned unknown commands) from history, then appends only the last command and its result.
file: `repair_agent/autogpt/agents/base.py`
>         context_prompt += bug_report + "\n" + hypothesis_string + "\n" + read_files_section + "\n" + generated_methods +"\n"+ extracted_methods_context + "\n" + suggested_fixes_section + "\n" + search_queries + "\n" +\
file: `repair_agent/autogpt/agents/base.py`
>         if len(self.history) > 2:
>             last_command = self.history[-2]
>             command_result = self.history[-1]
file: `repair_agent/versions_history.md`
> - Change of the prompt format from history of commands and their output to structured prompt with different sections of information
> - The last command and its output are added to the end of the prompt
file: `repair_agent/versions_history.md`
> - remove history of commands (saturates the prompt)

### 4. technique: Budget visibility in the prompt: FULL-TRACK appends commands used, commands left and fixes still owed; a FORCED mode moves the agent to later states at two cycle-count thresholds. Defaults: 40-command limit, 4 fixes.
file: `repair_agent/autogpt/agents/base.py`
>             cycle_instruction += "\nYou have, so far, executed, {} commands and suggested {} fixes. You have {} commands left. However, you need to suggest {} fixes before consuming all the left commands.\n".format(self.cycle_count, len(self.suggested_fixes), self.hyperparams["commands_limit"]-self.cycle_count, n_fixes - len(self.suggested_fixes))
file: `repair_agent/autogpt/agents/base.py`
>             if self.cycle_count >= t2:
>                 self.update_prompt_state("trying out candidate fixes")
file: `README.md`
>     "params": { "#fixes": 4 }
file: `README.md`
>   "commands_limit": 40,

### 5. technique: Loop breaking: a proposed command is compared verbatim against all earlier assistant commands; on a repeat, the agent is re-queried with "next command should be totally different" (RESTRICT) or asked for three candidates and the first non-repeat is taken (TOP3).
file: `repair_agent/autogpt/agents/base.py`
>             if str(ref_cmd["command"]) in assistant_outputs:
file: `repair_agent/autogpt/agents/base.py`
>             return "Your next command should be totally different from this command: {}".format(repeated_command["command"])
file: `repair_agent/autogpt/agents/base.py`
>             return "Suggest three commands that would make sense to execute given your current input. Give the full json object of each command with all attributes, put the three commands in a list, i.e, [{...}, {...}, {...}]. Do not add any text explanation before or after the list of the three commands."

### 6. technique: Every write_fix triggers a side LLM call asking for 30 mutants of the buggy lines, guided by a hint list of mutation operators; each new mutant is applied and run, and one with 0 failing tests is saved as a plausible patch.
file: `repair_agent/autogpt/agents/base.py`
>         context_prompt += "Task for assistant:  generate 30 mutants of the target buggy lines. Respect the fix format, only change values (never touch keys). For every mutant generate a full fix dictionary. Put the 30 mutants in a main list."
file: `repair_agent/autogpt/agents/agent.py`
>                             if " 0 failing test" in exec_result:
>                                 logger.info("Plausible mutant patch found: 0 failing tests")
file: `repair_agent/hints.txt`
> 1: Think of mutating comparison operators in a condition, e.g, < to >= and == to !=... Consider all possibilities and combinations even == to >, != to <= ...for example.

### 7. instance: Observed that GPT-3.5 attends to user messages more than system messages and ignored command feedback, so everything but the role description moved into the user turn. (unmeasured)
file: `repair_agent/versions_history.md`
>     * GPT3.5 gives more attention to user input and less attention to system messages which caused the agent to ignore feedback from commands and guidelines given in the prompt ⇒ remove system messages
>     * Only keep role description as a system message
