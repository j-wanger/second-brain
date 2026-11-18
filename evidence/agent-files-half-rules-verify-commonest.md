---
name: Half of agent-file statements are rules; verify-before-done leads
status: dropped
kind: finding
attached_to:
  - {to: enforce-advice-at-action-points, as: evidence+}
---
In a census sample of agent instruction files (median 818 words), 51.4% of statements were rules and 35.2% descriptions; the commonest rule, verify before declaring work done, appeared in 46.3% of files, test writing in 44.1%.

## Sources
- sources/repos/pzarzycki__github-coding-metastudy.md: model-coded sample of 1,198 files and 61,772 statements; a human blind reading agreed on kinds at kappa 0.33-0.40 and on subject area in 43-50%; a later snapshot of the census behind most-directives-give-no-reason

## History
- 2026-11-18 b150: created from the agent-file census companion site
- 2026-11-18 f-b150: dropped (verifier b150, log 20036): verifier b150 logs 20036, 20037, 20039: shares of statements by kind and the commonest rule support no claim of enforce-advice-at-action-points or any held idea; prevalence only (store_gap); the '(median 818 words)' it added also belonged to the full census, not the coded sample
