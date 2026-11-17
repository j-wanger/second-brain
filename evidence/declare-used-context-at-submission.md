---
name: Ask the agent at submission which code it used
kind: technique
attached_to:
  - {to: separate-retrieval-from-use, as: technique}
---
To separate explored from used context, intercept the agent when it first tries to submit and ask for a machine-parseable list of file paths and line ranges used for the patch; only that block counts as final context.

## Sources
- sources/repos/EuniAI__ContextBench.md: context_aware.py and extract.py PATCH_CONTEXT; read-set-from-tool-logs records a note's objection that tagging changes what is measured

## History
- 2026-11-17 b92: created from the ContextBench repo study
