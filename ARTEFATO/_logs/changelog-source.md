# Changelog do SOURCE (modo PLANEJAMENTO)

Registre aqui **toda edição do SOURCE feita pela IA** durante o planejamento. Em EXECUÇÃO este arquivo não é usado.

| Data | Arquivo | O que mudou | Prompt usado | Revisado por |
|---|---|---|---|---|
| AAAA-MM-DD | `SOURCE/...` | <resumo em 1 linha> | <#> da tabela de prompts | <nome> |
| 2026-11-21 | `SOURCE/01-dominio/glossario.md` (exemplo) | Incluiu 18 termos | #4 | Dono do projeto |

| 2026-12-18 | startup | estrutura criada: nível MEDIO, projeto saas-audiomech, 1 opcional(is) removido(s) | tools/startup.py (diagnóstico aprovado) |
| 2026-12-18 | startup | Ficha do Discovery guardada em ARTEFATO/_logs/discovery/ficha.md | tools/startup.py |
| 2026-12-18 | `SOURCE/contexto-master.md` | pré-preenchido | startup · ficha | a revisar |
| 2026-12-18 | `SOURCE/00-produto/visao-e-escopo.md` | pré-preenchido | startup · ficha §A-D, F, H | a revisar |
| 2026-12-18 | `SOURCE/00-produto/personas-e-jornadas.md` | pré-preenchido | startup · ficha §B | a revisar |
| 2026-12-18 | `SOURCE/00-produto/requisitos.md` | pré-preenchido | startup · ficha §D, E | a revisar |
| 2026-12-18 | `SOURCE/00-produto/planos-e-precos.md` | pré-preenchido | startup · ficha §F | a revisar |
| 2026-12-18 | `SOURCE/00-produto/metricas-de-produto.md` | pré-preenchido | startup · ficha §F | a revisar |
| 2026-12-18 | `SOURCE/01-dominio/regras-de-negocio.md` | pré-preenchido | startup · ficha §D, E, H | a revisar |
| 2026-12-18 | `SOURCE/02-tecnico/stack.md` | pré-preenchido | startup · ficha §G | a revisar |
| 2026-12-18 | `SOURCE/02-tecnico/arquitetura.md` | pré-preenchido | startup · ficha §G | a revisar |
| 2026-12-18 | `SOURCE/02-tecnico/modelo-de-dados.md` | pré-preenchido | startup · ficha §G | a revisar |
| 2026-12-18 | `SOURCE/02-tecnico/autenticacao-e-permissoes.md` | pré-preenchido | startup · ficha §E, G | a revisar |
| 2026-12-18 | `SOURCE/02-tecnico/multi-tenancy.md` | pré-preenchido | startup · ficha §G | a revisar |
| 2026-12-18 | `SOURCE/02-tecnico/cobranca-e-assinaturas.md` | pré-preenchido | startup · ficha §F, G | a revisar |
| 2026-12-18 | `SOURCE/04-qualidade/seguranca-e-lgpd.md` | pré-preenchido | startup · ficha §E, G | a revisar |
| 2026-12-18 | `SOURCE/03-agentes/guardrails.md` | pré-preenchido | startup · ficha §E, G, H | a revisar |
| 2026-12-18 | `SOURCE/04-qualidade/definicao-de-pronto.md` | pré-preenchido | startup · ficha §F, I | a revisar |
| 2026-12-18 | `SOURCE/07-operacao/roadmap-e-releases.md` | pré-preenchido | startup · ficha §D, H | a revisar |
| 2026-12-18 | `SOURCE/` stack, arquitetura, multi-tenancy, autenticação, LGPD, contexto-master, ADR-001 | stack trocada para Expo + FastAPI + Supabase | pedido do usuário | Usuário (decisão) |
| 2026-12-18 | `SOURCE/02-tecnico/stack.md` | motor de hipóteses: híbrido (regras + LLM multimodal); provedor a confirmar | pedido do usuário | Usuário (decisão) |
| 2026-12-18 | `SOURCE/02-tecnico/arquitetura.md`, `SOURCE/06-decisoes/ADR-002-motor-de-hipoteses.md` | motor de hipóteses híbrido registrado | pedido do usuário | Usuário (decisão) |
| 2026-12-18 | `SOURCE/00-produto/requisitos.md` | RF-01, RF-03 e RF-06 ajustados; RF-09 (resultado da confirmação) criado | pedido do usuário | Usuário (decisão) |
| 2026-12-18 | `SOURCE/00-produto/personas-e-jornadas.md` | jornada alinhada ao RF-03 (sem probabilidades) | pedido do usuário | Usuário (decisão) |
| 2026-12-18 | `SOURCE/00-produto/requisitos.md`, `personas-e-jornadas.md` | fluxo de interface aprovado: RF-10 a RF-15, navegação e jornada | pedido do usuário | Usuário (aprovação) |
| 2026-12-18 | `SOURCE/00-produto/requisitos.md`, `02-tecnico/stack.md`, `02-tecnico/convencoes.md` | protótipo visual aprovado: cor e prévia do veículo, bibliotecas de interface, identidade visual | pedido do usuário | Usuário (aprovação) |
| 2026-12-19 | `SOURCE/00-produto/requisitos.md`, `04-qualidade/definicao-de-pronto.md`, `04-qualidade/seguranca-e-lgpd.md`, `02-tecnico/autenticacao-e-permissoes.md` | aprovador, 1ª família de motor (Fiat Fire 1.0), retenção do áudio (90 dias), sessão e recuperação de conta | /po planejamento | Usuário (decisão) |
| 2026-12-19 | `SOURCE/` requisitos, autenticação, LGPD, visão, roadmap | ressalvas do revisor: áudio provisório (10-30 s, WAV/M4A), cobertura só Uno, autocadastro, consentimento, proposta por urgência na fatia 1 | /po ressalvas | Usuário (decisão) |
| 2026-12-19 | `SOURCE/00-produto/requisitos.md` | RF-13: passo OBD2 opcional e simulado na fatia 1 | /revisar-plano | Usuário (decisão) |
