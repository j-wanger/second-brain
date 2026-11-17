---
name: A vendor reported semantic code search halved tokens against grep
kind: finding
attached_to:
  - {to: hybrid-retrieval, as: evidence+}
---
A vendor benchmark of 50 tasks, cited in a guide, reported that adding semantic code search to a coding agent used about 2x fewer tokens than grep-based workflows at similar or better judged quality.

## Sources
- sources/repos/affaan-m__ECC.md: the-longform-guide.md cites mgrep's own benchmark; not run in the repo; no model, trial count or judge setup stated

## History
- 2026-11-17 b110: created from the ECC repo study
