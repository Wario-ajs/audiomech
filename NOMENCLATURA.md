# 🏷️ Nomenclatura

Regra geral: **minúsculo, hífen, sem acento e sem espaço**, até 40 caracteres. A pasta local e o repositório no GitHub têm **o mesmo nome**.

## 1. Repositórios

| Tipo | Padrão | Exemplo |
|---|---|---|
| Templates | `ai-project-template` · `ai-saas-template` · `ai-game-template` | — |
| Fábrica dos templates (manutenção) | `ai-po-setup-factory` | — |
| Projeto criado a partir do template | `<prefixo>-<nome-curto>` | `saas-gestao-fiscal`, `saas-agenda-clinicas` |

Prefixos deste template: `saas-` (produto SaaS).

- O nome é definido no **Startup building** e aplicado à pasta local; o repositório é criado no GitHub **depois**, já em PLANEJAMENTO.
- Projetos começam **privados**. Tópicos sugeridos: `vibe-coding`, `source-artefato`, `saas`.

## 2. Branches
Com ferramenta de gestão, comece pela **chave da issue** (a ferramenta liga a branch à issue). Sem ferramenta, use o **ID do SOURCE**.

| Uso | Padrão | Exemplo |
|---|---|---|
| Edição do SOURCE (PLANEJAMENTO) | `source/<chave>-<arquivo>` | `source/SAS-123-requisitos` |
| Nova entrega (EXECUÇÃO) | `feat/<chave>-<assunto>` | `feat/SAS-123-troca-de-plano` |
| Correção | `fix/<chave>-<assunto>` | `fix/SAS-123-troca-de-plano` |
| Melhoria técnica | `chore/<chave>-<assunto>` | `chore/SAS-123-limpar-logs` |
| Congelamento do SOURCE | `freeze/source-vX.Y` | `freeze/source-v1.0` |

## 3. Commits (Conventional Commits com escopo)

`<tipo>(<escopo>): <resumo> (<chave>)` — tipos: `feat`, `fix`, `docs`, `chore`, `refactor`, `test`.

| Escopo | Quando | Exemplo |
|---|---|---|
| `startup` | criação do projeto | `chore(startup): estrutura MEDIO aplicada` |
| `source` | mudança no SOURCE | `docs(source): numerar requisitos (SAS-123)` |
| `billing` ou `artefato` | entrega gerada | `feat(billing): troca de plano (SAS-123)` |
| `modo` | troca de modo, nível ou ciclo | `chore(modo): ciclo v1 em PLANEJAMENTO` |

## 4. Tags

| Tag | Significado |
|---|---|
| `template-original` | estado do template antes do startup |
| `source-vX.Y` | SOURCE congelado |
| `vX.Y.Z` | versão do produto (`0.x` = protótipo/MVP) |
| `vN` (ciclo) | fim do review do ciclo `N` (ex.: `v0` = build zero) |

## 5. Labels


Fase: `modo:planejamento` · `modo:execucao` · `fase:review` · Nível: `nivel:simples` · `nivel:medio` · `nivel:complexo`
Tipo de issue: `planejar-source` · `feature` · `alteracao` · `bug` · `tecnico` · `spike` · `proposta-source` · `feedback-review`
Review: `aprovada` · `ressalvas` · `reprovada`

## 6. Arquivos de entrega (ARTEFATO)

`AAAA-MM-DD_tipo_nome.ext` — ex.: `2026-11-21_relatorio_divergencias.md`.

## 7. Issues (qualquer ferramenta)

**Título:** `<Tipo>: <área ou arquivo> — <resultado observável>` (até 80 caracteres, sem nome de pessoa nem data).

| Tipo | Exemplo |
|---|---|
| Planejar SOURCE | `Planejar: requisitos.md — critérios de aceite do MVP` |
| Feature | `Feature: billing — troca de plano funcionando` |
| Bug | `Bug: billing — troca de plano sem erro ao repetir` |
| Proposta de SOURCE | `Proposta: requisitos.md — incluir limite de upload` |
| Feedback de review | `Review: billing — mensagem confusa no passo 2` |

Campo **Refs** de toda issue: IDs do SOURCE (ex.: `API-07`) e/ou caminhos. Modelos completos em `PROCESSO.md`.

## 8. IDs de requisito (dentro do SOURCE)

`<TIPO>-<nn>` (ex.: `API-07`): na 1ª coluna da tabela ou no título do item. Únicos, estáveis, nunca reaproveitados. Tipos deste template: `niveis.json` (chave `ids`) ou `python tools/cobertura.py ids`.
