---
name: Clear old tool results before summarizing
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
Clearing old tool results from the context is the lightest form of compaction.

## Sources
- notes/items/anthropic-com-engineering-effective-context-engineering-for-ai-agents.md: long-horizon section; guidance
- notes/items/arxiv-org-abs-2604-03515.md: OpenCode prunes old tool outputs beyond the latest 40k tokens before it summarizes
- sources/repos/Qin-sor__agent-context-lab.md: harness/context.py replaces old tool results over 150 estimated tokens with a placeholder giving their size and asking to re-call the tool, keeping the last 6 messages
- sources/repos/UKGovernmentBEIS__inspect_ai.md: Inspect edit compaction clears thinking beyond the last turn and tool results beyond the 3 most recent, leaving a placeholder; tool_search results, which carry tool definitions, are never cleared
- sources/repos/aisa-group__compaction.md: prunes backward, skipping the last 2 user turns and protecting the newest 40,000 tokens of tool output and the skill tool; acts only if over 20,000 tokens are freed, leaving a cleared placeholder
- sources/repos/china-qijizhifeng__agentic-harness-engineering.md: AHE stubs tool results older than the last 10 iterations at 0.75 of 220000 tokens
- sources/repos/google-gemini__gemini-cli.md: toolOutputMaskingService.ts protects the newest 50000 tool tokens, and once 30000 prunable tokens build up behind them writes older outputs to files, keeping a 250-character head and tail and the path
- sources/repos/kayba-ai__agentic-context-engine.md: recursive_agent.py microcompact replaces all but the 3 most recent tool results with a re-inspect placeholder, and model summary runs only if nothing was cleared
- sources/repos/kenneth-ge__opencode-context-engineering.md: compaction.ts, the same OpenCode prune: skip the last 2 user turns, protect the newest 40,000 tokens of tool output and skill outputs, prune only if over 20,000 tokens are freed
- sources/repos/openai__openai-agents-python.md: src/agents/extensions/tool_output_trimmer.py: tool outputs older than the last 2 user turns and over 500 characters become a labelled 200-character preview (unmeasured)

## History
- 2026-11-16 b58: created from Anthropic's context engineering post
- 2026-11-17 b80: Sources line from the scaffold taxonomy
- 2026-11-17 b102: Sources line from the agent-context-lab repo note (sources/repos path)
- 2026-11-17 b107: Sources line from the Inspect repo
- 2026-11-17 b111: Sources line from the aisa-group compaction fork repo study; statement unchanged
- 2026-11-17 b118: Sources line from the AHE repo study; statement unchanged
- 2026-11-17 b129: Sources line from the Gemini CLI repo study; statement unchanged
- 2026-11-17 b134: Sources line from the Agentic Context Engine repo study
- 2026-11-18 b135: Sources line from the opencode-context-engineering repo study; statement unchanged
- 2026-11-18 f-b146: Sources line from the OpenAI Agents SDK repo study, moved from the dropped rival trim-old-tool-outputs-to-labeled-preview (verifier b146, log 19638); statement unchanged
- 2026-11-18 f-b135: kenneth-ge__opencode-context-engineering line removed (verifier b135, log 18587): the same upstream OpenCode prune is already listed from another fork
