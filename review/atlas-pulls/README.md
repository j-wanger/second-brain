# Atlas exports for `./sb batch pull`

`./sb batch pull DIR` replaces the sign-off cache (`consumption/agreed.json`), the proposal decisions (`review/proposal-decisions.json`) and appends owner answers (`review/owner-answers.jsonl`, `sources/owner/*-answer-*.md`) only from a **complete snapshot** of the Atlas database. A partial export could otherwise erase a direct sign-off or invent a withdrawal, so pull refuses it and changes nothing.

## Making an export
1. Read both collections of the Atlas artifact (https://claude.ai/artifact/Mhf82dqFWad7Sg9HgoZ6aX) with the artifact database connector: `list` on `state` and on `proposals`, `query.limit` 1000, `out_dir` = this folder's new dated subfolder. Page with `next_cursor` until none is returned.
2. Write `DIR/export.json` only after every page of both collections has been saved:
   `{"complete": true, "state_documents": <files in DIR/state>, "proposals_documents": <files in DIR/proposals>, "source": "<artifact url>", "read_with": "<tool and query>", "read_at": "<ISO time>", "cursor_exhausted": true}`
3. Run `./sb batch pull DIR`. It refuses (exit 1, nothing changed) when the manifest is missing, does not say `complete: true`, or its counts do not match the files present.

Each export is kept here, committed, as the source record of what was pulled.
