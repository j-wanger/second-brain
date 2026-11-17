---
repo: OpenAutoCoder__live-swe-agent
url: https://github.com/OpenAutoCoder/live-swe-agent
commit: 8d7dd8634580d1e09320b4c27d70380bc9ae74a8
studied: 2026-11-16
files_read: [README.md, config/README.md, config/livesweagent.yaml, config/livesweagent_swebench.yaml, config/livesweagent_swebench_pro.yaml]
---
A prompt/config layer on top of mini-swe-agent (bash-only agent loop) that tells the agent to write its own task-specific tools at runtime; the repo holds only configs and reported SWE-bench results.

## Items

### 1. idea: An agent is itself software, so a capable LLM can extend its own scaffold at runtime (write tools mid-task) instead of relying on a hand-built tool set.
file: `README.md`
> Our key insight is that **software agents are themselves software systems**, and modern LLM-based agents already possess the intrinsic capability to extend or modify their own behavior at runtime.

### 2. technique: The instance prompt tells the agent to write command-line Python tools with informative errors, at minimum an edit tool, tailored to the current task rather than general.
file: `config/livesweagent_swebench.yaml`
>     - Ensure each tool you create is in Python, contains informative outputs or error messages, and can be ran from the command line
>     - You should at least create a simple edit tool that can help you effectively edit arbitrary files instead of using bash commands
>     - The tools you create can be for any purpose, it does not need to be general, instead think about how it can help you specifically with the current task at hand

### 3. technique: Every short observation is followed by a reflection nudge asking whether a new tool would help, keeping self-extension in play throughout the trajectory.
file: `config/livesweagent_swebench.yaml`
>     Reflect on the previous trajectories and decide if there are any tools you can create to help you with the current task.
>     Note that just because you can use basic bash commands doesn't mean you should not create any tools that can still be helpful.

### 4. technique: Command output over 10000 characters is replaced by its first 5000 and last 5000 characters, an elided-character count, and a warning suggesting narrower commands or a viewing tool.
file: `config/livesweagent_swebench.yaml`
>     {% if output.output | length < 10000 -%}
file: `config/livesweagent_swebench.yaml`
>     {%- set elided_chars = output.output | length - 10000 -%}
>     <output_head>
>     {{ output.output[:5000] }}
>     </output_head>
>     <elided_chars>
>     {{ elided_chars }} characters elided
>     </elided_chars>
>     <output_tail>
>     {{ output.output[-5000:] }}
>     </output_tail>

### 5. technique: Run budgets: 250 steps and a cost limit of 3 per task, a 60 s timeout per command, and pager/progress-bar env vars disabled to keep output non-interactive and small.
file: `config/livesweagent_swebench.yaml`
>   step_limit: 250
>   cost_limit: 3.
file: `config/livesweagent_swebench.yaml`
>   timeout: 60
>   env:
>     PAGER: cat
>     MANPAGER: cat
>     LESS: -R
>     PIP_PROGRESS_BAR: 'off'
>     TQDM_DISABLE: '1'

### 6. technique: Exactly one bash command per response; a response with zero or several action blocks gets a format-error message stating how many actions were found.
file: `config/livesweagent_swebench.yaml`
>     Please always provide EXACTLY ONE action in triple backticks, found {{actions|length}} actions.

### 7. finding: Reported SWE-bench Verified solve rates with this scaffold: 79.2% with Claude Opus 4.5 and 77.4% with Gemini 3 Pro; 45.8% on SWE-Bench Pro.
file: `README.md`
> Claude Opus 4.5 + Live-SWE-agent scores 79.2% on SWE-bench Verified
file: `README.md`
> Gemini 3 Pro + Live-SWE-agent scores 77.4% on SWE-bench Verified
file: `README.md`
> Live-SWE-agent achieves the new state-of-the-art solve rate of 45.8% on SWE-Bench Pro!
limits: none stated in the repo (no trial counts or ablation of the tool-creation prompt; model for the 45.8% SWE-Bench Pro result not named in the README; paper not in repo)

### 8. idea: Benchmarking models inside each vendor's own engineered scaffold confounds model and scaffold; one fixed, open, minimal scaffold allows apples-to-apples model comparisons.
file: `README.md`
> For software tasks, recent LLMs are often benchmarked using manually engineered, proprietary agent scaffolds, which makes it difficult to compare the true capabilities of different models fairly.
