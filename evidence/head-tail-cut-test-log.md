---
name: Cut long test logs to head and tail before an analyst reads them
kind: technique
attached_to:
  - {to: reduce-bulky-input-before-the-model-reads-it, as: technique}
---
Before an analyst reads a test log over 600 lines, keep the first and last halves of that budget, numbered, with an omission marker; show the eval script without its test patch and patches over 10000 characters as touched-file lists.

## Sources
- sources/repos/DeepSoftwareAnalytics__swe-factory.md: test_analysis_agent.py, MAX_LINE_NUM
- sources/repos/GAIR-NLP__OpenSWE.md: test_analysis_agent.py and agents_manager.py; build logs as well as test logs are cut this way; the eval script is also shown as a skeleton without the test patch; unmeasured

## History
- 2026-11-17 b91: created from the SWE-Factory repository
- 2026-11-17 m-b91: shrink-logs-and-patches-for-analyser (b94, OpenSWE, which reuses the same test_analysis_agent.py) merged in: the same 600-line head-tail log cut; its Sources line moved here and the statement widened by its patch-to-file-list rule
- 2026-11-17 f-m-b91: 'numbered' restored to the statement (verifier m-b91, log 13944): the merge dropped a claim SWE-Factory states and the pre-merge statement carried; 'an analysis agent' shortened to 'an analyst' for the word cap
- 2026-11-17 f-fix-b95: OpenSWE's build logs restored on its Sources line (verifier fix-b95, missed item; verifier m-b91.2): the m-b91 merge had narrowed 'logs' to 'test log', and the statement has no room within 40 words
- 2026-11-19 b169: moved from keep-loaded-context-small to assemble-one-shot-prompt-by-part (consolidation): per-part cut of an analyst's log and patch input
- 2026-11-19 f-b169: verifier b169 (log 22565, 22640): moved from assemble-one-shot-prompt-by-part to reduce-bulky-input-before-the-model-reads-it (technique): cutting a log to head and tail and large patches to file lists before the model reads them is that idea's claim; this is the live survivor of the merged stub shrink-logs-and-patches-for-analyser, whose attachment is inert
