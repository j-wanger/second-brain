---
name: Linter and scanner findings fed back cut most issue kinds except errors
kind: finding
attached_to:
  - {to: feedback-names-the-failure, as: evidence+}
---
Feeding linter and security-scanner findings back to a model cut insecure snippets from about 44% to 13-15%, convention findings from about 85% to 11-33%, and warnings from about 57% to 11-22%; error findings fell only from about 20% to 14-16%.

## Sources
- notes/items/arxiv-org-abs-2508-14419.md: section IV; GPT-4o, 470 prompts, no seeds or significance tests

## History
- 2026-11-16 b50: created from the static-analysis feedback loop paper
