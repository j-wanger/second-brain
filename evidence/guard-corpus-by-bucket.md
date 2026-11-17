---
name: Test a guard on a labelled corpus split into must-block, look-alike and bypass buckets
kind: technique
attached_to:
  - {to: measure-checker-on-a-panel, as: technique}
---
Keep a guard's test corpus in buckets (true positives, false positives or look-alikes, bypass attempts, edge cases), give each case a stable id and expected decision, and run it as a table test.

## Sources
- notes/items/gh-dicklesworthstone-destructive-command-guard.md: dcg tests/corpus with canonical.toml, declared not to change; 171 test files

## History
- 2026-11-17 b72: created from dcg (Destructive Command Guard)
