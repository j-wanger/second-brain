#!/bin/bash
# show diff lines (added/removed) of files that mention source $1, with file headers
python3 - "$1" <<'PY'
import re,sys
key=sys.argv[1]
d=open('/private/tmp/claude-501/-Users-jwang-second-brain/b07068a6-6441-435a-9399-22ebdf8ecae3/scratchpad/vm/b22.diff').read()
for f in re.split(r'(?m)^diff --git ',d)[1:]:
    if key not in f: continue
    head=f.split('\n',1)[0].split(' b/')[-1]
    new='new file mode' in f
    print('=====',head,'(NEW)' if new else '')
    for l in f.split('\n'):
        if l.startswith(('+++','---')): continue
        if l.startswith(('+','-')):
            if new or key in l or l.startswith('-') or 'b22' in l: print(l[:900])
PY
