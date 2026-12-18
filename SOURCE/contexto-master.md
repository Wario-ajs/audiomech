---
quando_ler: SEMPRE — é o primeiro arquivo que todo agente lê
modulo: nucleo   # nucleo | saas | codigo | multiagente
responsavel: <nome ou time>
modo_de_edicao: IA edita só em PLANEJAMENTO; em EXECUCAO é somente leitura
ultima_revisao: 2026-12-18
---

# 🧠 Contexto Master — AudioMech

## 0. 🚦 Modo do projeto
**Antes de tudo, leia `MODO.md`.** `PLANEJAMENTO` = a IA edita o SOURCE por prompt direto. `EXECUCAO` = SOURCE somente leitura; a IA gera artefatos e propõe mudanças.

## 1. Produto em 3–5 linhas
AudioMech: triagem mecânica guiada por áudio do motor. Entrega hipóteses ranqueadas, checklist de confirmação, referências técnicas (OEM, torques) e proposta por urgência, para reduzir o tempo de diagnóstico e a incerteza do orçamento. Triagem, nunca laudo definitivo.

## 2. Clientes e usuários
| Perfil | Quem é | O que faz no produto |
|---|---|---|
| Dono/Admin | Oficina independente (B2B, foco) | Gerencia a conta e a assinatura |
| Mecânico de bancada | Equipe da oficina | Grava o áudio, vê hipóteses e executa o checklist |
| Consultor/Orçamentista | Equipe da oficina | Monta a proposta por urgência |
| Avaliador de usados | Profissional de pré-compra | Triagem antes da compra/revenda |
| Dono de carro (B2C) | Fase posterior | Aquisição e efeito viral |

## 3. Regras inegociáveis (máx. 7)
1. **Leia `MODO.md` antes de agir.** Em EXECUÇÃO o SOURCE é **somente leitura**; mudanças vão para `ARTEFATO/_propostas-source/`.
2. Todo dado de cliente pertence a um `tenant` (cada oficina é um `tenant`); **nenhuma consulta sem filtro de tenant**.
3. Nunca usar dados reais de clientes em testes, exemplos ou prompts.
4. Nunca apresentar áudio ou OBD2 como certeza absoluta.
5. Exigir contexto mínimo do veículo e da captura antes da triagem.
6. Separar queixa/risco crítico de sugestão preventiva na proposta.
7. Não inventar peça, código OEM, torque ou diagrama: marcar a lacuna.

## 4. Mapa do SOURCE — "leia quando..."
| Arquivo | Leia quando... |
|---|---|
| `00-produto/visao-e-escopo.md` | precisar entender o que está dentro/fora do escopo |
| `00-produto/requisitos.md` | for construir ou validar uma funcionalidade |
| `00-produto/personas-e-jornadas.md` | desenhar fluxo, tela ou onboarding |
| `00-produto/planos-e-precos.md` | algo depender de plano, limite ou preço |
| `00-produto/metricas-de-produto.md` | instrumentar eventos ou medir sucesso |
| `01-dominio/glossario.md` | encontrar um termo do negócio que não conhece |
| `01-dominio/regras-de-negocio.md` | aplicar cálculo, regra ou restrição |
| `02-tecnico/stack.md` | escolher biblioteca, linguagem ou versão |
| `02-tecnico/arquitetura.md` | criar/alterar componente ou integração |
| `02-tecnico/convencoes.md` | for nomear, formatar, testar ou tratar erros |
| `02-tecnico/modelo-de-dados.md` | criar/alterar tabela, campo ou migração |
| `02-tecnico/contratos-de-api.md` | criar/alterar endpoint ou webhook |
| `02-tecnico/multi-tenancy.md` | qualquer consulta ou dado de cliente |
| `02-tecnico/autenticacao-e-permissoes.md` | login, convite, papel ou permissão |
| `02-tecnico/cobranca-e-assinaturas.md` | assinatura, pagamento, trial ou limite de plano |
| `02-tecnico/infra-e-observabilidade.md` | deploy, ambiente, log, alerta ou custo |
| `03-agentes/guardrails.md` | antes de qualquer ação com efeito externo |
| `03-agentes/skills/*.md` | a tarefa casar com uma skill |
| `03-agentes/skills/trabalhar-issue.md` | o usuário colar uma issue ou digitar /issue |
| `04-qualidade/definicao-de-pronto.md` | for declarar uma entrega como concluída |
| `04-qualidade/seguranca-e-lgpd.md` | tocar em dado pessoal, segredo ou permissão |
| `04-qualidade/estrategia-de-testes.md` | escrever ou revisar testes |
| `07-operacao/roadmap-e-releases.md` | priorizar ou planejar uma release |
| `06-decisoes/` | houver dúvida do tipo "por que foi feito assim?" |

## 5. Onde gravar o que você gerar
| Tipo | Pasta |
|---|---|
| Código, migrações e testes | `ARTEFATO/codigo/` |
| Specs, textos, documentação | `ARTEFATO/documentos/` |
| Scripts e automações | `ARTEFATO/automacoes/` |
| Não revisado | `ARTEFATO/_rascunhos/` |
| Sugestão de mudança no SOURCE | `ARTEFATO/_propostas-source/` |
| Registro do que você fez | `ARTEFATO/_logs/` |

## 6. Como trabalhar
1. Leia `MODO.md`, depois este arquivo, e consulte só o que o mapa indicar.
2. Se faltar informação, **pergunte** em vez de supor.
3. Gere em `_rascunhos/`, passe pela skill `revisar-entrega` e só então mova para a pasta final.
4. Registre em `_logs/changelog-ia.md`.
