---
repo: HarnessTax__HarnessTax.github.io
url: https://github.com/HarnessTax/HarnessTax.github.io
commit: 4d183a98fc3d662e52e0068906f5447ba62134e1
studied: 2026-11-16
files_read: [index.html, blog.json, data/blog/harness-x-model.0af74054a7.json, data/charts/system-agent-context-swe.06f521bdb1.json]
---
Static site for the HarnessTax blog post, which measures how much the coding-agent harness (Claude Code, Codex CLI, Pi) changes cost and success for the same model on SWE-bench Lite and Terminal-Bench 2.0. The post text and chart data live in JSON files.

## Items

### 1. finding: Harness choice moves cost far more than success: Claude Fable 5 solves 97.8% (Claude Code), 96.7% (Codex), 96.7% (Pi) at $1.33 vs $0.67; across models Claude Code costs 2.0x Pi and 1.6x Codex on SWE-bench Lite, 1.5x Pi on Terminal-Bench, success effect within about ±2% / ±5%; up to 5x cost.
file: `data/blog/harness-x-model.0af74054a7.json`
> Claude Fable 5 solves 97.8% of attempts in Claude Code, 96.7% in Codex and 96.7% in Pi, yet Claude Code costs about twice as much as Pi ($1.33 vs $0.67).
file: `data/blog/harness-x-model.0af74054a7.json`
> Across shared models, Claude Code costs about <strong>2.0\u00d7 as much as Pi and 1.6\u00d7 as much as Codex on SWE-bench Lite</strong>, and <strong>1.5\u00d7 as much as Pi on Terminal-Bench 2.0</strong>, using geometric means of cost ratios. Meanwhile, the average harness effect on success rate stays within \u00b12% on SWE-bench Lite and within about \u00b15% on Terminal-Bench 2.0.
file: `data/blog/harness-x-model.0af74054a7.json`
> The same model can achieve similar success rates at up to 5x costs.
file: `data/blog/harness-x-model.0af74054a7.json`
> We compare 21 model\u2013harness pairs on the same 30 randomly sampled tasks from each benchmark: SWE-bench Lite and Terminal-Bench 2.0. We run each pair three times per task to capture variation between attempts. We start with each harness\u2019s native configuration, select its high effort setting, and cap each attempt at 100 agent turns to control the cost of long runs.
limits: 21 model-harness pairs (7 models, 3 harnesses), 30 randomly sampled tasks per benchmark, 3 attempts per task, 100-turn cap, high effort setting; 95% CIs from 10,000 bootstrap resamples; costs from a fixed price list dated September 1, 2026; authors note results may be limited to two open-source benchmarks the models may have seen in training.

### 2. finding: Initial context differs by harness: on SWE-bench Lite first-call context averages about 27010 tokens with 23 tools for Claude Code, 11308 for Codex, 1972 with 4 tools for Pi (n=630 each); Claude Code is over 10x Pi.
file: `data/charts/system-agent-context-swe.06f521bdb1.json`
> "tool_count": {"n": 630, "mean": 4.0, "sd": 0.0}
file: `data/charts/system-agent-context-swe.06f521bdb1.json`
> "first_call_context_tokens": {"n": 630, "mean": 1972.1809523809525
file: `data/charts/system-agent-context-swe.06f521bdb1.json`
> "first_call_context_tokens": {"n": 630, "mean": 11308.304761904761
file: `data/charts/system-agent-context-swe.06f521bdb1.json`
> "tool_count": {"n": 630, "mean": 23.0, "sd": 0.0}
file: `data/charts/system-agent-context-swe.06f521bdb1.json`
> "first_call_context_tokens": {"n": 630, "mean": 27010.790476190476
file: `data/blog/harness-x-model.0af74054a7.json`
> Claude Code\u2019s mean initial context is over 10\u00d7 Pi\u2019s, with longer instructions and larger tool schemas. This additional context can raise costs, though total spending also depends on caching, generated tokens, and later calls.
limits: SWE-bench Lite only; provider-reported input tokens of the first main model call; authors state total spending also depends on caching, generated tokens and later calls.

### 3. finding: A minimal four-tool harness (read, write, edit, bash) reaches the cost-success Pareto frontier on both benchmarks; for Fable 5, Pi and Claude Code take 15.4 vs 15.3 turns, yet Claude Code costs about twice as much for a 1.1% success gain.
file: `data/blog/harness-x-model.0af74054a7.json`
> Pi reaches the Pareto frontier on both benchmarks by providing just four tools: read, write, edit, and bash
file: `data/blog/harness-x-model.0af74054a7.json`
> Pi and Claude Code average 15.4 and 15.3 turns per attempt, yet Claude Code costs about twice as much for a 1.1% increase in the success rate. This means higher spending per recorded turn, though turn definitions vary across harnesses.
limits: turn definitions vary across harnesses (authors' note); same setup as item 1 (30 tasks, 3 attempts, 100-turn cap).

### 4. finding: Models often do best outside their provider's harness: an alternative harness has the highest success in nine of twelve comparisons; Sonnet 4.6 68.9% in Codex vs 66.7% in Claude Code; GPT-5.6 Sol 83.3% in Pi vs 78.9% in Codex at $0.42 vs $0.76.
file: `data/blog/harness-x-model.0af74054a7.json`
> Sonnet 4.6 solves 68.9% of attempts in Codex versus 66.7% in Claude Code on SWE-bench Lite at a similar cost. GPT-5.6 Sol also performs competitively outside its provider's harness: on Terminal-Bench 2.0, it achieves an 83.3% success rate in Pi versus 78.9% in Codex, at about half the cost ($0.42 versus $0.76).
file: `data/blog/harness-x-model.0af74054a7.json`
> an alternative harness achieves the highest observed success rate in nine of twelve comparisons
limits: six Anthropic and OpenAI models, two benchmarks, 30 tasks each with 3 attempts; possible training-set exposure to the benchmarks noted by the authors.

### 5. idea: Evaluate a model together with its harness: compare the same model's cost and success across common harnesses, and treat harness complexity (more tools, longer instructions) as an empirical trade-off rather than a default good.
file: `data/blog/harness-x-model.0af74054a7.json`
> Model evaluations should therefore compare the same model\u2019s cost and task success across commonly used harnesses.
file: `data/blog/harness-x-model.0af74054a7.json`
> Harness complexity should therefore be treated as an empirical trade-off.
