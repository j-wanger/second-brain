---
name: Size an always-loaded code map from the model's window and fit it by search
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
Set the code-map budget to the model's input window divided by 8, clamped to 1,024-4,096 tokens and larger when no files are open, then binary-search how many top-ranked entries to render so it lands within 15 percent of the budget.

## Sources
- notes/items/gh-aider-ai-aider.md: models.py get_repo_map_tokens and get_ranked_tags_map_uncached; the map is resent every turn, one exposure choice among several (the note's caution)
- sources/repos/Aider-AI__aider.md: repomap.py: binary search accepts a map within 0.15 relative error; with no files in chat the budget is multiplied by 8, up to the context window minus 4096

## History
- 2026-11-17 b73: created from the aider repo study
- 2026-11-17 b87: refined with the aider repo note; statement unchanged
