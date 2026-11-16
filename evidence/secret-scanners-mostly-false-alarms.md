---
name: Most secret scanners raised mostly false alarms
kind: finding
attached_to:
  - {to: checks-judged-by-action, as: evidence+}
---
On SecretBench, five of nine secret scanners were under 7% precision. Gitleaks reached precision 0.46 with recall 0.86; GitHub's scanner precision 0.75 with recall 0.03. Live verification raised TruffleHog from 6% to 90% precision.

## Sources
- notes/items/arxiv-org-abs-2307-00714.md: tool versions from 2022-2023; the benchmark was mined with Gitleaks and TruffleHog rules, favouring them; live verification sends each candidate secret to the vendor's API

## History
- 2026-11-16 b12: created from the secret-detection tools study
