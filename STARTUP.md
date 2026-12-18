---
tipo_template: ai-saas-template
versao_template: 5.8
---

# 🚀 STARTUP — modo "Startup building" · `ai-saas-template`

> **Agente:** este é o **único** arquivo que você lê para iniciar o projeto (além de `MODO.md` e `AGENTS.md`). **Não abra `niveis/*.zip`** e não crie arquivos do SOURCE à mão: a estrutura vem pronta do pacote do nível.
> **Veio do Discovery?** Se o usuário entregou a **Ficha da Hipótese** (arquivo `.md`, anexo ou texto colado), leia também **`STARTUP-FICHA.md`**: ela substitui as rodadas de perguntas (seções 2 e 3) pela análise da Ficha.

## 0. Regras do modo STARTUP
1. **Gatilho:** `MODO.md` com `modo: STARTUP`, o comando `/startup` ou o usuário escrever "startup". Com Ficha: `/startup caminho/ficha.md`.
2. Até o diagnóstico ser **aprovado**, não crie, edite, mova nem apague nada.
3. **Formulário:** use a ferramenta de perguntas com opções quando existir (até 4 perguntas por bloco); senão, numere as perguntas e peça respostas curtas.
4. **No máximo 2 rodadas** (com Ficha: **uma**, só para bloqueios). Só é bloqueante a dúvida que muda o **tipo**, a **pontuação** ou o **nome** (com Ficha, também as regras de `STARTUP-FICHA.md`). O resto vira `a confirmar` e entra nas pendências.
5. **Não invente.** Use só o que o usuário respondeu.
6. Os passos 5 e 6 precisam de terminal (Claude Code, Cowork, Codex). Sem terminal, entregue o diagnóstico e os **passos manuais** da seção 7.

## 1. Fluxo
1. Rodada 1 (seção 2) → 2. Rodada 2, se preciso (seção 3) — **ou**, com Ficha, análise e uma rodada de bloqueios (`STARTUP-FICHA.md`) → 3. Pontuação (seção 4) → 4. **Diagnóstico para aprovação** (seção 6) → 5. Aplicar estrutura (seção 7) → 6. Pré-preencher → 7. **Rodada de equipamento** → 8. Concluir → modo **PLANEJAMENTO**.

## 2. Rodada 1

**Bloco A — Tipo (opções).** Se a resposta não for deste template, **pare** e indique o template certo:

| Tipo de projeto | Template |
|---|---|
| Automação, agente de IA, cowork/documentos ou ferramenta interna | `ai-project-template` |
| Produto SaaS (clientes assinam e usam pela web/app) | `ai-saas-template` |
| Jogo (jam, protótipo ou lançamento) | `ai-game-framework (ai-game-factory)` |

**Bloco B — Identidade (texto curto):** B1 nome provisório · B2 objetivo em 1 a 3 frases · B3 quem usa e qual problema resolve · B4 prazo da primeira entrega.

**Bloco C — Pontuação (opções):**

| # | Pergunta | A (0) | B (1) | C (2) |
|---|---|---|---|---|
| C1 | Clientes e receita | Sem cobrança ainda (validação/beta grátis) | Assinatura paga, B2C ou poucos clientes B2B | Muitos pagantes ou B2B com contrato/SLA |
| C2 | Contas e permissões | Um tipo de usuário, sem times | Contas com times e 2 a 3 papéis | Multi-empresa com papéis granulares, SSO ou auditoria |
| C3 | Dados | Só e-mail e dados do próprio produto | Dados pessoais comuns (nome, telefone, endereço) | Dados sensíveis, financeiros ou fiscais |
| C4 | Integrações | 0 ou 1, de baixo risco | Gateway de pagamento ou 2 a 4 APIs | 5 ou mais, ou críticas (fiscal/NF, ERP, banco) |
| C5 | Escopo e equipe | 1 a 2 módulos, 1 pessoa | 3 a 5 módulos, 2 a 3 pessoas | 6 ou mais módulos ou 4 ou mais pessoas |

**Bloco D — Contexto técnico (opções + "não sei"):**

| # | Pergunta | Opções sugeridas |
|---|---|---|
| D1 | Stack | Next.js + Postgres · Supabase · Python/FastAPI · low-code · não sei |
| D2 | Cobrança | Stripe · Asaas · Pagar.me · ainda não cobra |
| D3 | Login | e-mail e senha · Google · SSO · não sei |

## 3. Rodada 2 (só se necessário)
Pergunte apenas o que ficou bloqueante e complete o contexto base:
- Fora do escopo (até 3 itens) · regras inegociáveis (até 3) · métrica de sucesso · quem aprova as entregas
- Planos e preços pensados (se houver)
- Papéis de usuário (ex.: admin, membro)
- Dados pessoais que o produto guarda

## 4. Pontuação
Rode `python tools/startup.py pontuar C1,C2,C3,C4,C5` (ex.: `pontuar 1,2,0,1,2`) e use o `NIVEL_RECOMENDADO`. Sem terminal, aplique a tabela:

| Pontos | Nível |
|---|---|
| 0 a 3 | 🟢 SIMPLES |
| 4 a 7 | 🟡 MÉDIO |
| 8 a 10 | 🔴 COMPLEXO |

**Ajustes obrigatórios**

- Pergunta 1 com resposta **1 ou mais**: no mínimo **MEDIO** (cobrança exige planos, assinaturas e isolamento entre clientes).
- Pergunta 3 com resposta **2**: no mínimo **MEDIO** (dados sensíveis, financeiros ou fiscais (LGPD)).
- Pergunta 4 com resposta **2**: no mínimo **MEDIO** (integração crítica).
- Três ou mais respostas **2**: **COMPLEXO**.
- Na dúvida entre dois níveis, fique no **menor** e promova depois (é barato; o inverso gera retrabalho).

O usuário pode **sobrescrever** o nível no diagnóstico; registre o motivo.

## 5. Manifesto de níveis (arquivos do SOURCE criados pelo pacote)

**🟢 SIMPLES** — 12 obrigatórios
  - `contexto-master.md`
  - `00-produto/`: `visao-e-escopo.md`, `requisitos.md`
  - `02-tecnico/`: `stack.md`, `arquitetura.md`, `modelo-de-dados.md`, `autenticacao-e-permissoes.md`
  - `03-agentes/`: `guardrails.md`
  - `03-agentes/skills/`: `escrever-codigo.md`, `revisar-entrega.md`, `trabalhar-issue.md`
  - `04-qualidade/`: `definicao-de-pronto.md`

**🟡 MÉDIO** — 27 obrigatórios (= nível anterior +)
  - `00-produto/`: `personas-e-jornadas.md`, `planos-e-precos.md`
  - `01-dominio/`: `glossario.md`, `regras-de-negocio.md`
  - `02-tecnico/`: `convencoes.md`, `contratos-de-api.md`, `multi-tenancy.md`, `cobranca-e-assinaturas.md`
  - `03-agentes/skills/`: `implementar-endpoint.md`, `criar-migracao.md`
  - `04-qualidade/`: `seguranca-e-lgpd.md`, `estrategia-de-testes.md`, `checklist-revisao.md`
  - `07-operacao/`: `roadmap-e-releases.md`
  - `06-decisoes/`: `ADR-000-modelo.md`

  - *opcionais (vêm no pacote; o diagnóstico decide se ficam):* `00-produto/metricas-de-produto.md`, `02-tecnico/infra-e-observabilidade.md`, `03-agentes/skills/escrever-documento.md`

**🔴 COMPLEXO** — 32 obrigatórios (= nível anterior +)
  - `00-produto/`: `metricas-de-produto.md`
  - `02-tecnico/`: `infra-e-observabilidade.md`
  - `07-operacao/`: `suporte-e-incidentes.md`
  - `01-dominio/`: `fontes-de-verdade.md`
  - `05-referencias/templates/`: `template-documento.md`

  - *opcionais (vêm no pacote; o diagnóstico decide se ficam):* `03-agentes/skills/escrever-documento.md`, `03-agentes/papeis-e-fluxo.md`, `05-referencias/exemplos-de-saida/exemplo-documento.md`, `05-referencias/schemas/exemplo-payload.md`, `05-referencias/templates/template-prompt.md`, `06-decisoes/ADR-001-exemplo.md`

## 6. Diagnóstico (mensagem para aprovação)

```
🩺 DIAGNÓSTICO DO STARTUP
Projeto: <nome provisório>  →  pasta/repositório: <prefixo-nome>
Tipo: <tipo> (template ai-saas-template)
Objetivo: <1 a 3 frases>
Usuários e problema: <resumo>
Pontuação: C1=<n> C2=<n> C3=<n> C4=<n> C5=<n>  → total <n>
Regras aplicadas: <faixa, pisos, 3×2>
Nível recomendado: <NIVEL>   (sobrescrito? <não | sim: motivo>)
Arquivos do SOURCE: <n> obrigatórios; opcionais mantidos: <lista ou nenhum>; opcionais removidos: <lista>
Contexto técnico: <respostas do bloco D>
Pré-preenchimento previsto: <arquivos da seção 7>
Premissas: <o que assumi a partir das respostas>
Pendências (a confirmar): <lista>
Responda "aprovado" ou diga o que ajustar.
```

## 7. Aplicar (somente depois de "aprovado")
1. Se for repositório git com commits, o script cria a tag `template-original`. Sem git, ele guarda o template em `.startup-backup/`.
2. Grave o diagnóstico aprovado em `diagnostico-startup.md` (na raiz).
3. Rode: `python tools/startup.py aplicar --nivel <NIVEL> --nome <prefixo-nome> [--remover caminho1,caminho2] [--ficha caminho/ficha.md]` (`--remover` só aceita opcionais do nível; `--ficha` guarda a Ficha do Discovery em `ARTEFATO/_logs/discovery/`).
4. **Pré-preencha** com as respostas, um arquivo por vez. **IDs de requisito** (`RF-nn`, `RNF-nn`, `RN-nn`, `API-nn`, `DAD-nn`, `INF-nn`): mantenha a coluna ID e o formato `TIPO-nn`; dê ID a cada item real que você preencher (próximo livre: `python tools/cobertura.py proximo TIPO`), nunca renumere. Troque `<...>` só onde houver dado; o resto fica para o planejamento e entra em `ARTEFATO/_logs/pendencias-startup.md`. Registre cada arquivo em `ARTEFATO/_logs/changelog-source.md` com origem `startup`. Respeite o limite do contexto-master do nível.

| Arquivo (se existir no nível) | O que preencher |
|---|---|
| `contexto-master.md` | produto, clientes e usuários, regras inegociáveis; mapa só com arquivos existentes |
| `00-produto/visao-e-escopo.md` | hipótese de negócio (frase com métrica), problema, objetivo, escopo do MVP, fora do escopo, métrica, prazo |
| `02-tecnico/stack.md` | stack (D1) |
| `02-tecnico/autenticacao-e-permissoes.md` | login (D3) e papéis citados |
| `02-tecnico/cobranca-e-assinaturas.md` | provedor de cobrança (D2) |
| `00-produto/planos-e-precos.md` | planos e preços citados (o resto 'a confirmar') |
| `04-qualidade/seguranca-e-lgpd.md` | dados pessoais citados (base legal 'a confirmar') |
| `03-agentes/guardrails.md` | ações proibidas e que exigem aprovação informadas |
| `04-qualidade/definicao-de-pronto.md` | métrica de sucesso e quem aprova |

5. **Rodada de equipamento** (skill `.claude/skills/equipar-projeto/SKILL.md`, já extraída do pacote): com base no diagnóstico (e na Ficha, se houver), proponha até 8 itens — do catálogo de `EQUIPAMENTO.md` §2 e da pesquisa para a stack/plataforma do projeto —, cada um com motivo, custo de tokens e fonte oficial. O usuário escolhe (pode ser "nenhum"); aplique só o escolhido e registre em `EQUIPAMENTO.md` §3.
6. Rode `python tools/startup.py concluir`: apaga o script de startup e **renomeia a pasta** para o nome do projeto.
7. Mensagem final: resumo do que foi criado, pendências, equipamento instalado (e o que o humano ainda precisa fazer: login, chaves) e o **próximo prompt** (P0 de `PROMPTS-PLANEJAMENTO.md`). Avise que a sessão deve ser reaberta na pasta nova (os hooks passam a valer) e que o projeto está no **ciclo v0** (`PROCESSO.md`).

**Passos manuais (sem terminal):** descompacte `niveis/<nivel>.zip` numa pasta nova `<prefixo-nome>`; no `MODO.md` dela preencha `projeto:` e `modo: PLANEJAMENTO`; apague os opcionais não mantidos e as linhas deles no mapa do `contexto-master.md`; cole o diagnóstico em `ARTEFATO/_logs/diagnostico-startup.md`.

## 8. Nomenclatura (pasta e repositório)
Padrão `<prefixo>-<nome-curto>`: minúsculas, números e hífens, sem acento, até 40 caracteres. Prefixos deste template: `saas-` (produto SaaS). Exemplos: `saas-gestao-fiscal`, `saas-agenda-clinicas`. O repositório no GitHub é obrigatório e criado logo após o equipamento (seção 9).

## 9. Regras deste setup (valem sobre as seções anteriores)
1. **Sem Ficha:** antes da rodada 1, siga `.claude/skills/brainstorming/SKILL.md`.
2. **Antes do equipamento**, instale o padrão do catálogo: `python tools/equipar.py selecionar C1,C2,C3,C4,C5` (acrescente `--sem-banco`, `--sem-tela` ou `--api` conforme o caso).
3. **Equipamento:** não há teto de itens; o limite é o orçamento (`python tools/equipar.py orcamento`). Padrão até 3%, extras até 2%.
4. **Backlog:** crie as primeiras tarefas da fatia 1 com a skill `priorizar-backlog`. Linear ou Trello são opcionais.
5. **GitHub (obrigatório):** depois do passo `concluir`, siga a skill `versionar` para criar o repositório privado. Isto substitui a regra de subir só após o planejamento.
