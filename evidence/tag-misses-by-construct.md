---
name: Tag each miss with its enclosing code construct
kind: technique
attached_to:
  - {to: error-analysis-before-evaluators, as: technique}
---
Tag each untested changed line with its deepest enclosing construct (assignment, if, try-catch, throw), so misses read as a pattern, such as error handling left untested, rather than as separate facts.

## Sources
- notes/items/arxiv-org-abs-2607-18057.md: miss_type_analysis_srcml.py with srcML node categories, following Zhu et al.

## History
- 2026-11-16 b13: created from the agentic PR coverage study
