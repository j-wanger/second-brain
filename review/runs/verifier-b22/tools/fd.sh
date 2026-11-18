#!/bin/bash
# per-file diff
cd /private/tmp/claude-501/-Users-jwang-second-brain/b07068a6-6441-435a-9399-22ebdf8ecae3/scratchpad/vm/clean1
git diff -U0 13edfaf73bb68d93e517e28a24982a4a5945dc1d 59bfd2e -- "$@" | grep -vE '^(index|@@|diff --git|\+\+\+|---)'
