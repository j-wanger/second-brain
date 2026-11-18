---
name: Truncated tool output tells the agent what to do next
kind: technique
attached_to:
  - {to: tool-output-states-its-limits, as: technique}
---
Paginate, filter and truncate tool output with defaults, such as a 25,000-token cap per response, and when truncating tell the agent what to do next.

## Sources
- notes/items/anthropic-com-engineering-writing-tools-for-agents.md: Claude Code cap cited by the post
- notes/items/gh-openautocoder-live-swe-agent.md: Live-SWE-agent cuts output over 10,000 characters to head and tail and suggests building a viewer tool
- notes/items/swebench-com-bash-only-html.md: output over 10,000 characters cut to the first and last 5,000, with a warning to narrow the command
- sources/repos/EuniAI__ContextBench.md: context-aware mini-SWE-agent config replaces output over 10000 characters with a warning to narrow the command, the first 5000 characters and an elided count
- sources/repos/BoundaryML__baml.md: describe_command.rs; a soft default budget on an agent-facing CLI, whose marker gives lines shown, the total and the exact budget value that shows everything
- sources/repos/MITIBM-FastCoder__PerfAgent.md: PerfAgent gso.yaml: same 10000-character cut, advising head, grep or a file
- sources/repos/Qin-sor__agent-context-lab.md: harness/tools.py truncates results over 6000 characters, stating the full length and telling the model to process the full data with run_python
- sources/repos/SWE-agent__mini-swe-agent.md: swebench.yaml: output of 10000 characters or more keeps the first and last 5000, an elided count and a warning to redirect to a file and search it
- sources/repos/YanShuo1992__PCE.md: output over 10000 characters shows the first and last 5000, the elided count, and a hint to use head, tail, sed or a narrower pattern
- sources/repos/continuedev__continue.md: the cn CLI caps file reads at 100000 characters or 5000 lines, divided by the number of parallel tool calls, refusing with advice to use head, tail, sed or grep; terminal output keeps its tail; unmeasured
- sources/repos/augmentcode__augment-swebench-agent.md: a file view over 200000 characters is clipped with a note telling the agent to find line numbers with grep -n and retry; unmeasured
- sources/repos/facebookresearch__context-language-models.md: prompts.yaml keeps the first and last 5000 characters and suggests head, tail, sed, a narrower grep or redirecting to a file
- sources/repos/facebookresearch__swe-sweep.md: mini_swe_agent.yaml keeps the first and last 5000 of output over 10000 characters, advising a narrower command or a file to search
- sources/repos/gastownhall__beads.md: the beads MCP server replaces lists over 20 results with a 5-item preview, the total count and a hint to filter, and serves a light tool catalog with detail on request
- sources/repos/kucherenko__jscpd.md: MCP tool lists capped at 100 by default with the full count always returned; a cut list notes to pass a higher limit (unmeasured)
- sources/repos/langchain-ai__deepagents.md: _overflow_clip.py head-slices a trailing read_file result on overflow and appends a notice pointing back to the original file path; other large results are offloaded and stubbed; unmeasured

## History
- 2026-11-16 b49: created from Anthropic's writing-tools post
- 2026-11-16 b53: Sources line from Live-SWE-agent
- 2026-11-17 b78: Sources line from the SWE-bench Bash Only board
- 2026-11-17 b92: Sources line from the ContextBench repo study
- 2026-11-17 f-b90: verifier b90 (log 13347): Sources line from BAML's describe CLI, which b90 had filed as the rival technique budget-marker-names-the-flag; that file removed
- 2026-11-17 b98: Sources line from the PerfAgent repo study
- 2026-11-17 b100: Sources line from the Live-SWE-agent repo study
- 2026-11-17 b102: Sources line from the agent-context-lab repo note (sources/repos path)
- 2026-11-17 b104: Sources line from the mini-swe-agent repo study
- 2026-11-17 f-b100: Sources line from the live-swe-agent repo study (sources/repos) removed (verifier b100, log 14501): notes/items/gh-openautocoder-live-swe-agent.md already cites the same 10,000-character head-and-tail cut from this repository; one design counted once (precedent: verifier b92); statement unchanged
- 2026-11-17 b108: Sources line from the PCE repo
- 2026-11-17 b120: Sources line from the Continue repo study; statement unchanged
- 2026-11-17 f-b115: Sources line from the Augment SWE-bench agent repo, moved from overflow-read-becomes-retry-notice (verifier b115); statement unchanged
- 2026-11-17 b125: Sources line added from the Context Language Models repo study
- 2026-11-17 b125: Sources line added from the SWE-sweep repo study
- 2026-11-17 b127: Sources line from the beads repo study; statement unchanged
- 2026-11-17 f-b125: verifier b125 (log 17340): SWE-sweep repo Sources line removed; its mini_swe_agent.yaml is mini-swe-agent's template, already cited
- 2026-11-18 b136: Sources line added from the jscpd repo study
- 2026-11-18 b137: Sources line from the deepagents repo study
