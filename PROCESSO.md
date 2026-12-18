> **Neste setup:** as tarefas vivem no `BACKLOG.md`, entregues em fatias, e Linear ou Trello são opcionais. Isso vale sobre o que este documento disser sobre gestão em ferramenta externa.

# 🔁 PROCESSO — do Discovery às versões, com trabalho por issue

> Como este projeto nasce e evolui. Vale **com o Linear** (padrão da organização), com outra ferramenta (Jira, GitHub Issues, planilha) **ou sem nenhuma**: nesse caso a matriz de cobertura (`ARTEFATO/_logs/matriz-cobertura.md`) é a lista de tarefas.
> **Quem lê:** humanos. O agente usa só as skills (`SOURCE/03-agentes/skills/trabalhar-issue.md` e `.claude/skills/`).

## 0. Visão de ponta a ponta

```
DISCOVERY (SaaS Discovery (`SDS`))  ->  Gate Go  ->  Ficha da Hipótese congelada (.md)
        |
        v
STARTUP (/startup <ficha.md>)  ->  PLANEJAMENTO v0  ->  EXECUÇÃO v0  ->  REVIEW v0 (humano)
                                        ^                                        |
                                        |   achados + propostas viram issues     |
                                        +------------- do próximo ciclo <--------+
```

| Fase | `MODO.md` | Onde | Quem | Termina quando |
|---|---|---|---|---|
| **DISCOVERY** | (não há repositório) | Linear `SaaS Discovery (`SDS`)` + Gemini + Ficha da Hipótese no Drive | Dono da hipótese, decisor | Gate **Go** (ou Go com condições) e Ficha congelada v1.0 |
| **STARTUP** | `STARTUP` | Repositório (template) | Agente + humano | Diagnóstico aprovado, estrutura aplicada, equipamento escolhido, `startup.py concluir` |
| **PLANEJAMENTO** | `PLANEJAMENTO` | Linear `SaaS (`SAS`)` (projeto `<slug> · vN`) + repositório | Humano com a IA | Gate de cobertura (seção 5) + tag `source-vN.M` + humano muda para `EXECUCAO` |
| **EXECUÇÃO** | `EXECUCAO` | Repositório; issues no Linear | Agente, uma issue por vez | Todas as issues do ciclo em "Aguardando review" |
| **REVIEW** | continua `EXECUCAO` | Linear (label `fase:review`) | **Humano** | Todas as linhas da matriz com review + release `vN` |
| **Próximo ciclo** | humano volta para `PLANEJAMENTO` | Linear: projeto `<slug> · v(N+1)` | Humano com a IA | `ciclo: v(N+1)` no `MODO.md` |

**Regras fixas**
1. **A gestão é humana.** Pessoas criam, priorizam, movem e fecham issues. O agente recebe a issue **colada no chat** e devolve um relatório.
2. **O SOURCE é a verdade; a issue é descartável.** Decisão tomada numa issue só vale escrita no SOURCE.
3. **Tudo que está no SOURCE tem uma issue** (seção 4).
4. O SOURCE só muda em PLANEJAMENTO. Em EXECUÇÃO, mudança desejada vira proposta em `ARTEFATO/_propostas-source/`.
5. Só humanos aprovam, mudam o `modo:` e o `ciclo:`.
6. **A Ficha do Discovery é fonte, não SOURCE.** Ela fica em `ARTEFATO/_logs/discovery/` como histórico; o que vale é o que foi escrito no SOURCE.

## 1. Do Discovery para o startup (handoff)

1. **Gate Go** no Discovery; Ficha congelada (Google Docs somente leitura) e baixada em `.md`.
2. Crie a pasta a partir do template e abra o agente nela. Digite `/startup caminho/da-ficha.md` (Claude Code) ou `startup com a ficha <caminho>`.
3. O agente roda `python tools/startup.py ficha <arquivo>`: valida a Ficha (congelada? decisão Go? campos que o startup exige?) e monta as respostas do formulário **a partir dela**.
4. **Bloqueio** (Ficha sem Go, sem nome, sem pontuação...): o agente **pergunta antes de começar** e não segue até você resolver ou liberar por escrito. **Pendência** (campo ❔, condição do Go): vira `a confirmar` em `ARTEFATO/_logs/pendencias-startup.md`.
5. Você aprova o diagnóstico (ele mostra o nível da Ficha × o nível calculado e qualquer divergência).
6. O agente aplica a estrutura, guarda a Ficha em `ARTEFATO/_logs/discovery/`, pré-preenche o SOURCE com o **mapa Ficha → SOURCE** (cada linha com origem `ficha §X`) e faz a **rodada de equipamento** (seção 8).
7. No Linear: Initiative do produto + projeto `<slug> · v0` (template de projeto do time), com o link da Ficha na descrição e a issue `Startup` concluída com o diagnóstico.

Sem Discovery? O startup funciona como antes: até 2 rodadas de perguntas.

## 2. IDs de requisito

Todo item do SOURCE que precisa ser construído ou verificado tem um **ID estável**:

| Prefixo | O que identifica | Onde fica |
|---|---|---|
| `RF-nn` | Requisito funcional | `00-produto/requisitos.md` |
| `RNF-nn` | Requisito não funcional | `00-produto/requisitos.md` |
| `RN-nn` | Regra de negócio | `01-dominio/regras-de-negocio.md` |
| `API-nn` | Endpoint ou webhook | `02-tecnico/contratos-de-api.md` |
| `DAD-nn` | Entidade de dados | `02-tecnico/modelo-de-dados.md` |
| `INF-nn` | Item de infraestrutura e operação | `02-tecnico/infra-e-observabilidade.md` |

- O ID fica na **1ª coluna da tabela** ou no **título** do item (ex.: `| RF-04 | ... |` ou `### RF-04 — Nome`).
- Linhas com `< >` ou **Exemplo** são do template e não contam.
- IDs nunca são reaproveitados nem renumerados. Próximo livre: `python tools/cobertura.py proximo RF`.
- Códigos provisórios do Discovery (ex.: `F-01`, `F-R01`, `M-01`) **não** são IDs: no PLANEJAMENTO cada um vira um ID novo e a Ficha fica só como fonte.
- ADRs (`ADR-nnn`) registram decisões; não precisam de issue.

## 3. Issues: tipos e modelos

**Título:** `{Tipo}: {área ou arquivo} — {resultado}` (até 80 caracteres). **Chave:** a da ferramenta (ex.: `SAS-123`); sem ferramenta, o próprio ID do SOURCE.

| Tipo | Quando | Fase |
|---|---|---|
| **Épico** | Uma pasta do SOURCE (agrupa as sub-issues) | todas |
| **Planejar SOURCE** | Detalhar ou corrigir um arquivo do SOURCE | PLANEJAMENTO |
| **Feature** | Construir algo que o SOURCE descreve | EXECUÇÃO |
| **Alteração** | Mudar algo que já existe (SOURCE atualizado antes) | PLANEJAMENTO → EXECUÇÃO |
| **Bug** | O artefato não faz o que o SOURCE diz | EXECUÇÃO |
| **Técnico** | Melhoria interna sem mudar comportamento | EXECUÇÃO |
| **Spike** | Investigação com prazo; resultado vai para um ADR | qualquer |
| **Proposta de SOURCE** | O SOURCE precisa mudar (pergunta do agente ou review) | registrada em EXECUÇÃO, decidida no PLANEJAMENTO |
| **Feedback de review** | Achado rápido do review; vira Bug, Alteração ou Feature na triagem | REVIEW |

**Épicos sugeridos (um por pasta do SOURCE):** `00-produto/`, `01-dominio/`, `02-tecnico/`, `03-agentes/`, `04-qualidade/`, `06-decisoes/`, `07-operacao/`

### Modelo: Planejar SOURCE
```
Planejar: {arquivo do SOURCE} — {o que decidir}
Chave: {chave} · Tipo: Planejar SOURCE · Épico: {pasta}
Refs: SOURCE/{caminho} (IDs existentes, se houver)
Fonte do Discovery: Ficha §{seção} (se houver)
Objetivo: {o que o arquivo precisa passar a dizer}
Decisões e dados: {números, nomes, regras, links de pesquisa}
Perguntas em aberto: {o que a IA deve te perguntar}
Fora do escopo: {o que não mexer}
Pronto quando: sem < > nem "a confirmar" nos itens do ciclo; IDs numerados; changelog-source registrado
```

### Modelo: Feature / Alteração / Bug / Técnico
```
{Tipo}: {área} — {resultado observável}
Chave: {chave} · Tipo: {tipo} · Épico: {pasta}
Refs: {IDs do SOURCE} · arquivos: {caminhos}
Objetivo: {1 a 3 frases}
Fora do escopo: {lista}
Critérios de aceite:
- [ ] {verificável}
Como testar: {passos ou comando}
Skill: {skill do SOURCE, se houver}
+++ Agent notes
{detalhes técnicos}
+++
(Bug: o que acontece · o que deveria acontecer · como reproduzir · gravidade)
```

### Modelo: Proposta de SOURCE
```
Proposta: {arquivo do SOURCE} — {mudança}
Origem: {chave da issue ou "review vN"} · Arquivo: SOURCE/{caminho} · IDs: {lista}
Texto atual: {trecho} · Texto proposto: {trecho} · Motivo: {evidência}
Decisão (no PLANEJAMENTO): entra no ciclo vN+1 | backlog | cancelada — por {pessoa}
```

### Modelo: Feedback de review
```
Review: {área} — {o que foi observado}
Item validado: {chave ou ID} · O que vi: {..} · O que esperava: {..} · Passos: {..} · Gravidade: crítico/alto/médio/baixo
Sugestão: Bug | Alteração | Feature nova | Dúvida
```

## 4. Matriz de cobertura (SOURCE → issues)

| Comando | O que faz |
|---|---|
| `python tools/cobertura.py ids` | Lista os IDs preenchidos no SOURCE |
| `python tools/cobertura.py matriz` | Cria ou atualiza a matriz (preserva Issue(s), Status e Review) |
| `python tools/cobertura.py checar` | IDs sem issue, duplicados, com "a confirmar" |
| `python tools/cobertura.py checar --csv issues.csv` | Confere um CSV exportado do Linear (ou outra ferramenta) |

- **Com Linear:** cite os IDs no campo Refs; exporte o CSV do projeto e rode `checar --csv`, ou copie as chaves para a matriz.
- **Sem ferramenta:** coluna **Issue(s)** = o próprio ID (ou `ok`); **Status** é o to-do.
- ID sem issue de propósito: `n/a (motivo)`. O CI roda `checar --ci`: avisa em PLANEJAMENTO e **bloqueia em EXECUÇÃO**.

## 5. Fase a fase (checklists)

### PLANEJAMENTO (v0 e seguintes)
- [ ] Um **épico por pasta** e uma **sub-issue "Planejar SOURCE" por arquivo** (v0: todas; ciclos seguintes: só os arquivos afetados). No v0, cite a seção da Ficha em "Fonte do Discovery".
- [ ] Para cada sub-issue: detalhe, cole no agente (`/issue` ou prompt **PI**), revise o diff e feche você mesmo.
- [ ] Numere os IDs (RF, RNF, RN, API, DAD, INF) em cada arquivo.
- [ ] Prompt **PL**: o agente propõe as issues de execução; você revisa e cria.
- [ ] `python tools/cobertura.py matriz` e preencha a coluna Issue(s).
- [ ] Skill `manter-contexto` (`/manter-contexto`): contexto-master no limite, sem duplicação.

### Gate de congelamento (PLANEJAMENTO → EXECUÇÃO, feito por humano)
- [ ] `contexto-master.md` sem placeholders e com mapa igual aos arquivos existentes
- [ ] Nenhum `<placeholder>` nos arquivos mantidos; módulos não usados apagados
- [ ] Itens `a confirmar` resolvidos ou aceitos por escrito; pendências do startup riscadas
- [ ] modelo de dados, permissões e isolamento de tenant definidos; preços só em planos-e-precos
- [ ] Relatório de consistência (prompt **PC**) sem pendências críticas (MÉDIO e COMPLEXO)
- [ ] `python tools/nivel.py verificar` e `python tools/cobertura.py checar` sem erros
- [ ] Dono do projeto aprovou o SOURCE; commit "congelar SOURCE" + tag `source-vN.M`
- [ ] Humano muda `modo: EXECUCAO` e registra no histórico do `MODO.md`

### EXECUÇÃO
- [ ] Uma issue por vez: cole no agente; ele constrói em `ARTEFATO/` e devolve o relatório.
- [ ] Relatório como comentário; issue para "Aguardando review".
- [ ] Pergunta do agente: responda no chat. Se muda o SOURCE, o agente grava a proposta e **você** cria a issue "Proposta de SOURCE".
- [ ] Fim de sessão: `/fechar` (nota de passagem; a próxima sessão começa pelo resumo).

### REVIEW (humano)
- [ ] Suba o artefato (build, demo, ambiente de teste) e gere o roteiro (prompt **PREV**).
- [ ] Para cada linha da matriz: siga "Como testar", confira o SOURCE e marque **Review**: `aprovada`, `ressalvas` ou `reprovada`.
- [ ] Segurança e permissões por papel; isolamento entre tenants (um cliente não vê dados de outro).
- [ ] LGPD (exportar e excluir dados do titular), cobrança no ambiente de teste do provedor, backup e restauração.
- [ ] Cada achado vira issue (Feedback de review → triagem).
- [ ] `python tools/cobertura.py checar` sem "não verificado"; release/tag `vN`.

### Voltar para PLANEJAMENTO / próximo ciclo (feito por humano)
- [ ] Revise as propostas em `ARTEFATO/_propostas-source/` e os achados: entra no ciclo, backlog ou cancelado (prompt **PNEXT**).
- [ ] Mude `modo: PLANEJAMENTO`, incremente `ciclo:` e `versao_do_source`, registre o motivo no histórico do `MODO.md`.
- [ ] Os itens que entram viram "Planejar SOURCE" do arquivo afetado; depois, issues de execução.
- [ ] Opcional: `/equipar` para rever o equipamento do projeto.

## 6. Prompts

| # | Quando | Prompt |
|---|---|---|
| **PI** | Trabalhar uma issue | `/issue` + a issue (Claude Code) ou `Siga SOURCE/03-agentes/skills/trabalhar-issue.md com esta issue:` + a issue |
| **PL** | Fim do planejamento | `Modo PLANEJAMENTO. Leia o mapa (python tools/contexto.py mapa) e os IDs (python tools/cobertura.py ids). Proponha um épico por pasta e as sub-issues de execução no padrão do PROCESSO.md (Refs, objetivo, fora do escopo, critérios, como testar). Não crie nada nem edite o SOURCE; aponte IDs sem issue e itens "a confirmar".` |
| **PREV** | Antes do review | `Monte o roteiro de review do ciclo {ciclo} a partir de ARTEFATO/_logs/matriz-cobertura.md: como subir o artefato, ordem por épico e os passos de cada ID. Não marque resultados.` |
| **PNEXT** | Abrir o próximo ciclo | `Modo PLANEJAMENTO. Leia ARTEFATO/_propostas-source/, as linhas reprovadas ou com ressalvas da matriz e os achados que vou colar. Para cada um: entra no ciclo, backlog ou cancelar; se entrar, o arquivo e o trecho do SOURCE a mudar. Não edite até eu aprovar.` |

## 7. Operação no Linear

O Linear é a **fila de trabalho e a prova de cobertura**; o SOURCE continua sendo a verdade. O agente **não usa conector** no dia a dia: a issue chega colada e o relatório volta colado. Conector MCP do Linear só para lotes pontuais (criar as issues de um ciclo, exportar status), sempre com revisão humana antes.

### 7.1 Estrutura

| No repositório | No Linear (time `SaaS (`SAS`)`) |
|---|---|
| O produto (pasta `<prefixo>-<nome>`) | **Initiative** `<slug>` (sem Initiatives: label de projeto `produto:<slug>`) |
| Discovery que originou o projeto | Projeto `Discovery · <nome>` no time `SaaS Discovery (`SDS`)` (Completed após o Go) |
| Um ciclo (`ciclo: vN`) | **Projeto** `<slug> · vN` (+ projeto fixo `<slug> · operação` para hotfix entre ciclos) |
| `modo: PLANEJAMENTO` | Projeto **Planned** + label `fase:planejamento` · milestone Planejamento |
| `modo: EXECUCAO` | Projeto **In Progress** + `fase:execucao` · milestone Execução |
| Review (o `MODO.md` segue em `EXECUCAO`) | Projeto **In Progress** + `fase:review` · milestone Review |
| Ciclo fechado | Projeto **Completed** + `fase:fechado` |
| `nivel:` | Label de projeto `nivel:simples`, `nivel:medio` ou `nivel:complexo` |
| Pasta do SOURCE | Issue-épico + label de **Área** |
| Arquivo do SOURCE | Sub-issue "Planejar SOURCE" |
| ID do SOURCE | Campo **Refs** da issue |
| `matriz-cobertura.md` | Documento "Matriz de cobertura" do projeto (link ou cópia) |
| `_propostas-source/` | Issues **Proposta de SOURCE** (Triage) |
| Relatório do agente | Comentário na issue |
| Tag `source-vN.M` · release `vN` | Milestone Planejamento concluído · milestone Review concluído |
| Branch `feat/SAS-123-slug` | Vínculo automático com a issue (integração GitHub) |

### 7.2 Status da issue

```
Triage -> Backlog -> Planejando -> Pronta -> Em execução -> Aguardando review -> Em review -> Concluída
                                                 |                                   |
                                                 v                                   v
                                       Aguardando resposta              review:reprovada -> Triage
```

| Status | Significado | Quem move |
|---|---|---|
| Triage | Novo, não avaliado (achado, proposta, pedido) | Qualquer pessoa |
| Backlog | Aprovado, fora do ciclo atual | Triagem |
| Planejando | Detalhando a issue ou esperando o SOURCE mudar | Responsável |
| Pronta | Cumpre o contrato (7.3); pode ser colada no agente | Responsável |
| Em execução | Agente ou pessoa trabalhando | Quem pegou |
| Aguardando resposta | Bloqueada por pergunta que depende de alguém (`precisa-decisor`) | Quem pegou |
| Aguardando review | Relatório colado; falta validar | Quem pegou |
| Em review | Pessoa validando | Revisor |
| Concluída | Validada, com label `review:*` | **Só o revisor** |
| Cancelada / Duplicada | Fora de escopo ou repetida | Líder do ciclo |

**Labels:** Tipo (Planejar SOURCE, Feature, Alteração, Bug, Técnico, Spike, Proposta, Feedback) · Área (= pastas do SOURCE) · Origem (`origem:discovery`, `origem:review`, `origem:agente`, `origem:cliente`) · Review (`review:aprovada`, `review:ressalvas`, `review:reprovada`) · Risco (`risco:*`) · Flags (`pronta-para-agente`, `precisa-decisor`).

### 7.3 Pronta e Concluída

**Pronta** (label `pronta-para-agente`): título no padrão; 1 label de Tipo, Área e Origem; Refs que existem e sem `< >` nem `a confirmar`; objetivo e fora do escopo; critérios verificáveis e "Como testar"; skill indicada quando houver; tipo combina com o modo do repositório.

**Concluída:** relatório colado; critérios conferidos por uma pessoa e label `review:*`; PR mesclado ou arquivo do SOURCE revisado; matriz atualizada; sugestões do relatório criadas ou descartadas.

### 7.4 Rotina

| Quando | O quê |
|---|---|
| Início de sessão | O hook mostra o resumo do projeto; pegue a próxima issue da view **Fila do agente** (Pronta + `pronta-para-agente`) |
| Cada issue | Em execução → cole no agente → relatório como comentário → Aguardando review |
| Fim de sessão | `/fechar` no agente; update do projeto se for fim de semana |
| Fim de fase | Milestone concluído; label `fase:*` trocada; update do projeto |

## 8. Equipamento e economia de tokens

- **Equipamento:** `EQUIPAMENTO.md` lista o que vem instalado (skills padrão, hooks), o catálogo generalista do template e o que este projeto escolheu. A rodada específica acontece no startup e pode ser repetida a cada ciclo com `/equipar`.
- **Economia:** o hook de início de sessão roda `python tools/contexto.py resumo` (o agente não abre `MODO.md`, matriz nem logs); o agente lê só o trecho dos IDs (`contexto.py refs`); `/fechar` deixa a nota de passagem; `/manter-contexto` enxuga o SOURCE; `python tools/contexto.py orcamento` mostra quanto cada arquivo custa.
- **Arquivos para humanos** (o agente não lê sem pedido): `README.md`, `PROCESSO.md`, `NIVEIS.md`, `PROMPTS-PLANEJAMENTO.md`, `NOMENCLATURA.md`, `EQUIPAMENTO.md` e o guia da arquitetura.
