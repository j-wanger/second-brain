---
name: Unwrap shell wrappers and drop free text before matching a command
kind: technique
attached_to:
  - {to: checks-judged-by-action, as: technique}
---
Before matching a guard pattern, split the command as a shell does, unwrap sudo, env, sh -c, eval and find -exec, and drop free text such as echo words, grep patterns and commit messages.

## Sources
- notes/items/gh-ryanalberts-best-of-agent-harnesses-tree-main-skills-rules-to-guards.md: _shell_facts and matches in scripts/rules_guard.py; a rule fires when any view matches; unmeasured
- notes/items/gh-dicklesworthstone-destructive-command-guard.md: dcg normalizes away sudo, env and nohup wrappers, env assignments and absolute paths, and classifies quoted spans such as a commit message as data; ambiguous spans count as executed (unmeasured)
- sources/repos/Dicklesworthstone__destructive_command_guard.md: context.rs span kinds: interpreter -c and -e arguments are always checked as code, single-quoted strings skipped as data, heredoc bodies escalated
- sources/repos/avtak__divan.md: guard.py matches each simple command rebuilt from shell words, drops git's global flags and skips quoted mentions; text it cannot parse is matched whole, so it fails closed

## History
- 2026-11-16 b47: created from the rules-to-guards study
- 2026-11-17 b72: Sources line from dcg
- 2026-11-17 b91: Sources line added, from the destructive_command_guard repository
- 2026-11-17 b115: Sources line from the divan repo study; statement unchanged
