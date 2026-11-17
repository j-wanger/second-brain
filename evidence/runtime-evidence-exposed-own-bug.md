---
name: Runtime failure evidence let agents fix a bug in their own earlier work
kind: finding
attached_to:
  - {to: self-correction-needs-external-signal, as: evidence+}
  - {to: own-unchecked-output-compounds, as: evidence+}
---
When injected prior history had silently dropped a retry loop from the code, three models each passed 0/5; adding a log showing the resulting failures raised them to 4/5, 2/5 and 4/5.

## Sources
- notes/items/gh-promtengineer-context-rot-lab.md: one task, 5 runs per cell, not significant by sign test; the bug is planted in files, and no clean-plus-evidence control separates evidence from naming the failure
- sources/repos/PromtEngineer__context-rot-lab.md: README table and lab.py's canary log; the authors call it a demonstration, not a benchmark; models Qwen3.8 Flash-Next, Qwen3.8 27B, Gemini 3.8 Flash at low reasoning effort

## History
- 2026-11-16 b60: created from the context-rot-lab repo study
- 2026-11-17 b102: Sources line from the context-rot-lab repo note (sources/repos path)
