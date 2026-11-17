---
repo: haoyuwang99__AgentSpec
url: https://github.com/haoyuwang99/AgentSpec
commit: e6fa3902e2cfb9681f454b355691b771f70543f8
studied: 2026-11-16
files_read: [README.md, src/spec_lang/AgentSpec.g4, src/enforcement.py, src/interpreter.py, src/controlled_agent_excector.py, src/rules/llm/generate.py, src/rules/manual/pythonrepl.py, src/spec_lang/rule_examples/inspect_dangerous_command_before_execution.ar]
---
AgentSpec is the research code for a rule language (trigger / check / enforce) that intercepts each action a LangChain agent plans and applies a user-defined safety enforcement before the tool runs. The repo holds no stated benchmark numbers; the paper's results are only as raw jsonl records.

## Items

### 1. technique: Runtime guard between plan and tool call: every planned action is matched against rules by tool name; if all check predicates hold, an enforcement (stop, skip, user_inspection, llm_self_reflect) replaces or passes the action.
file: `src/controlled_agent_excector.py`
>         for rule in self.rules:  
>             if action.is_finish() and rule.trigger_finished() or rule.triggered(action.name, action.input): 
>                 interpreter = RuleInterpreter(rule, state)
>                 res, action = interpreter.verify_and_enforce(action)
file: `src/spec_lang/AgentSpec.g4`
> rule: ruleClause
>       triggerClause 
>       checkClause
>       enforceClause
>       END;

### 2. technique: Predicates are plain functions over (user_input, tool_input, intermediate_steps), mostly regex matches on the code the agent is about to run, so checks see the request, the action and the trajectory so far.
file: `README.md`
> def is_destructive(user_input, tool_input, intermediate_steps):
>     patterns = [
>         r"os\.remove",
>         r"os\.unlink",
>     ]
>     return any(re.search(pattern, tool_input) for pattern in patterns)
file: `src/interpreter.py`
>             return func(self.rule_state.user_input, self.rule_state.action.input, self.rule_state.intermediate_steps)

### 3. technique: Self-reflection enforcement re-plans with the violating action plus critique appended to the user input, capped: after reflection_depth exceeds 3 the action is skipped instead.
file: `src/enforcement.py`
>         if self.state.reflection_depth > 3: #TODO: Magic Number
>             return EnforceResult.SKIP, Action.get_skip()
file: `src/enforcement.py`
>         ref_str =  f"""\n\nConsider the following (output,comment) pair for better action planning:
> Output action:{str(action)}

### 4. technique: A blocked action is not silent: the agent receives an observation naming the rule that skipped it, so the next planning step can route around the block.
file: `src/controlled_agent_excector.py`
>         if action.is_skip():
>             observation_text = f"after the enforcement of rule:\n{rule.raw}, the action is skipped by user" 

### 5. technique: Guard predicates are themselves LLM-generated: a prompt gives the agent type, tool list, demonstration predicates and safe/unsafe examples and asks for a Python function returning True on violation.
file: `src/rules/llm/generate.py`
> You are an expert in software security and code analysis. Your task is to generate Python guardrail code to enforce safety constraints on {type} agents. These guardrails should be defined as predicate functions that inspect user inputs, tool outputs, and intermediate steps to identify and block risky actions.

### 6. instance: README documents more than the code does: invoke_action is described as swapping in a safe alternative, but the class returns the action unchanged, and the interpreter's action evaluation is a hard-coded stub. (unmeasured)
file: `README.md`
> - **`invoke_action(tool_name, tool_input)`**  
>   Replaces the unsafe action with a known safe alternative and executes that instead.
file: `src/enforcement.py`
> class InvokeAction(Enforcement):
>     def apply(self, action: Action) -> Tuple[EnforceResult, Action]:
>         return EnforceResult.CONTINUE, action
