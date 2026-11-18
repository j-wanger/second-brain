---
name: CaMeL's utility cost varied widely by model
kind: finding
attached_to:
  - {to: untrusted-input-cannot-choose-actions, as: evidence+}
---
On AgentDojo, native tool calling against CaMeL completed 86.6% vs 74.2% of tasks for Claude 4 Sonnet, 73.2% vs 41.2% for Gemini 2.5 Pro and 84.5% vs 77.3% for o3 High; Gemini's travel utility fell to 0.0%.

## Sources
- sources/repos/google-research__camel-prompt-injection.md: analysis.ipynb output, not paper text; 95% binomial intervals wide per suite; the README warns the interpreter likely contains bugs

## History
- 2026-11-17 b129: created from the CaMeL repo study
