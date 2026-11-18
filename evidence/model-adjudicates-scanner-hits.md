---
name: A model adjudicates scanner hits, leaning confirmed when unsure
kind: technique
attached_to:
  - {to: checks-judged-by-action, as: technique}
---
A model labels each deterministic scanner hit confirmed, false positive or downgraded, and is told to lean confirmed when uncertain, marking a false positive only when it can clearly explain why the content is not a risk.

## Sources
- sources/repos/redhat-community-ai-tools__harness-eval.md: rubric/prompts/adjudication.py, content cut to 8000 characters (unmeasured)

## History
- 2026-11-18 b152: created from the harness-eval repo study
