---
quando_ler: tocar em dado pessoal, segredo, permissão ou exportação de dados
modulo: saas   # nucleo | saas | codigo | multiagente
responsavel: <nome ou time>
modo_de_edicao: IA edita só em PLANEJAMENTO; em EXECUCAO é somente leitura
ultima_revisao: 2026-12-18
---


# 🛡️ Segurança e LGPD

> Pré-preenchido no startup a partir da Ficha. `<...>` e `a confirmar` ficam para o PLANEJAMENTO.

## Dados pessoais tratados
| Dado | Finalidade | Base legal (LGPD) | Retenção | Quem acessa |
|---|---|---|---|---|
| e-mail, credenciais e papel | login | a confirmar | a confirmar | a confirmar |
| contato do cliente (quando informado) | ordem de serviço/proposta | a confirmar | a confirmar | a confirmar |
| placa, VIN/chassi, metadados do veículo | triagem | a confirmar | a confirmar | a confirmar |
| áudio (risco de voz incidental; sem biometria vocal) | triagem, incluindo análise por provedor de IA | consentimento, com aviso e aceite antes de gravar (validar com advogado antes de clientes reais) | 90 dias após a gravação, ou exclusão antes a pedido; o laudo permanece | a confirmar |
| DTCs, checklists, propostas | triagem e orçamento | a confirmar | a confirmar | a confirmar |

## Direitos do titular
Exportar dados: <como> · Excluir conta e dados: <como e prazo> · Canal do encarregado (DPO): <e-mail>

## Regras de segurança
1. Segredos só em variáveis de ambiente / cofre; nunca no repositório.
2. Senhas com hash forte (ou provedor de autenticação); nunca em log.
3. Dependências com verificação automática de vulnerabilidades.
4. Dados pessoais **não** vão para prompts de IA de terceiros sem anonimização ou base legal.
5. Incidente com dado pessoal: seguir `07-operacao/suporte-e-incidentes.md` e avaliar comunicação à ANPD.

## Suboperadores
| Serviço | Dado compartilhado | País |
|---|---|---|
| Supabase | contas, clientes, veículos, áudios e propostas | a confirmar (região do projeto) |
| Provedor de IA (a escolher na TSK-008) | áudio do motor e contexto do veículo, sem dados do cliente | a confirmar |
