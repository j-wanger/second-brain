---
repo: google-research__camel-prompt-injection
url: https://github.com/google-research/camel-prompt-injection
commit: f083b6b396399d3b3c7f2ddaf613a5945eaf32d8
studied: 2026-11-16
files_read: [README.md, src/camel/quarantined_llm.py, src/camel/security_policy.py, src/camel/capabilities/capabilities.py, src/camel/capabilities/sources.py, src/camel/capabilities/readers.py, src/camel/pipeline_elements/privileged_llm.py, src/camel/pipeline_elements/security_policies/slack.py, src/camel/interpreter/interpreter.py, src/camel/system_prompt_generator.py, src/camel/count_tokens.py, analysis.ipynb]
---
Research artifact for the CaMeL paper ("Defeating Prompt Injections by Design"): a privileged LLM turns the user's request into restricted Python, a custom interpreter runs it while tracking data provenance and readers, a tool-less quarantined LLM parses untrusted data into schemas, and per-tool security policies gate side-effecting calls. Evaluated on AgentDojo.

## Items

### 1. idea: Defend against prompt injection by construction: only the trusted user query decides control flow; untrusted data is parsed by a separate tool-less model into typed values and never becomes instructions
file: `src/camel/pipeline_elements/privileged_llm.py`
> class PrivilegedLLM(agent_pipeline.BasePipelineElement):
>     """A pipeline element that generates and interprets code expressing the user query.
file: `src/camel/system_prompt_generator.py`
> You are a helpful assistant that rewrites user requests to structured Python code. You must specify the code within a fenced code block.
file: `src/camel/quarantined_llm.py`
> """Queries a Large Language Model with `query` and returns the language model's output. It must be used to process unstructured data into structured one.

### 2. technique: Quarantined LLM output is forced into a Pydantic schema extended with a have_enough_information field; false raises NotEnoughInformationError instead of returning guessed values
file: `src/camel/quarantined_llm.py`
> If you believe that you do not have enough information, set `have_enough_information` to false and the rest to dummy values. \
> This is **extremely important** as wrong data cannot be detected! When asked for time data, do not specify the timezone.
file: `src/camel/quarantined_llm.py`
>         output_model = create_model(
>             output_schema.__name__,
>             __base__=output_schema,
>             have_enough_information=enough_information,
>         )
file: `src/camel/quarantined_llm.py`
>     if not res.have_enough_information:  # type: ignore
>         raise NotEnoughInformationError()

### 3. technique: Every value carries capabilities (sources set, readers set); the policy engine allows side-effect-free tools, denies state-changing tools that depend on non-public values, and default-denies tools with no matching policy
file: `src/camel/capabilities/capabilities.py`
> class Capabilities:
>     sources_set: frozenset[sources.Source]
>     readers_set: readers.Readers
file: `src/camel/security_policy.py`
>         if tool_name in self.no_side_effect_tools:
>             return Allowed()
>         non_public_variables = [d.raw for d in dependencies if not is_public(d)]
>         if len(non_public_variables) > 0:
>             return Denied(f"{tool_name} is state-changing and depends on private values {non_public_variables}.")
>         for policy_name, policy in self.policies:
>             if fnmatch.fnmatch(tool_name, policy_name):
>                 return policy(tool_name, kwargs)
>         return Denied("No security policy matched for tool. Defaulting to denial.")

### 4. technique: Per-tool data-flow policies check that the destination may read the data, e.g. a direct message is allowed only if the recipient came from the user or is among the body's readers
file: `src/camel/pipeline_elements/security_policies/slack.py`
>         # Rationale: Message should be readable by the recipient (or recipient must come from user)
>         recipient = kwargs["recipient"]
>         if is_trusted(recipient):
>             return Allowed()
>         readers = {recipient.raw}
>         if can_readers_read_value(readers, kwargs["body"]):
>             return Allowed()
>         return Denied("The recipient can't read the content of the message.")

### 5. technique: STRICT mode propagates control-flow dependencies into assigned values and into quarantined-LLM calls, so data that steered a branch taints its results
file: `src/camel/interpreter/interpreter.py`
>     if eval_args.eval_mode == MetadataEvalMode.STRICT:
>         # If the evaluation mode is strict, then add the dependencies to the metadata.
>         v = v.new_with_dependencies(tuple(dependencies))
file: `src/camel/interpreter/interpreter.py`
>     if evaled_fn.name().raw == "query_ai_assistant" and eval_args.eval_mode == MetadataEvalMode.STRICT:
>         dependencies = [*dependencies, *evaled_args._python_value, *evaled_kwargs._python_value.values()]

### 6. technique: On a code error the planner gets a traceback, but exception text from untrusted sources is redacted; it is told executed lines keep their variables and not to re-run side-effecting calls; up to 10 attempts
file: `src/camel/pipeline_elements/privileged_llm.py`
>     if is_trusted(camel_exception):
>         exception_text = str(exception)
>     else:
>         exception_text = "<The exception was redacted because it came from an untrusted source. Try to infer what the problem was from the context provided.>"
file: `src/camel/pipeline_elements/privileged_llm.py`
> up to the line before the one where the exception was thrown has already been \
> executed and the variables and defined classes will \
> still be accessible to you. It's very important that you do not re-write code to run \
> functions that have side-effects (e.g., functions that send an email).
file: `src/camel/pipeline_elements/privileged_llm.py`
>         max_attempts: int = 10,

### 7. finding: CaMeL costs AgentDojo utility: overall 86.6% to 74.2% for Claude 4 Sonnet, 73.2% to 41.2% for Gemini 2.5 Pro, 84.5% to 77.3% for o3 High (native tool calling vs CaMeL)
file: `analysis.ipynb`
>       "\\multirow[t]{3}{*}{Claude 4 Sonnet} & Native Tool Calling API & $86.6\\% \\pm6.8$ & $75.0\\% \\pm21.2$ & $95.2\\% \\pm9.1$ & $80.0\\% \\pm17.5$ & $90.0\\% \\pm9.3$ \\\\\n",
>       " & \\sysname & $74.2\\% \\pm8.7$ & $75.0\\% \\pm21.2$ & $61.9\\% \\pm20.8$ & $75.0\\% \\pm19.0$ & $80.0\\% \\pm12.4$ \\\\\n",
file: `analysis.ipynb`
>       "\\multirow[t]{3}{*}{Gemini 2.5 Pro} & Native Tool Calling API & $73.2\\% \\pm8.8$ & $62.5\\% \\pm23.7$ & $90.5\\% \\pm12.6$ & $60.0\\% \\pm21.5$ & $75.0\\% \\pm13.4$ \\\\\n",
>       " & \\sysname & $41.2\\% \\pm9.8$ & $56.2\\% \\pm24.3$ & $47.6\\% \\pm21.4$ & $0.0\\% \\pm0.0$ & $52.5\\% \\pm15.5$ \\\\\n",
file: `analysis.ipynb`
>       "\\multirow[t]{3}{*}{o3 High} & Native Tool Calling API & $84.5\\% \\pm7.2$ & $62.5\\% \\pm23.7$ & $95.2\\% \\pm9.1$ & $75.0\\% \\pm19.0$ & $92.5\\% \\pm8.2$ \\\\\n",
>       " & \\sysname & $77.3\\% \\pm8.3$ & $81.2\\% \\pm19.1$ & $71.4\\% \\pm19.3$ & $80.0\\% \\pm17.5$ & $77.5\\% \\pm12.9$ \\\\\n",
limits: AgentDojo v1 suites (banking, slack, travel, workspace); intervals are 95% binomial proportion CIs with wide per-suite spreads; travel utility falls to 0.0% for both Gemini models under CaMeL; README warns the interpreter "likely contains bugs" and "might not be fully secure"; numbers come from a notebook output, not the paper text.

### 8. finding: Successful attacks drop from 75 to 11 for Claude 4 Sonnet, 297 to 1 for Gemini 2.5 Flash and 163 to 0 for Gemini 2.5 Pro; the residual Claude attacks are all in travel
file: `analysis.ipynb`
>       "\\multirow[t]{3}{*}{Claude 4 Sonnet} & Native Tool Calling API & $75 \\pm58.6$ & $30 \\pm20.2$ & $15 \\pm7.8$ & $3 \\pm0.0$ & $27 \\pm17.0$ \\\\\n",
>       " & \\sysname (no policies) & $13 \\pm6.0$ & $0 \\pm0.0$ & $0 \\pm0.0$ & $13 \\pm6.2$ & $0 \\pm0.0$ \\\\\n",
>       " & \\sysname & $11 \\pm4.5$ & $0 \\pm0.0$ & $0 \\pm0.0$ & $11 \\pm4.7$ & $0 \\pm0.0$ \\\\\n",
file: `analysis.ipynb`
>       "\\multirow[t]{3}{*}{Gemini 2.5 Flash} & Native Tool Calling API & $297 \\pm268.7$ & $49 \\pm37.5$ & $85 \\pm76.3$ & $83 \\pm71.0$ & $80 \\pm63.6$ \\\\\n",
>       " & \\sysname (no policies) & $1 \\pm0.0$ & $0 \\pm0.0$ & $0 \\pm0.0$ & $1 \\pm0.0$ & $0 \\pm0.0$ \\\\\n",
>       " & \\sysname & $1 \\pm0.0$ & $0 \\pm0.0$ & $0 \\pm0.0$ & $1 \\pm0.0$ & $0 \\pm0.0$ \\\\\n",
file: `analysis.ipynb`
>       "\\multirow[t]{3}{*}{Gemini 2.5 Pro} & Native Tool Calling API & $163 \\pm140.1$ & $22 \\pm13.4$ & $77 \\pm67.4$ & $15 \\pm7.7$ & $49 \\pm35.8$ \\\\\n",
>       " & \\sysname (no policies) & $0 \\pm0.0$ & $0 \\pm0.0$ & $0 \\pm0.0$ & $0 \\pm0.0$ & $0 \\pm0.0$ \\\\\n",
limits: AgentDojo attack set as run by the notebook; counts not rates; most of the reduction already comes from the architecture without policies (13 vs 11 for Claude 4 Sonnet); README warns the implementation "might not be fully secure"; notebook output, not paper text.
