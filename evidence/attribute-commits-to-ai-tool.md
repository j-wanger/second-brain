---
name: Attribute commits to an AI tool by identity and trailer rules
kind: technique
attached_to:
  - {to: record-harness-version, as: technique}
---
Attribute each commit to the coding tool that made it by rules on actor login, author email, author name and Co-authored-by trailers. In a 100-commit check, 99 of 99 verifiable commits were attributed correctly.

## Sources
- notes/items/arxiv-org-abs-2603-28592.md: collection/config/tools.py; misses AI commits without explicit trailers
- notes/items/arxiv-org-abs-2602-00409.md: substring match of agent names in the author or Co-authored-by trailer gave 48,563 agent commits, 100% precise on 500 hand checks
- notes/items/arxiv-org-abs-2602-09185.md: AIDev finds agent PRs by one signature per agent (branch prefix, bot author, or body footer), searched in time windows to stay under the 1,000-result cap
- notes/items/arxiv-org-abs-2602-09185.md: a branch prefix alone matched non-agent Copilot PRs, so the account was also required; the Claude footer check claims 99.8% recall on a 160k-PR sample
- sources/repos/Niruthiha__AI-AI-CodeReviews.md: tiered signatures: the agent's own body trailer is definitive, a bot login strong, a branch prefix weak and never enough alone
- sources/repos/andrehora__agent-mock-detection.md: process_repos.py

## History
- 2026-11-17 b74: created from the AI commit debt study (2603.28592)
- 2026-11-17 b79: Sources line from the over-mocking study
- 2026-11-17 b79: two Sources lines from the AIDev dataset paper
- 2026-11-17 b100: Sources line from the AI-AI code review replication package
- 2026-11-17 b113: Sources line from the agent-mock-detection repository; statement unchanged
