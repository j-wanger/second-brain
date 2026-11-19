---
name: Most of CaMeL's attack reduction came from its architecture, not its policies
kind: finding
attached_to:
  - {to: untrusted-input-cannot-choose-actions, as: mixed}
---
On AgentDojo, successful attacks fell from 75 to 11 for Claude 4 Sonnet, 297 to 1 for Gemini 2.5 Flash and 163 to 0 for Gemini 2.5 Pro; without policies Claude fell to 13, all residuals in travel.

## Sources
- sources/repos/google-research__camel-prompt-injection.md: analysis.ipynb output, counts not rates; the README says the implementation might not be fully secure

## History
- 2026-11-17 b129: created from the CaMeL repo study
- 2026-11-18 f-assess: attached to untrusted-input-cannot-choose-actions as evidence- (assessment item 6): the full by-construction design still let 11 attacks succeed for one model (all in travel), so it cut but did not remove injection
- 2026-11-18 x: attached both for and against untrusted-input-cannot-choose-actions; now one mixed attachment (owner ruling: mixed type)
