---
quando_ler: criar ou alterar tabela, campo, índice ou migração
modulo: codigo   # nucleo | saas | codigo | multiagente
responsavel: <nome ou time>
modo_de_edicao: IA edita só em PLANEJAMENTO; em EXECUCAO é somente leitura
ultima_revisao: 2026-12-18
---


# 🗄️ Modelo de dados

> Pré-preenchido no startup a partir da Ficha. `<...>` e `a confirmar` ficam para o PLANEJAMENTO.

## Entidades
> Cada entidade tem um **ID** (`DAD-nn`), citado pelas issues em **Refs**. Candidatas, derivadas dos dados da Ficha; campos e relações a definir.

| ID | Entidade | Descrição | Pertence ao tenant? | Dados pessoais? |
|---|---|---|---|---|
| DAD-01 | `tenant` | Oficina/instância | — | a confirmar |
| DAD-02 | `usuario` | Pessoa com login e papel | ✅ | e-mail, credenciais |
| DAD-03 | `cliente` | Contato informado na OS | ✅ | contato |
| DAD-04 | `veiculo` | Marca, modelo, ano, motorização | ✅ | placa, VIN/chassi |
| DAD-05 | `triagem` | Áudio, categoria, suspeitas e hipóteses | ✅ | áudio (voz incidental) |
| DAD-06 | `leitura_dtc` | Códigos OBD2 | ✅ | — |
| DAD-07 | `checklist` | Rotinas de confirmação | ✅ | — |
| DAD-08 | `proposta` | Itens por urgência | ✅ | a confirmar |

## Campos padrão de toda tabela de negócio
`id` (UUID) · `tenant_id` · `criado_em` · `atualizado_em` · `excluido_em` (soft delete, se usar)

## Relacionamentos
a confirmar

## Regras de migração
1. Toda mudança de schema é uma migração versionada em `ARTEFATO/codigo/` (nunca alteração manual no banco).
2. Migrações são **compatíveis para trás** (adicionar antes de remover; remover só na release seguinte).
3. <Ferramenta de migração: ex.: Prisma, Alembic>
