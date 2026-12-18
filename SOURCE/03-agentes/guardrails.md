---
quando_ler: ANTES de qualquer ação com efeito fora do rascunho
modulo: nucleo   # nucleo | codigo | cowork | multiagente
responsavel: <nome ou time>
modo_de_edicao: IA edita só em PLANEJAMENTO; em EXECUCAO é somente leitura
ultima_revisao: 2026-12-18
---


# 🛡️ Guardrails

> Pré-preenchido no startup a partir da Ficha. `<...>` e `a confirmar` ficam para o PLANEJAMENTO.

## ⛔ Nunca fazer
1. Editar `SOURCE/` quando `MODO.md` estiver em EXECUÇÃO (propor em `_propostas-source/`), ou alterar `MODO.md`, `AGENTS.md` e `CLAUDE.md` em qualquer modo.
2. Apresentar resultado de áudio ou OBD2 como certeza.
3. Inventar peça, código OEM, torque ou diagrama.
4. Usar voz para identificação biométrica.

## ✋ Exige aprovação humana antes
| Ação | Quem aprova |
|---|---|
| Piloto com áudio ou dado real de cliente (bases OEM e LGPD resolvidas antes) | Decisor do projeto |

## ✅ Pode fazer sozinho
- Ler o SOURCE, gerar rascunhos, rodar testes locais, registrar logs.

## Dados sensíveis
- Sem dado sensível intencional. Tratar áudio, placa, VIN e contato como dados pessoais: mascarar em exemplos e logs.

## Quando em dúvida
Pare, descreva a dúvida em uma frase e pergunte ao usuário.

## 🏢 Regras específicas de SaaS
- ⛔ Executar migração, script ou deploy em **produção**.
- ⛔ Ler, copiar ou usar **dados reais de clientes** (use dados fictícios).
- ⛔ Alterar preços, planos ou regras de cobrança fora de `00-produto/planos-e-precos.md`.
- ⛔ Criar consulta sem filtro de `tenant_id`.
- ⚠️ Com aprovação humana: novas dependências pagas, novos suboperadores de dados, mudanças de permissão.
