---
repo: doug-leith__claude-python-test-quality
url: https://github.com/doug-leith/claude-python-test-quality
commit: 4853f3737bef567d6931dbca3f2a224e1960d5b8
studied: 2026-11-16
files_read: [README.md]
---
Reproducibility archive (a single zip, not unpacked here) for a paper comparing the quality of Claude-written Python tests with human-written tests from established open-source projects.

## Items

### 1. finding: Under one-sided non-inferiority bounds, tests written by Claude Sonnet/Opus 4.6 and later are no weaker than human-written tests from Django, Pandas and other projects, scoring hundreds of tests per corpus
file: `README.md`
> Hundreds of tests per corpus are scored under one identical protocol. Using one-sided
> non-inferiority bounds, we find that tests written by recent Claude models (Sonnet/Opus
> 4.6 and later) are no weaker than the human-written corpora.
limits: none stated in the README; per-corpus numbers, bounds and setup live in the zip archive and paper, which were not read here.

### 2. instance: Agent-written tests judged one by one via three independent fault-injection protocols plus a seven-axis design rubric that cross-validate each other, on tests from real tools rather than synthetic targets (unmeasured)
file: `README.md`
> - The AI-written corpora are tests from real tools, not synthetic tests generated in
>   isolation against a fixed target — the setup used by most other AI-test-generation
>   studies.
> - Every test is individually scored under three independent fault-injection protocols
>   plus a seven-axis qualitative design rubric, allowing the methods to cross-validate
>   each other.
> - Tests are scored individually rather than at suite level, identifying exactly which
>   specific tests need attention.
