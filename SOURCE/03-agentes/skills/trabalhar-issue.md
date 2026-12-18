---
quando_ler: o usuário colar uma issue (Linear, Jira, GitHub, planilha ou texto livre), digitar /issue ou pedir "trabalhe esta tarefa"
modulo: nucleo
responsavel: gerado pelo ai-po-setup-factory (não edite; mude em comum/trabalhar-issue.md)
modo_de_edicao: somente leitura para agentes
---

# 🎫 Skill: trabalhar-issue

> A issue colada é o prompt. Em **PLANEJAMENTO** ela diz qual arquivo do SOURCE detalhar; em **EXECUÇÃO**, o que construir em `ARTEFATO/`. O agente **não acessa** a ferramenta de gestão: lê o texto colado e devolve um relatório para a pessoa colar como comentário.

## 1. Contrato da issue

| Campo | Obrigatório | Exemplo |
|---|---|---|
| Chave | sim (ou "sem chave") | `SAS-123` |
| Tipo | sim | Planejar SOURCE · Feature · Alteração · Bug · Técnico · Spike |
| Refs | sim | IDs (RF, RNF, RN, API, DAD, INF) e/ou arquivos, ex.: `RF-04`, `SOURCE/00-produto/requisitos.md` |
| Objetivo | sim | 1 a 3 frases |
| Fora do escopo | recomendado | o que **não** fazer |
| Critérios de aceite · Como testar | sim em EXECUÇÃO | lista verificável · passos ou comando |
| Notas para o agente | opcional | bloco `+++ Agent notes` |

Faltou campo obrigatório: **não comece**; liste o que falta.

## 2. Passo a passo

1. **Estado:** use o resumo do início de sessão; se não houver, `python tools/contexto.py resumo` (não abra `MODO.md` inteiro).
2. **Tipo × modo:**

| Tipo | PLANEJAMENTO | EXECUÇÃO |
|---|---|---|
| Planejar SOURCE | ✅ edite só os arquivos dos Refs | ⛔ pare: um humano volta o modo; ofereça proposta em `ARTEFATO/_propostas-source/` |
| Feature · Alteração · Bug · Técnico | ⛔ no máximo protótipo descartável em `ARTEFATO/_rascunhos/`, se pedido | ✅ construa em `ARTEFATO/` |
| Spike | ✅ só em `ARTEFATO/_rascunhos/` | ✅ só em `ARTEFATO/_rascunhos/` |

3. **Leia só os Refs, pelo trecho:** `python tools/contexto.py refs RF-04 SOURCE/arquivo.md#Seção`. Abra o arquivo inteiro só se for editá-lo (PLANEJAMENTO) ou se o trecho não bastar. Em EXECUÇÃO, trecho com `< >` ou `a confirmar` = **pare** e pergunte.
4. Skill indicada na issue e `SOURCE/03-agentes/guardrails.md` só se houver efeito externo.
5. **Plano** em 3 a 6 linhas; issue grande ou ambígua: peça "ok" antes.
6. **Execute só o escopo.** Dúvida: pare só a parte afetada e pergunte (até 3 opções + recomendação). Em EXECUÇÃO, a resposta que muda o SOURCE vira proposta em `ARTEFATO/_propostas-source/` (Origem = chave).
7. **Relatório** (seção 4). Nunca diga que a issue está concluída: quem aprova é uma pessoa.

## 3. Regras por modo

**PLANEJAMENTO:** siga o template do arquivo; troque exemplos por dados reais; **não invente** (`a confirmar`). Todo requisito ganha ID (RF, RNF, RN, API, DAD, INF); novo ID = `python tools/cobertura.py proximo <TIPO>`; nunca renumere nem reaproveite. Log em `ARTEFATO/_logs/changelog-source.md`. Sugira (sem criar) as issues de execução dos IDs novos.

**EXECUÇÃO:** **nunca edite `SOURCE/`**. Saída: `codigo/`, `documentos/`, `automacoes/`.
- Teste automatizado é obrigatório quando a issue toca dados de cliente, cobrança, autenticação, schema ou contrato de API; peça revisão humana do diff nesses casos.
- Toda consulta respeita o isolamento por tenant (`multi-tenancy.md`); migrações são versionadas e compatíveis para trás.
- Segredos só em variáveis de ambiente; nada de dado pessoal em log.
- Documento: gere em `ARTEFATO/_rascunhos/` e aplique `SOURCE/03-agentes/skills/revisar-entrega.md` antes de mover. Log em `ARTEFATO/_logs/changelog-ia.md`.
- Um assunto por vez. Outro problema encontrado vira sugestão de issue.

**Sempre:** não acesse a ferramenta de gestão nem mude status sem pedido explícito; não edite `MODO.md`, `AGENTS.md`, `niveis.json` nem `tools/`.

## 4. Relatório (formato fixo, para colar como comentário)

```
🧾 Relatório — {chave} · {título}
Modo: {modo} · Ciclo: {vN} · Nível: {nível}
Feito: {1 a 3 linhas}
Arquivos alterados: {lista}
IDs criados ou alterados: {lista ou "nenhum"}
Como revisar / testar: {passos}
Critérios de aceite: {cada um: ok | pendente + motivo}
Fora do escopo (não feito): {lista}
Propostas de SOURCE: {arquivos em _propostas-source/ ou "nenhuma"}
Perguntas em aberto: {lista ou "nenhuma"}
Sugestões de novas issues: {título + Refs, ou "nenhuma"}
Commit sugerido: {tipo}({escopo}): {título} ({chave})
```
