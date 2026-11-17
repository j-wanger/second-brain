---
repo: dropbox__changes
url: https://github.com/dropbox/changes
commit: 37e23c3141b75e4785cf398d015e3dbca41bdd56
studied: 2026-11-16
files_read: [README.rst, docs/index.rst, docs/internals/snapshots.rst, changes/web/auth.py, changes/backends/jenkins/generic_builder.py]
---
Dropbox's unmaintained build coordinator and CI reporting service built on Jenkins (Python web app, models, Jenkins/Phabricator integrations).

## Nothing general

It is a pre-LLM CI system with no agents, prompts, context handling, memory or model evaluation; its build-snapshot and test-reporting machinery is generic software engineering with no agent angle.
