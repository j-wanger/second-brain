---
name: Cut long test logs to head and tail before an analyst reads them
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
Before an analysis agent reads a test log over 600 lines, keep the first and last halves of that budget with an omission marker; show the eval script without its test patch and patches over 10000 characters as touched-file lists.

## Sources
- sources/repos/DeepSoftwareAnalytics__swe-factory.md: test_analysis_agent.py, MAX_LINE_NUM
- sources/repos/GAIR-NLP__OpenSWE.md: test_analysis_agent.py and agents_manager.py; the eval script is also shown as a skeleton without the test patch; unmeasured

## History
- 2026-11-17 b91: created from the SWE-Factory repository
- 2026-11-17 m-b91: shrink-logs-and-patches-for-analyser (b94, OpenSWE, which reuses the same test_analysis_agent.py) merged in: the same 600-line head-tail log cut; its Sources line moved here and the statement widened by its patch-to-file-list rule
