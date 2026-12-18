---
quando_ler: escolher biblioteca, linguagem, ferramenta ou versão
modulo: codigo   # nucleo | codigo | cowork | multiagente
responsavel: <nome ou time>
modo_de_edicao: IA edita só em PLANEJAMENTO; em EXECUCAO é somente leitura
ultima_revisao: 2026-12-18
---


# 🧱 Stack Tecnológica

> Pré-preenchido no startup a partir da Ficha. `<...>` e `a confirmar` ficam para o PLANEJAMENTO.

| Camada | Tecnologia | Versão | Observação |
|---|---|---|---|
| App mobile (oficina) | Expo (React Native) | a confirmar | Android primeiro, depois iOS; gravação e OBD2 |
| Web (desktop) | Expo para web, mesmo projeto | a confirmar | laudos, proposta, pacote técnico e administração |
| API | Python (FastAPI) | a confirmar | |
| Banco/armazenamento | Supabase (PostgreSQL + Storage) | a confirmar | isolamento por `tenant_id` (RLS); tabela curada da 1ª família de motor (curado / lacuna) |
| IA/áudio (motor de hipóteses) | Híbrido: regras sobre a base curada + LLM multimodal com áudio (provedor e modelo a confirmar) | a confirmar | a base filtra os candidatos pelo contexto e categoria; o LLM só ordena e explica, sem criar hipótese fora da base; testar com 20–30 áudios reais antes de construir o ranking |
| Pagamentos | Asaas (candidato; alternativas Stripe, Pagar.me) | | fallback manual no piloto |
| Autenticação | Supabase Auth, e-mail e senha | | SSO na fase B2C |
| Infra/CI | a confirmar | | |

## ✅ Bibliotecas permitidas
- React Native Reusables (MIT): componentes de interface; conferir compatibilidade com Expo e web ao iniciar o código.
- Lucide: ícones comuns.
- `react-native-svg`: ícones isométricos, carroceria, onda sonora e gráficos.

## ⛔ Proibido / não usar
- <lib/prática> — <motivo>
- **Exemplo:** `requests` sem timeout — usar `httpx` com timeout obrigatório.

## Variáveis de ambiente (apenas nomes, nunca valores)
| Nome | Para quê |
|---|---|
| `API_KEY_X` | <chave do serviço X> |
