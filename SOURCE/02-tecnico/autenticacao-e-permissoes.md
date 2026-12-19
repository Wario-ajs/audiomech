---
quando_ler: login, cadastro, convite, papel ou permissão
modulo: codigo   # nucleo | saas | codigo | multiagente
responsavel: <nome ou time>
modo_de_edicao: IA edita só em PLANEJAMENTO; em EXECUCAO é somente leitura
ultima_revisao: 2026-12-18
---


# 🔐 Autenticação e permissões

> Pré-preenchido no startup a partir da Ficha. `<...>` e `a confirmar` ficam para o PLANEJAMENTO.

## Autenticação
- Provedor: Supabase Auth
- Métodos: e-mail e senha no MVP (a Ficha §E cita link mágico como alternativa); login de instância com SSO na fase B2C
- Sessão: mantida no aparelho até a pessoa sair; sem MFA no MVP
- Recuperação de conta: link enviado ao e-mail
- Entrada (fatia 1): autocadastro; quem se cadastra cria a oficina e vira `admin`. Convites ficam para depois

## Papéis
| Papel | Descrição |
|---|---|
| `admin` | Dono/Admin |
| `mecanico` | Mecânico de bancada |
| `consultor` | Consultor/Orçamentista |

## Matriz de permissões
Fatia 1: todo usuário da própria oficina pode tudo; ninguém acessa dados de outra oficina. Matriz por papel fica para quando houver convites.

> A checagem de permissão acontece **no servidor**; esconder botão na tela não é permissão.
