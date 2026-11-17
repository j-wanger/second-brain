---
repo: rfa-rodrigo__SDD---Template
url: https://github.com/rfa-rodrigo/SDD---Template
commit: c687db33ce47848e749b0aa0ee891c826769aa1a
studied: 2026-11-16
files_read: [Readme.md, CLAUDE.md, SETUP-SDD.md]
---
A Portuguese-language spec-driven development template for Claude Code: one setup document tells the agent to write six skills (pdr, spec, plan, tasks, execute, archive), two subagents (a read-only reviewer and an executor), artifact templates and a shared memory file. Every stage has a human approval gate. The repo holds no code, so every item below is a documented design and marked unmeasured.

## Items

### 1. instance: Reviewer subagent with only Read/Grep/Glob tools audits each artifact against a closed, numbered defect list per stage (PDR 8, SPEC 14, PLAN 15, TASKS 22, EXEC 20, ARCHIVE 9). "No defect found" is the expected answer, because an open-ended reviewer always finds something (unmeasured).
file: `Readme.md`
> A lista fechada é o ponto. Um revisor solto, com a missão de "ver se dá para melhorar", sempre acha algo, porque melhoria é ilimitada; o retorno vira ruído genérico e por volta do terceiro uso você aprende a ignorá-lo. Cada etapa tem a sua lista, com cada defeito nomeado e os bloqueantes marcados como tais: PDR com 8 itens, SPEC com 14, PLAN com 15, TASKS com 22, EXEC com 20, ARCHIVE com 9. Etapa que não estiver na lista, ele recusa em vez de improvisar critério.
file: `SETUP-SDD.md`
> tools: Read, Grep, Glob
file: `SETUP-SDD.md`
> - Não inventa achado para justificar a chamada. "Nenhum defeito encontrado" é resposta legítima, e é a resposta esperada na maioria das vezes.

### 2. instance: The reviewer gets only the file, not the conversation. Whatever it cannot understand from the file alone counts as a defect in the file, since the author's full context hides gaps (unmeasured).
file: `SETUP-SDD.md`
> Você audita um artefato do fluxo. Quem o escreveu tinha a conversa inteira no contexto; você não tem, e é exatamente por isso que você serve. O que você não entender lendo apenas o arquivo é defeito do arquivo, não limitação sua.

### 3. instance: Each task is sent to an isolated executor subagent with only its task block (no PDR, spec, plan, other tasks or conversation). The orchestrator never writes code (unmeasured).
file: `SETUP-SDD.md`
> Cada subagente recebe o bloco daquela tarefa na íntegra e mais nada: não recebe o PDR, a spec, o plano, as outras tarefas nem esta conversa. Se a tarefa não basta sozinha, o defeito é da tarefa — pare e reporte, não complemente.
file: `SETUP-SDD.md`
> **Você não executa, você orquestra.** Não escreva código por conta própria, não conserte o que um subagente deixou pela metade, não decida o que uma tarefa não decidiu. Seu trabalho é despachar, ler relatório, marcar e registrar.

### 4. instance: Every subagent prompt ends with a fixed scope declaration (only listed files, no unrequested fixes, stop rather than change a failing check, report findings not fixed). It cites an unsourced claim that without one the off-request action rate rises to about one in six (unmeasured).
file: `SETUP-SDD.md`
>     Escopo desta tarefa: apenas os arquivos listados em Arquivos. Não altere nenhum outro arquivo. Não conserte nada fora do que a tarefa pede, mesmo que esteja visivelmente errado. Não adicione teste, documentação, comentário, formatação, renomeação, refatoração ou dependência que a tarefa não peça. Não complete o que faltar na tarefa e não decida o que ela não decidiu. Se faltar informação, pare e reporte. Se a verificação falhar, pare e reporte: não altere a verificação nem a tarefa para fazê-la passar. Ao terminar, entregue o relatório completo na ordem do seu prompt de agente: arquivos tocados, comando, código de saída, saída, resultado e achados. A lista de achados é obrigatória — é o que você viu de errado e deliberadamente não consertou.
file: `SETUP-SDD.md`
> Esse bloco não é enfeite. Sem declaração explícita de escopo no prompt, a taxa de ação fora do pedido em agentes de código sobe de perto de zero para perto de um em seis.

### 5. instance: Contamination check by file inventory: before execution, list path, size and mtime of every file. After each block, any change outside the union of the tasks' declared files halts the run. The subagent's report is what it says; the inventory is what happened (unmeasured).
file: `SETUP-SDD.md`
> Ao fim de cada bloco, antes de abrir o próximo, levante de novo o inventário de `resources/` e compare com o do começo. Todo arquivo que mudou, foi criado ou sumiu tem que estar na união dos "Arquivos" das tarefas executadas. O que estiver fora dessa união é contaminação: registre no log com o que mudou, **pare a rodada** e reporte ao usuário. Não desfaça por conta própria — desfazer também é alterar o que ninguém pediu.
file: `SETUP-SDD.md`
> A conferência é por bloco, não só no fim, e a razão é prática: contaminação no bloco 1 descoberta só no fim significa que todos os blocos seguintes rodaram em cima de estado sujo. O relatório do subagente sobre os arquivos que ele tocou é o que ele diz ter feito; o inventário é o que aconteceu.

### 6. instance: Skill descriptions are fixed text saying the skill fires only on explicit user invocation, to stop workflow stages from auto-triggering. The setup warns against skill-creation tools that write aggressive descriptions (unmeasured).
file: `SETUP-SDD.md`
> Se você conhece alguma ferramenta de criação de skills, não a use aqui. Elas costumam orientar descrições agressivas, para a skill disparar sempre que puder — o oposto exato do que estas seis precisam.
file: `SETUP-SDD.md`
> Conduz a entrevista de decisão de produto e escreve o Product Decision Record (PDR) da feature em `.spec/specs/`. Use SOMENTE quando o usuário invocar esta skill explicitamente. Nunca dispare porque uma decisão de produto surgiu na conversa, porque o usuário mencionou que precisa decidir algo, ou porque parece útil: o portão é o usuário invocar o comando.

### 7. instance: Stage gates live in a Status field in each artifact, which the next stage reads instead of conversation memory. Only the skill promotes it, after explicit user approval, and silence never counts (unmeasured).
file: `Readme.md`
> Todo artefato carrega `Status` no topo, e é esse campo, não a memória da conversa, que a etapa seguinte lê. O PDR nasce `proposto` e a spec exige `aceito`; a spec nasce `rascunho` e o plano exige `aprovada`; e assim por diante.

### 8. instance: Cross-feature memory file is written only at archive time, entry by entry with user approval. The one test is "does it hold for the next feature?", and the file records paths already tried. Stuffing it with dead detail makes people stop reading it (unmeasured).
file: `Readme.md`
> No arquivamento, o `archive` relê o que a feature ensinou e propõe o que sobe. O critério é um só: **vale para a próxima feature?** Se vale só para esta, fica no README da pasta arquivada. Você aprova entrada por entrada, e o `archive` escreve. Encher a memória de detalhe morto é a forma mais rápida de fazer todo mundo parar de lê-la.

### 9. instance: Agent guidelines stop the fix loop: after two verification failures for different reasons, stop and report rather than keep patching, and never change the check to make it pass (unmeasured).
file: `CLAUDE.md`
> If verification fails twice for different reasons, stop and report - don't keep patching. Never adjust the check to make it pass.
