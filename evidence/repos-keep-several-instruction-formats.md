---
status: dropped
dropped_why: "verifier b81, log 12348: how many repos keep several formats says nothing about files loading into one context or about precedence"
name: Many repos keep several instruction-file formats
kind: finding
attached_to:
  - {to: state-precedence-between-instruction-files, as: evidence+}
---
Among top-popularity repositories with agent instruction files, 42.2% keep more than one format (such as AGENTS.md and CLAUDE.md).

## Sources
- notes/items/arxiv-org-abs-2611-02383.md: Section 3, 3,387 files from 1,000 repositories

## History
- 2026-11-17 b81: created from the agent instruction-file template study
- 2026-11-17 f-b81: dropped (verifier b81, log 12348: how many repos keep several formats says nothing about files loading into one context or about precedence)
