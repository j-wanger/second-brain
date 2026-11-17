---
repo: pzarzycki__github-coding-metastudy
url: https://github.com/pzarzycki/github-coding-metastudy
commit: 7b2aa735f31f083509bc499fa874d374a5ff6721
studied: 2026-11-16
files_read: [README.md, src/data/site.json, src/sections/Hero.tsx, src/sections/Content.tsx, src/sections/Statements.tsx, src/sections/Relations.tsx, src/sections/Variation.tsx, src/sections/Census.tsx, src/sections/Elements.tsx]
---
Static companion website for a census of AGENTS.md and CLAUDE.md files in popular, active GitHub repositories (snapshot 2026-10-16), with the study's exported numbers in `src/data/*.json`; it reports what projects tell coding agents and how LLM coders compare with a human reader when classifying those instructions.

## Items

### 1. finding: 6,006 of 22,854 popular, active repos (26.3%) have a root AGENTS.md or CLAUDE.md; where one defers to the other, CLAUDE.md defers to AGENTS.md in 1,540 repos vs 182 the reverse.
file: `src/data/site.json`
> "nPopulation": "22,854",
> "nAdopters": "6,006",
> "pctAdopters": "26.3%",
file: `src/data/site.json`
> "nDefers": "1,540",
> "nReverse": "182",
file: `src/sections/Hero.tsx`
> public GitHub repository with at least {n("minStars")} stars that was active in the last {n("activeDays")} days,
> in thirteen languages: <strong>{n("nPopulation")} repositories, no sampling</strong>. {n("nAdopters")} of them ({n("pctAdopters")})
limits: full census, no sampling, of repos with at least 1,000 stars active in the last 90 days, thirteen languages, snapshot 2026-10-16; only root files (other formats alone add 2.8% of repos).

### 2. finding: About half of agent-file statements are rules: 51.4% rules (CI 48.8–53.9), 35.2% project descriptions, 13.5% references; CLAUDE.md is more descriptive (50.1% descriptions vs 28.5% in AGENTS.md).
file: `src/data/site.json`
> "pctRules": "51.4%",
> "ciRules": "48.8–53.9",
> "pctDescriptions": "35.2%",
> "pctReferences": "13.5%",
> "pctDescClaude": "50.1%",
> "pctDescAgents": "28.5%",
file: `src/sections/Statements.tsx`
> sub={`Share of statements by kind, Sonnet sample (${n("nSampleFilesCoded")} files, ${n("nSampleStatements")} statements)`}
limits: Sonnet-coded stratified sample of 1,198 files / 61,772 statements; categories were discovered and applied by models; a human blind reading agreed with the models on the three kinds only at kappa 0.33–0.40; within the same repo the CLAUDE.md vs AGENTS.md gap is "far smaller".

### 3. finding: The most widespread rule in agent files is to verify before declaring work done (46.3% of files), then test writing (44.1%) and rules about the agent files themselves (43.9%); 50.8% describe the project but only 1.7% have a rule about it.
file: `src/data/site.json`
> "pctVerification": "46.3",
> "pctTestWriting": "44.1",
> "pctAgentFilesRule": "43.9",
> "pctPRSubject": "18.9%",
> "pctOverviewMention": "50.8%",
> "pctOverviewRule": "1.7%",
file: `src/sections/Statements.tsx`
> caption={<>The most widespread rule is to verify before declaring work done (<b>{n("pctVerification")}%</b> of files), then test writing ({n("pctTestWriting")}%) and rules about the agent files themselves ({n("pctAgentFilesRule")}%).
limits: model-discovered subjects; the human blind reading matched the models' subject area in 43–50% of statements and the exact subject in 32–37%, "so read these as model-discovered categories".

### 4. finding: LLM coders agree with each other far more than with a human reader on agent instructions: Sonnet vs Opus kappa 0.76–0.89, but human vs models only 0.33–0.40 on statement kind; against an earlier study's labels, models 0.67–0.80 vs human consensus 0.46–0.52.
file: `src/data/site.json`
> "kappaStrongModels": "0.76–0.89",
> "kappaHaikuSonnet": "0.47–0.81",
> "pctCutOk": "92%",
> "pctParaphraseOk": "93%",
> "pctSubjectFits": "95%",
> "kappaHumanKind": "0.33–0.40",
file: `src/data/site.json`
> "kappaModelsB": "0.67–0.80",
> "kappaHumanB": "0.46–0.52",
file: `src/sections/Variation.tsx`
> <p className="answer">LLM coders reproduce each other far better than they reproduce a human reader on this genre.</p>
limits: one human (the author) blind-read 60 statements; the authors attribute the gap to the genre, where a line "describes, refers and instructs at once"; segmentation was accepted (92% cut correctly, 93% faithful paraphrases).

### 5. idea: Inter-model agreement is not validation of an LLM classifier; models can apply a shared definition consistently while diverging from a human reader, so check LLM labels against independent human reading.
file: `src/sections/Variation.tsx`
> caption={<>The gap is not noise: the models apply the discovered definitions the same way. The human found most statements hard to place, because a line like <code>pnpm build  # Build packages/</code> describes, refers and instructs at once. In this genre, the line between describing, referring and instructing is blurry.</>}

### 6. finding: Agent instruction files are a few pages of structured Markdown: median 818 words (p10 163, p90 3,010); 98% have headings, 62% a code block; 82% contain a prohibition word and 76% a mandate word.
file: `src/data/site.json`
> "medianWords": "818",
> "pTenWords": "163",
> "pNinetyWords": "3,010",
> "pctHeadings": "98%",
> "pctCodeBlock": "62%",
> "pctProhibitionWord": "82%",
> "pctMandateWord": "76%",
limits: 5,998 documents (symlinks and thin imports resolved; two real files joined); wording shares are keyword counts, "not a classification of what each sentence does".

### 7. finding: Agent files are maintained and partly machine-written: 80.0% of AGENTS.md and 67.7% of CLAUDE.md files have more than one commit; 22.7% of CLAUDE.md vs 13.5% of AGENTS.md were created in a commit with an AI co-author marker; 16.9% carry a generator signature.
file: `src/data/site.json`
> "pctAgentsMulti": "80.0%",
> "pctClaudeMulti": "67.7%",
> "pctAICreatedAgents": "13.5%",
> "pctAICreatedClaude": "22.7%",
> "pctAICommits": "24.5%",
file: `src/data/site.json`
> "pctGenerated": "16.9%",
> "pctClaudeInit": "11.5%",
file: `src/sections/Relations.tsx`
> <div className="stat"><div className="v">{n("pctAICommits")}</div><div className="l">of the {n("nAgentFileCommits")} commits touching these files carry an AI marker (a lower bound)</div></div>
limits: commit counts on non-symlink files only; AI-marker shares are a lower bound; the /init opening line appears verbatim in 692 documents.
