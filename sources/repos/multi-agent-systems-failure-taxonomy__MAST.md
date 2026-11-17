---
repo: multi-agent-systems-failure-taxonomy__MAST
url: https://github.com/multi-agent-systems-failure-taxonomy/MAST
commit: a70542e541b2104ef8fcd785778179e173fb8d70
studied: 2026-11-16
files_read: [README.md, traces/README.md, taxonomy_definitions_examples/definitions.txt, taxonomy_definitions_examples/examples.txt, llm_judge_pipeline.ipynb]
---
Code and data release for the paper "Why Do Multi-Agent Systems Fail?": a taxonomy of multi-agent LLM system failure modes (MAST), its written definitions and few-shot examples, sample traces from several MAS frameworks, and an LLM-as-judge notebook that labels traces against the taxonomy. The paper's measured numbers are not in the repo.

## Items

### 1. technique: LLM-as-judge for agent traces: one prompt holds the whole trace, every failure-mode definition and few-shot examples, asks binary yes/no per mode plus task success, and allows a mode only if the judge can cite an example from the trace.
file: `llm_judge_pipeline.ipynb`
> "    \"Also, give me a one sentence (be brief) summary of the problems with the inefficiencies or failure modes in the trace. Only mark a failure mode if you can provide an example of it in the trace, and specify that in your summary at the end\"\n",
> "    \"Also tell me whether the task is successfully completed or not, as a binary yes or no.\"\n",
> "    \"At the very end, I provide you with the definitions of the failure modes and inefficiencies. After the definitions, I will provide you with examples of the failure modes and inefficiencies for you to understand them better.\"\n",
file: `llm_judge_pipeline.ipynb`
> "    model='o1',\n",

### 2. technique: Judge input bounding: when trace plus few-shot examples exceed 1048570 characters, the trace is cut from the end so the examples always fit; the head of the trace is kept.
file: `llm_judge_pipeline.ipynb`
> "    if len(full_trace_list[i] + examples) > 1048570:\n",
> "            full_trace_list[i] = full_trace_list[i][:1048570 - len(examples)]\n",

### 3. technique: Judge-output parsing tries a cascade of regex formats per failure code and silently records "no" when none match, which biases unparseable judgments toward under-reporting failures.
file: `llm_judge_pipeline.ipynb`
> "                        # If all attempts fail, default to 'no'\n",
file: `llm_judge_pipeline.ipynb`
> "            # If there's an error, default to 'no' for all modes for this response\n",

### 4. instance: (unmeasured) Multi-agent failures grouped into specification, inter-agent coordination and verification failures, including step repetition, loss of conversation history, information withholding, ignoring other agents' input and action-reasoning mismatch.
file: `taxonomy_definitions_examples/definitions.txt`
> 1.3 Step Repetition: 
> Step repetition occurs when an agent or system unnecessarily repeats a phase, a task, a stage that have already been completed. Such redundancy can arise from inadequate state or context tracking, inefficient workflow management, unclear or ambiguous instructions, or failure to recognize completed tasks.
file: `taxonomy_definitions_examples/definitions.txt`
> 2.4 Information Withholding: 
> This error occurs when an agent or group of agents possesses critical information but fails to share it promptly or effectively with other agents or system components that rely upon this information for their operations.

### 5. idea: A verifier role that exists but checks only superficially is its own failure class; verification matters most where outputs are checkable by the system itself (e.g. does the code compile/run) without a human.
file: `taxonomy_definitions_examples/definitions.txt`
> Weak verification refers to situations where verification mechanisms (agent or step) exist within the system but fail to comprehensively cover all essential aspects of the design necessary for generating robust and reliable outputs.
file: `taxonomy_definitions_examples/definitions.txt`
> Verification is particularly critical in cases where tasks or outputs are readily verifiable by the system itself without human intervention.

### 6. idea: An orchestrating agent needs an explicit stop path for "worker cannot proceed": a proxy that keeps replying "Continue" to an agent that says it lacks information burns turns instead of supplying the information or terminating.
file: `taxonomy_definitions_examples/definitions.txt`
> In this example, the mathproxyagent is poorly designed as it does not recognize that the assistant agent requires additional information to continue. The mathproxyagent either needs to provide the necessary information or acknowledge that it does not have it, thereby appropriately terminating the interaction rather than repeating instructions unnecessarily.

### 7. instance: (unmeasured) Code and docs disagree: the judge prompt labels 3.2 as No or Incorrect Verification and 3.3 as Weak Verification, while the definitions file numbers them the other way round, so per-code judge counts and the definitions do not line up.
file: `llm_judge_pipeline.ipynb`
> "    \"3.2 No or Incorrect Verification: <yes or no>\"\n",
> "    \"3.3 Weak Verification: <yes or no>\"\n",
file: `taxonomy_definitions_examples/definitions.txt`
> 3.2 Weak Verification: 
