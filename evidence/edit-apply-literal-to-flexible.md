---
name: Apply edits from the most literal to the most flexible method
kind: technique
attached_to:
  - {to: tool-interface-is-context, as: technique}
---
Apply a model's edit by trying methods from most literal to most flexible: exact search and replace, then a git cherry-pick, then diff-match-patch, each after blank-line and relative-indentation preprocessing.

## Sources
- sources/repos/Aider-AI__aider.md: search_replace.py; the 9X ablation on flexible patching is in flexible-patching-cut-edit-errors

## History
- 2026-11-17 b87: created from the aider repo note
