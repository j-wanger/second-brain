---
name: Score generated suggestions in a second call and filter on the score
kind: technique
attached_to:
  - {to: independent-verifier, as: technique}
---
After generating suggestions, a second model call scores each 0-10 with a rationale; a score of 0 drops it and a threshold filters the rest. If that call fails, a fallback score is used and marked as not model-assigned.

## Sources
- sources/repos/The-PR-Agent__pr-agent.md: self_reflection.md and pr_code_suggestions.py (fallback 7); the docs say models struggle to generate and rank well in one pass; unmeasured

## History
- 2026-11-17 b106: created from the PR-Agent repo study
