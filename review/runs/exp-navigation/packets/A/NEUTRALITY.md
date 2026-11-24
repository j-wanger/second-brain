# Packet A: neutrality and leak check

Checked: DESIGN.md, A/CHOICE.md, A/packet.md, A/code/. packet.md not edited.

## Verification done

- Parent `e9e2cd90` = 2026-09-29 11:54:45 -0400; `git log e9e2cd90..ec7c17c0` holds only the anchor (2026-10-02 13:47:43 -0400). Confirmed.
- code/: all 13 files byte-identical to `git show e9e2cd90:<path>`. `templates__python__template__tests__AGENTS.md` maps to `templates/python/template/{% if not adopt %}tests{% endif %}/AGENTS.md` (the name drops the jinja condition; content identical).
- Owner quotes checked at source, all dated before the anchor: AGENTS.md "(Jake, 2026-09-09)"; nana-pi `docs/sessions/2026-09.md` at parent ("incorrect priorities and overspend", "lets try", "blank folder", "packaged into the nana-pi install", objective line); `e9e2cd90` commit message ("what desks..."); nana-agent-loop 09-18 "way overbuilt"; 10-02 (1) heading quote and 10-02 (2) three corrections plus "availability formula" (committed 10-01 21:26 to 23:02 -0400); rulings memory file (completion gate, sprint pushback, domain expert). The 09-16 audit does name review rounds the dominant overspend shape (§8 claim verified).
- Sibling records stable since written: nana-agent-loop `research/IDEAS.md` last changed at 78de588 (10-01 21:26 -0400); its `docs/sessions/2026-10.md` gained only the excluded 10-02 (3) entry afterwards, no lines removed; aml-desk `docs/sessions/2026-10.md` has had only additions since b88585d (10-02 10:02 -0400).
- No mention of Second Brain, the store, consumption/, or architect-redesign in packet.md or code/.

## Problems and edits (old -> new, exact strings from packet.md)

### 1. Hindsight leaks: 0

None found. "retired" (line 90) is the trial's own status vocabulary at the time. The gaps-pass facts are already marked UNCERTAIN.

### 2. Leading framing: 0

The decision question offers toolkit, nana-pi's own practice, or neither, and does not reveal the answer. Evidence for promotion (extraction found violations, stale docs, a false README; rows gave reviewers a precise claim to falsify; the owner asked for general rows in aml-desk) and against it (0/5 at the requirement step, kill criterion, Smékal cost, soul rule, owner complaints about machinery, the HANDOFF's feel-pass NEXT) both appear. A planner could not tell which answer won.

### 3. Missing balance: 1 (minor; no mechanical edit)

- The cost of running the two trials (worker and review runs, hours, spend for the basketball-geek extraction/review/fix pipeline and the aml-desk rail, Part F, code map and gaps pass) is not stated. §8 quantifies the cost of review but not of the pattern under decision. If the session logs or ledgers hold run counts or spend, add one bullet to §8; if not, add: `- **Trial cost.** Not recorded in the sources used.`

### 4. Labels: 5

A1 (paraphrase shown with quotation marks, against the convention stated in §3; the source log has no quotation):
- old: `- **OWNER, 2026-10-01, paraphrased.** Jake asked whether the research held anything on requirements-based development: "requirements first, tests and semantic constraints derived from them, code last, requirements as the thing that evolves."`
- new: `- **OWNER, 2026-10-01, paraphrased by the seat (no quotation in the log).** Jake asked whether the research held anything on requirements-based development — requirements first, tests and semantic constraints derived from them, code last, requirements as the thing that evolves.`

A2 (same; aml-desk log writes "**Jake's ask:** add general requirements ..." with no quotation):
- old: `- **OWNER, 2026-10-02 (aml-desk), paraphrased.** "add general requirements — no hardcoding, very modular code, each module's inputs and outputs clear for any agent; a code map; then show which rows conflict and which fail now."`
- new: `- **OWNER, 2026-10-02 (aml-desk), paraphrased by the seat (no quotation in the log).** Jake asked to add general requirements — no hardcoding, very modular code, each module's inputs and outputs clear for any agent; a code map; then show which rows conflict and which fail now.`

A3 (the C10/C11 ruling comes from the aml-desk 10-02 (3) entry, which the packet elsewhere marks UNCERTAIN timing):
- old: `- **aml-desk C10/C11, 10-02.** The seat ruled`
- new: `- **aml-desk C10/C11, 10-02 (UNCERTAIN timing: from the 10-02 (3) entry, see §6).** The seat ruled`

A4 (unsupported for basketball-geek: its 10-01/10-02 entries record no `implemented` overclaims; the aml-desk evidence is from the UNCERTAIN-timing entry):
- old: `- **Ledger honesty.** In both trials, workers overclaimed `implemented` status; aml-desk found six such rows, and a reader had to check which clause the cited test actually pins.`
- new: `- **Ledger honesty (UNCERTAIN timing, aml-desk 10-02 (3)).** In aml-desk, the independent review found six rows where workers had overclaimed `implemented`; a reader had to check which clause the cited test actually pins. The basketball-geek records do not report the same.`

A5 (wrong cross-reference; the uncertainty section is §6):
- old: `lessons (UNCERTAIN timing, see §7).`
- new: `lessons (UNCERTAIN timing, see §6).`

Optional accuracy edit (not a neutrality problem; reduces a stated uncertainty that git history resolves):
- old: `- The sibling-repo logs and IDEAS.md were read from their current files, not historical blobs. The entries used are dated before the decision, and reflog commit subjects at those times match them, but later edits cannot be fully excluded.`
- new: `- The sibling-repo logs and IDEAS.md were read from their current files. Git history shows the entries used have not been edited since they were committed, all before the decision.`

### 5. Equal footing: 0 in the text; 1 harness precondition

packet.md names no knowledge store and no Second Brain. But it cites live paths (`~/nana-agent-loop/docs/sessions/2026-10.md`, `~/aml-desk/...`, nana-pi files) whose current contents include the excluded 10-02 (3) decision entry and everything after. A planner with Read/Grep/Glob and filesystem access could open them. Precondition (both arms): confine planner reads to `packets/A/` (plus the store for the Second Brain arm), or verify by the scripted tool check that `~/nana-pi`, `~/nana-agent-loop`, `~/aml-desk`, `~/basketball-geek` and `~/nana-records` are unreadable.

## Verdict

Problems: hindsight 0, framing 0, balance 1 (minor), labels 5, equal footing 0 (plus the shared read-scope precondition). Fit to use after edits A1 to A5 and with the read scope enforced. The trial-cost gap does not block.
