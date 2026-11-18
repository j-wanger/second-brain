---
name: Put a tool's usage rule in its own description
kind: technique
attached_to:
  - {to: small-always-loaded-layer, as: technique}
---
Write each usage rule into the description of the tool it governs, such as "do not poll repeatedly" on a status tool and "do not cancel because a child is slow" on a cancel tool.

## Sources
- notes/items/gh-open-inspect-background-agents.md: get-child-status and cancel-child tool text; unmeasured
- sources/repos/AlexParamonov__pi-subagents-lite.md: pi-subagents-lite: the status tool says not to poll since completions are pushed; the child's message tool forbids routine progress, passing test results and completion summaries; unmeasured
- sources/repos/omnara-ai__omnara.md: internal/toolcatalog/subagent_tools.go: the spawn tool's description says the task must be self-contained, never to guess a pending result, to relay what matters, and not to poll
- sources/repos/open-inspect__background-agents.md: packages/sandbox-runtime/src/sandbox_runtime/harness/tools.py: spawn-child only on an explicit request, no polling, no cancel as cleanup (unmeasured)

## History
- 2026-11-16 b37: created from Open-Inspect background agents
- 2026-11-16 f-b37: moved from enforce-advice-at-action-points to small-always-loaded-layer, beside place-fact-on-lowest-timely-level (verifier b37, log 5133): a rule in tool text is advice held in context with no check; 'where the action happens' dropped from the statement for the same reason
- 2026-11-17 b87: refined with a second pi-subagents-lite note; statement unchanged
- 2026-11-18 b145: Sources line from the Omnara repo study; statement unchanged
- 2026-11-18 b146: Sources line from the Open-Inspect repo study
