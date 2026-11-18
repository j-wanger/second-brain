---
name: Graph edges inferred from text mentions gave only false flow findings
kind: finding
attached_to:
  - {to: checks-judged-by-action, as: evidence+}
---
In a corpus study of an agent-config checker, all nine cross-component credential-flow findings were false positives, because graph edges were inferred from textual mentions; edges now come only from explicit invocation constructs.

## Sources
- sources/repos/redhat-community-ai-tools__harness-eval.md: CHANGELOG; corpus size for this study not given

## History
- 2026-11-18 b152: created from the harness-eval repo study
