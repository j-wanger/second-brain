---
name: A code-search tool arm scored lower and used more output tokens
kind: finding
attached_to:
  - {to: cost-beside-accuracy, as: evidence+}
---
In an end-to-end run on two repositories, the plain baseline beat a code-search tool configuration on mean score (0.45 vs 0.24, 0.55 vs 0.47) while the tool arm used 2.4x and 1.4x the output tokens.

## Sources
- sources/repos/sjarmak__codeprobe.md: reports/e2e-verification-2026-04-09.md; 5 tasks per repo, one run, one model; several tasks hit a 180s timeout; ground truth from grep only; pass rates tied

## History
- 2026-11-18 b155: created from the codeprobe repo study
