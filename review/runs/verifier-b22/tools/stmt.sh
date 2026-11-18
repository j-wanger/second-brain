#!/bin/bash
# usage: stmt.sh slug... -> statement (body first para) at start commit, concept or evidence
cd /private/tmp/claude-501/-Users-jwang-second-brain/b07068a6-6441-435a-9399-22ebdf8ecae3/scratchpad/vm/clean1
for s in "$@"; do
 for d in concepts evidence; do
  if git cat-file -e 13edfaf73bb68d93e517e28a24982a4a5945dc1d:$d/$s.md 2>/dev/null; then
   echo "## $d/$s"; git show 13edfaf73bb68d93e517e28a24982a4a5945dc1d:$d/$s.md | awk 'BEGIN{c=0} /^---$/{c++; if(c==2){getline; while($0==""){getline}; print; exit}} c==1 && /^(name|parent|attached_to|  - )/{print "  ["$0"]"}'
  fi
 done
done
