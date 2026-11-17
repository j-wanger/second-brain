---
name: "Ask a blind test designer for basic, edge and large-input tests"
kind: technique
attached_to:
  - {to: checker-sees-intent-not-code, as: technique}
---
Prompt the test designer, which sees only the task and signature, for three groups of tests: basic, edge, and large-scale inputs. Large-input tests cost runtime and can flake under timeouts.

## Sources
- notes/items/arxiv-org-abs-2312-13010.md: prompts/test_designer_humaneval_prompt_update.txt

## History
- 2026-11-16 b55: created, from the AgentCoder paper note
