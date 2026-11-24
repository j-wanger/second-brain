---
repo: Aider-AI__aider
lens: coverage
---
## Items

### technique: Aider computes each release's share of new code it wrote from git attribution. A commit counts as aider's when its subject starts 'aider:' or carries a 'Co-authored-by: aider' trailer. Blame lines are then counted over source files, not docs or prompt files
file: `aider/website/docs/faq.md`
> [Aider is tightly integrated with git](/docs/git.html) so all
> of aider's code changes are committed to the repo with proper attribution.
> The 
> [stats are computed](https://github.com/Aider-AI/aider/blob/main/scripts/blame.py)
> by doing something like `git blame` on the repo,
> and counting up who wrote all the new lines of code in each release.
> Only lines in source code files are counted, not documentation or prompt files.
file: `scripts/blame.py`
>         if lower_subject.startswith("aider:") or "co-authored-by: aider" in lower_full:
>             author += " (aider)"
decision: evaluation/10 (mechanism): Plain telemetry where code can count: how much of the shipped work the agent authored in real use, with no labeller and no survey.
