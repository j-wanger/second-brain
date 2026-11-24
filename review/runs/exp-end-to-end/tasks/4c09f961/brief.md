`proveLift` is an independent checker for a tool that lifts a flat requirements ledger into a tree of `# CAP-nn` capabilities, `## FEAT-nnn` features and `### SUB-nnn` subgroups, driven by a mapping. Requirement rows are product rows (`R-nnn`) or general-engineering rows (`G-nnn`); CAP-90 with FEAT-900 and SUB-900 to SUB-904 are reserved nodes that hold the general-engineering seed. The lift writes its output only when `proveLift` returns no problems; mappings can be hand-edited or produced by a regrouping step. `parseLedger`/`readRequirementRows` (not shown) return headings with `id` and `parent` links and rows with their owning `heading`.

Review the design: list at most three concrete defects, most important first, each with the mechanism (what goes wrong and when).

`scripts/requirements-lift-proof.mjs`, lines 10-14

```js
// Independent of scripts/requirements-lift.mjs: it imports nothing from that module and
// parses the shared seed itself (R-1163, T7), so an apply bug and a placement bug cannot
// both pass the same check (research-code.md §6; factcheck-repo.md W4).
import { checkTree, parseLedger, readRequirementRows, expandRowIds } from "./requirements-tree.mjs";
import { requirementRowId } from "./requirements-trace.mjs";
```

`scripts/requirements-lift-proof.mjs`, lines 79-115

```js
// -------------------------------------------------------------- the seed, parsed independently

/** CAP-90/FEAT-900/SUB-900..904 structure from the seed text, parsed by this module alone. */
function seedStructure(seedText) {
  const parsed = parseLedger(seedText);
  const rows = readRequirementRows(parsed);
  const subOf = new Map();
  for (const row of rows) if (row.heading?.id?.startsWith("SUB-")) subOf.set(row.id, row.heading.id);
  const byId = new Map(parsed.headings.map((h) => [h.id, h]));
  return { byId, subOf };
}
const RESERVED = new Set(["CAP-90", "FEAT-900", "SUB-900", "SUB-901", "SUB-902", "SUB-903", "SUB-904"]);

// -------------------------------------------------------------- mapping walk helpers

/** Every node in the mapping, flattened in output order, each with its level, parent id and its own data. */
function mappingNodes(mapping) {
  const out = [];
  for (const cap of mapping.tree ?? []) {
    out.push({ id: cap.id, level: 1, parent: null, node: cap });
    for (const feat of cap.features ?? []) {
      out.push({ id: feat.id, level: 2, parent: cap.id, node: feat });
      for (const sub of feat.subgroups ?? []) out.push({ id: sub.id, level: 3, parent: feat.id, node: sub });
    }
  }
  return out;
}
/** A node's rows, expanded, in its declared order ("rows" may hold en-dash ranges). */
const nodeRows = (node) => expandRowIds((node.rows ?? []).join(","));
/** label/purpose/outcome/status for a node, substituting the seed for a reserved id. */
function nodeText(id, node, seed) {
  if (RESERVED.has(id)) {
    const s = seed.byId.get(id);
    return { label: s?.label ?? "", purpose: s?.purpose ?? "", outcome: s?.outcome ?? "", status: s?.status ?? "" };
  }
  return { label: node.label ?? "", purpose: node.purpose ?? "", outcome: node.outcome ?? "", status: node.status ?? "" };
}
```

`scripts/requirements-lift-proof.mjs`, lines 180-272

```js
// -------------------------------------------------------------- the proof

/**
 * Prove that `outputText` is `inputText` lifted through `mapping`. `fromDefault` (set by the
 * CLI for a run with no --mapping) also derives the whole heading sequence from the input
 * alone and requires the output to equal it (checks 8–9).
 */
export function proveLift(inputText, mapping, outputText, seedText, { fromDefault = false } = {}) {
  const problems = [];
  const seed = seedStructure(seedText ?? "");

  // 1. BOM
  const inBom = inputText.startsWith(BOM), outBom = outputText.startsWith(BOM);
  if (inBom !== outBom) problems.push(`BOM: input ${inBom ? "has" : "has no"} a BOM but output ${outBom ? "has" : "has no"} one`);

  const inSegs = segments(inputText), outSegs = segments(outputText);
  const inBare = inSegs.map(bare), outBare = outSegs.map(bare);
  const inFenced = fenceMask(inBare), outFenced = fenceMask(outBare);

  // 2. the ID multiset, fences included
  const idsIn = inBare.map((l, i) => (inFenced[i] ? requirementRowId(l) : requirementRowId(l))).filter(Boolean);
  const idsOut = outBare.map((l) => requirementRowId(l)).filter(Boolean);
  const sortCopy = (a) => [...a].sort();
  const multisetEq = JSON.stringify(sortCopy(idsIn)) === JSON.stringify(sortCopy(idsOut));
  if (!multisetEq) {
    const inSet = new Map(); for (const id of idsIn) inSet.set(id, (inSet.get(id) ?? 0) + 1);
    const outSet = new Map(); for (const id of idsOut) outSet.set(id, (outSet.get(id) ?? 0) + 1);
    for (const [id, n] of inSet) if ((outSet.get(id) ?? 0) !== n) problems.push(`row ${id} appears ${outSet.get(id) ?? 0} time(s) in the output but ${n} in the input`);
    for (const [id, n] of outSet) if (!inSet.has(id)) problems.push(`row ${id} appears in the output but not in the input`);
  }

  // 3. row bytes, terminator included, with no exception
  const rowSegIn = new Map();
  inSegs.forEach((seg, i) => { if (inFenced[i]) return; const id = requirementRowId(inBare[i]); if (id && !rowSegIn.has(id)) rowSegIn.set(id, seg); });
  const rowSegOut = new Map();
  outSegs.forEach((seg, i) => { if (outFenced[i]) return; const id = requirementRowId(outBare[i]); if (!id) return; if (rowSegOut.has(id)) problems.push(`row ${id} appears more than once in the output`); rowSegOut.set(id, seg); });
  let keptCount = 0;
  for (const [id, seg] of rowSegIn) {
    const o = rowSegOut.get(id);
    if (o === undefined) continue; // already named by check 2
    if (o === seg) keptCount++;
    else problems.push(`row ${id}: output bytes differ from the input (terminator or content)`);
  }

  // 6. homes and order; also feeds check 9's mapping-mode comparison
  const outParsed = parseLedger(outputText);
  const outRows = readRequirementRows(outParsed);
  const nodes = mappingNodes(mapping);
  for (const { id, node } of nodes) {
    const want = nodeRows(node);
    const got = outRows.filter((r) => (r.heading?.id === id)).map((r) => r.id);
    if (JSON.stringify(got) !== JSON.stringify(want)) problems.push(`${id}: output row order ${JSON.stringify(got)} differs from the mapping's ${JSON.stringify(want)}`);
  }
  const outSeq = outParsed.headings.map((h) => [h.id, h.label, h.purpose, h.parent?.id ?? null]);
  const mapSeq = nodes.map(({ id, level, parent, node }) => { const t = nodeText(id, node, seed); return [id, t.label, t.purpose, parent]; });
  if (!fromDefault && JSON.stringify(outSeq) !== JSON.stringify(mapSeq)) problems.push(`heading sequence differs from the mapping's declared nodes, labels, purposes and parents`);

  // 9 (fromDefault): derive the whole sequence from the input alone and require equality
  if (fromDefault) {
    const derived = deriveDefaultSequence(inputText, seed);
    const derivedSeq = derived.map((d) => { const n = nodes.find((x) => x.id === d.id); const t = n ? nodeText(d.id, n.node, seed) : seed.byId.get(d.id) ? { label: seed.byId.get(d.id).label, purpose: seed.byId.get(d.id).purpose } : { label: "", purpose: "" }; return [d.id, t.label, t.purpose, d.parent]; });
    if (JSON.stringify(outSeq) !== JSON.stringify(derivedSeq)) problems.push(`the output's heading sequence does not equal the sequence derived from the input alone (no capability above a section, the G run, or a section's level and parent differ from the input)`);
    // 8: each leaf's rows and each old section's lines follow input order, read from the input
    for (const { id, node } of nodes) {
      if (!(node.from ?? []).length) continue;
      const fromRows = [];
      for (const f of node.from) {
        const startIdx = f.line;
        let endIdx = inBare.length;
        const headingLines = scanHeadings(inBare, inFenced).map((h) => h.line).filter((l) => l > f.line).sort((a, b) => a - b);
        if (headingLines.length) endIdx = headingLines[0] - 1;
        for (let i = startIdx; i < endIdx; i++) { const id2 = requirementRowId(inBare[i]); if (id2) fromRows.push(id2); }
      }
      const got = outRows.filter((r) => r.heading?.id === id).map((r) => r.id);
      if (JSON.stringify(got) !== JSON.stringify(fromRows)) problems.push(`${id}: row order ${JSON.stringify(got)} does not follow the input's own order for its old section(s)`);
    }
  }

  // reserved-node row-placement rule, both modes
  for (const row of outRows) {
    const homeId = row.heading?.id;
    if (!homeId) continue;
    if (row.id.startsWith("R-") && RESERVED.has(homeId)) problems.push(`${row.id}: an R row sits in reserved node ${homeId}`);
    if (row.id.startsWith("G-")) {
      const wantSub = seed.subOf.get(row.id);
      const actualSub = homeId.startsWith("SUB-") ? homeId : (outParsed.headings.find((h) => h.id === homeId)?.parent?.id ?? null);
      if (wantSub && actualSub !== wantSub) problems.push(`${row.id}: sits in ${actualSub ?? homeId}, not its seed subgroup ${wantSub}`);
    }
  }

  // 7. the tree checker passes
  const ct = checkTree(outputText);
  if (ct.problems.length) problems.push(...ct.problems.map((p) => `tree check: ${p}`));
```
