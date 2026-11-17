---
name: Place each check by its false-positive bar
aliases: [blocking versus advisory tiers]
kind: technique
attached_to:
  - {to: checks-judged-by-action, as: technique}
  - {to: enforce-advice-at-action-points, as: technique}
---
Blocking checks have zero effective false positives, cover correctness only and give a mechanical fix where possible; advisory review checks give fix guidance and stay under a stated false-positive rate. Style goes to review.

## Sources
- notes/items/doi-org-10-1145-3188720.md: compiler errors versus code-review warnings; the 10% review bar was "chosen somewhat arbitrarily"
- notes/items/aider-chat-docs-usage-lint-test-html.md: aider's automatic fix loop runs only fatal lint codes (parse errors, undefined names); style rules stay out
- notes/items/arxiv-org-abs-2606-26300.md: the evaluator metric depends on use: filtering needs few false positives, a small candidate pool also few false negatives, RL good ranking and spread (unmeasured)
- notes/items/gh-mykytastel-repopilot.md: do not gate on test-weakening signals with 20 to 70% precision on small samples; feed the reviewer instead (the note's judgement)
- notes/items/gh-redhat-community-ai-tools-harness-eval.md: rules carry an effect: block for a decidable defect, policy, signal for a heuristic match, advice; heuristic rules can never gate, pinned by a test

## History
- 2026-11-16 b11: created from the Google static analysis study
- 2026-11-16 b12: Sources line from aider's lint and test loop
- 2026-11-16 b17: Sources line from The Verification Horizon; statement unchanged
- 2026-11-16 b32: Sources line added, from OpenAI's code-verification post
- 2026-11-16 f-b32: OpenAI code-verification Sources line removed (verifier b32, log 4238): splitting training-time from human-facing verifiers shares the topic, not the blocking-versus-advisory statement; now an unmeasured gloss on checks-judged-by-action
- 2026-11-16 b46: Sources line from RepoPilot
- 2026-11-16 f-b47: Sources line from the harness-eval study (verifier b47, log 6947: logged but never written)
