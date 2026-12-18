# 🎚️ Níveis de complexidade — `ai-saas-template`

> Objetivo: **agilidade e economia de tokens**. Quanto menos arquivos a IA lê e mantém, menos contexto gasto e menos retrabalho. Cada projeto usa **o menor nível que o protege de erros**. O nível é definido no **Startup building** (veja a seção 4).

## 1. Os três níveis

| | 🟢 SIMPLES | 🟡 MÉDIO | 🔴 COMPLEXO |
|---|---|---|---|
| **Exemplos** | MVP de validação, micro-SaaS sem cobrança, ferramenta web de um usuário | SaaS com assinatura, times e papéis, poucas integrações | B2B com contrato, multi-empresa com SSO, dados fiscais/sensíveis, várias integrações |
| **Arquivos obrigatórios no SOURCE** | 12 | 27 | 32 (+ módulos opcionais) |
| **Congelamento do SOURCE** | opcional | por tag | gate completo (PC + PG), revisão humana |
| **Prompts de planejamento** | 1 prompt único | 1 por pasta | 1 por arquivo |
| **Limite do `contexto-master.md`** | 40 linhas | 80 linhas | 120 linhas |

> As permissões do `MODO.md` valem **nos três níveis**: em EXECUÇÃO a IA nunca edita o SOURCE.

## 2. Pontuação (5 perguntas)

Cada resposta vale 0, 1 ou 2 pontos.

| # | Pergunta | 0 ponto | 1 ponto | 2 pontos |
|---|---|---|---|---|
| 1 | **Clientes e receita** | Sem cobrança ainda (validação/beta grátis) | Assinatura paga, B2C ou poucos clientes B2B | Muitos pagantes ou B2B com contrato/SLA |
| 2 | **Contas e permissões** | Um tipo de usuário, sem times | Contas com times e 2 a 3 papéis | Multi-empresa com papéis granulares, SSO ou auditoria |
| 3 | **Dados** | Só e-mail e dados do próprio produto | Dados pessoais comuns (nome, telefone, endereço) | Dados sensíveis, financeiros ou fiscais |
| 4 | **Integrações** | 0 ou 1, de baixo risco | Gateway de pagamento ou 2 a 4 APIs | 5 ou mais, ou críticas (fiscal/NF, ERP, banco) |
| 5 | **Escopo e equipe** | 1 a 2 módulos, 1 pessoa | 3 a 5 módulos, 2 a 3 pessoas | 6 ou mais módulos ou 4 ou mais pessoas |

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

## 3. Arquivos por nível

✅ obrigatório · ➖ opcional (vem no pacote; mantenha só se usar) · — não existe neste nível

| Arquivo | 🟢 Simples | 🟡 Médio | 🔴 Complexo |
|---|:-:|:-:|:-:|
| `00-produto/metricas-de-produto.md` | — | ➖ | ✅ |
| `00-produto/personas-e-jornadas.md` | — | ✅ | ✅ |
| `00-produto/planos-e-precos.md` | — | ✅ | ✅ |
| `00-produto/requisitos.md` | ✅ | ✅ | ✅ |
| `00-produto/visao-e-escopo.md` | ✅ | ✅ | ✅ |
| `01-dominio/fontes-de-verdade.md` | — | — | ✅ |
| `01-dominio/glossario.md` | — | ✅ | ✅ |
| `01-dominio/regras-de-negocio.md` | — | ✅ | ✅ |
| `02-tecnico/arquitetura.md` | ✅ | ✅ | ✅ |
| `02-tecnico/autenticacao-e-permissoes.md` | ✅ | ✅ | ✅ |
| `02-tecnico/cobranca-e-assinaturas.md` | — | ✅ | ✅ |
| `02-tecnico/contratos-de-api.md` | — | ✅ | ✅ |
| `02-tecnico/convencoes.md` | — | ✅ | ✅ |
| `02-tecnico/infra-e-observabilidade.md` | — | ➖ | ✅ |
| `02-tecnico/modelo-de-dados.md` | ✅ | ✅ | ✅ |
| `02-tecnico/multi-tenancy.md` | — | ✅ | ✅ |
| `02-tecnico/stack.md` | ✅ | ✅ | ✅ |
| `03-agentes/guardrails.md` | ✅ | ✅ | ✅ |
| `03-agentes/papeis-e-fluxo.md` | — | — | ➖ |
| `03-agentes/skills/criar-migracao.md` | — | ✅ | ✅ |
| `03-agentes/skills/escrever-codigo.md` | ✅ | ✅ | ✅ |
| `03-agentes/skills/escrever-documento.md` | — | ➖ | ➖ |
| `03-agentes/skills/implementar-endpoint.md` | — | ✅ | ✅ |
| `03-agentes/skills/revisar-entrega.md` | ✅ | ✅ | ✅ |
| `03-agentes/skills/trabalhar-issue.md` | ✅ | ✅ | ✅ |
| `04-qualidade/checklist-revisao.md` | — | ✅ | ✅ |
| `04-qualidade/definicao-de-pronto.md` | ✅ | ✅ | ✅ |
| `04-qualidade/estrategia-de-testes.md` | — | ✅ | ✅ |
| `04-qualidade/seguranca-e-lgpd.md` | — | ✅ | ✅ |
| `05-referencias/exemplos-de-saida/exemplo-documento.md` | — | — | ➖ |
| `05-referencias/schemas/exemplo-payload.md` | — | — | ➖ |
| `05-referencias/templates/template-documento.md` | — | — | ✅ |
| `05-referencias/templates/template-prompt.md` | — | — | ➖ |
| `06-decisoes/ADR-000-modelo.md` | — | ✅ | ✅ |
| `06-decisoes/ADR-001-exemplo.md` | — | — | ➖ |
| `07-operacao/roadmap-e-releases.md` | — | ✅ | ✅ |
| `07-operacao/suporte-e-incidentes.md` | — | — | ✅ |
| `contexto-master.md` | ✅ | ✅ | ✅ |

> Fonte: `niveis.json` (gerado pela factory). Não edite à mão.

## 4. Como o nível é definido

**Automático (recomendado): Startup building.** O template nasce em `modo: STARTUP`. Ao abrir o projeto e digitar `/startup` (Claude Code) ou "startup" (Cowork/outros agentes), o agente faz até 2 rodadas de perguntas, calcula a pontuação com `tools/startup.py pontuar`, mostra o **diagnóstico** para você aprovar, cria a estrutura do nível a partir de `niveis/<nivel>.zip`, pré-preenche o SOURCE, renomeia a pasta e entra em **PLANEJAMENTO**.

**Manual:** baixe `niveis/<nivel>.zip` do repositório do template, descompacte numa pasta com o nome do projeto (`NOMENCLATURA.md`) e preencha `projeto:` no `MODO.md`.

## 5. Prompts por nível
Os prompts do seu nível estão em `PROMPTS-PLANEJAMENTO.md` (gerado só com os arquivos que você tem).

## 6. Promoção de nível

**Quando promover**

- Primeiro cliente pagante ou plano pago lançado (do SIMPLES para o MÉDIO)
- Entrou SSO, auditoria ou cliente B2B com contrato
- Mais de 3 pessoas no time ou módulos novos todo mês
- Incidentes em produção se repetem: faltam `suporte-e-incidentes` e `infra-e-observabilidade`

**Como promover** (humano roda; baixe `niveis/complexo.zip` do template):
```
python tools/nivel.py promover --nivel MEDIO --origem complexo.zip
python tools/nivel.py promover --nivel MEDIO --origem complexo.zip --aplicar
```
1. O comando copia os arquivos que faltam e atualiza o `nivel:` do `MODO.md`.
2. Volte `modo:` para `PLANEJAMENTO` (registre o motivo no `MODO.md`).
3. Gere só os arquivos novos com os prompts do novo nível e atualize o mapa do `contexto-master.md`.
4. Rode `verificar`, congele de novo e incremente a versão do SOURCE.

## 7. Regras de economia de tokens

1. **Contexto-master curto**: respeite o limite do nível; detalhe vai nos outros arquivos.
2. **Mapa "leia quando..."**: a IA lê só o que a tarefa pede.
3. **Um arquivo por vez** em PLANEJAMENTO (no MÉDIO, uma pasta por vez).
4. **Sem duplicação**: um fato mora em um arquivo; os outros apontam para ele.
5. **Sem arquivo vazio**: módulo opcional que você não usa deve ser apagado, junto com a linha dele no mapa do `contexto-master.md`.
6. **Exemplos reais curtos** valem mais que instruções longas.
7. **Não reexplique o projeto na conversa**: melhore o SOURCE em PLANEJAMENTO e congele.
8. **Pergunte à ferramenta, não ao arquivo**: `python tools/contexto.py resumo` (estado), `mapa` (o que ler) e `refs ID` (só o trecho do ID). O hook de início de sessão já roda o `resumo`.
9. **Feche a sessão com `/fechar`**: a próxima começa pela nota de passagem, sem redescobrir o contexto.
10. **Meça**: `python tools/contexto.py orcamento` mostra os tokens por arquivo e a leitura fixa de cada sessão; rode `/manter-contexto` quando algo passar do limite.

## 8. Conformidade automática

| Comando | O que faz |
|---|---|
| `python tools/nivel.py verificar` | Confere `modo:` e `nivel:`, arquivos obrigatórios, placeholders `<...>` (erro em EXECUÇÃO, aviso em PLANEJAMENTO) e tamanho do contexto-master |
| `python tools/nivel.py proteger --base origin/main` | Se a base está em EXECUÇÃO, **bloqueia** PRs que alterem `SOURCE/`, `niveis.json` ou `tools/` |
| `python tools/cobertura.py matriz` / `checar` | IDs de requisito do SOURCE × issues: gera a matriz e acusa IDs sem issue (bloqueia no CI só em EXECUÇÃO). Veja `PROCESSO.md` |

O workflow `.github/workflows/verificar-nivel.yml` roda os três a cada push e PR. Ative **branch protection** na `main` exigindo esse check.
