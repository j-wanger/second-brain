---
repo: andrehora__agent-mock-detection
url: https://github.com/andrehora/agent-mock-detection
commit: 5c23dd9b47e39b0b3494f0f38824967a052832e8
studied: 2026-11-16
files_read: [README.md, src/process_repos.py, src/stats_repos.py, repos/repos-claude.txt]
---
Mining scripts for an MSR 2026 study of whether coding agents write over-mocked tests, comparing agent and human test commits across GitHub repositories. The repo holds no result numbers; results are in the paper and a Zenodo dataset.

## Items

### 1. technique: Commits are attributed to coding agents by case-insensitive substring match of the author name and parsed Co-authored-by trailer names against a list of agent names (Claude, Cursor, Copilot, Aider, OpenHands, Devin and others).
file: `src/process_repos.py`
> CLAUDE_AGENT = ["claude"]
> CURSOR_AGENT = ["cursor", "cursor agent"]
> COPILOT_AGENT = ["copilot", "copilot-swe-agent"]
file: `src/process_repos.py`
> def is_commit_authored_by(agent_names: list, author_names: set) -> bool:
>     _author_names_lower = {a.lower() for a in author_names}
>     return any(agent_name.lower() in author for agent_name in agent_names for author in _author_names_lower)
file: `src/process_repos.py`
>             r"^Co-authored-by:(.*)<(.*?)>$",

### 2. technique: Mock use in a commit is detected from test-double identifiers (mock, stub, spy, fake, monkeypatch, patch decorators) in added test lines, excluding identifiers also present in deleted lines, so moved code is not counted as new mocking.
file: `src/process_repos.py`
> TEST_DOUBLE_TYPES = ['dummy', 'dummies', 'stub', 'spy', 'spies', 'mock', 'fake', 'monkeypatch', 'monkey_patch']
file: `src/process_repos.py`
>     deleted_mock_identifiers, deleted_patch_identifiers = find_deleted_mock_identifiers(test_files)
