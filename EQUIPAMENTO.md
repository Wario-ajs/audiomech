# 🧰 EQUIPAMENTO — skills, plugins, MCP e hooks

> **Quem lê:** humanos, e o agente só quando rodar a skill `equipar-projeto` (`/equipar`).
> Três camadas: o **padrão** (vem instalado em todo projeto), o **catálogo do template** (generalista, escolhido na factory para `ai-saas-template`) e o **equipamento do projeto** (escolhido no startup e revisto a cada ciclo).

## 1. Padrão (já instalado)

| Item | Tipo | Para que |
|---|---|---|
| `trabalhar-issue` · `/issue` | skill + comando | Issue colada vira prompt (PLANEJAMENTO e EXECUÇÃO) |
| `retomar-sessao` · `/status` | skill + comando | Retomar o trabalho lendo só o resumo |
| `fechar-sessao` · `/fechar` | skill + comando | Nota de passagem em `ARTEFATO/_logs/sessoes.md` |
| `manter-contexto` · `/manter-contexto` | skill + comando | Enxugar o SOURCE (limite, duplicação, mapa) |
| `equipar-projeto` · `/equipar` | skill + comando | Esta rodada de equipamento |
| `ponytail` | skill | Código enxuto |
| `versionar` | skill | Repositório no GitHub, commit e push |
| `priorizar-backlog` | skill | P.O. sobre o `BACKLOG.md` |
| `tools/cockpit.py` · `/cockpit` | CLI + comando | Painel local: tokens gastos, fatias, kanban e biblioteca (não gasta tokens) |
| `tools/overlay.py` · `/overlay` | CLI + comando | Janela sempre visível no Windows: tokens, tarefa atual, fatia e subagentes |
| `tools/statusline.py` | barra de status | Rodapé do Claude Code: modelo, tarefa, fatia e custo da sessão (fora do contexto) |
| `tools/vscode-cockpit/` · `tools/extensao.py` | extensão do VS Code | Painel do cockpit numa aba e resumo na barra de status; instale com `python tools/extensao.py instalar` |
| `tools/produto.py` · aba PRODUTO | CLI | Hipótese, prontidão para lançamento, burnup, tempo de ciclo, previsão, escopo e custo por entrega |
| Hooks de eventos | hook | `tools/eventos.py` grava skills, subagentes e ferramentas em `ARTEFATO/_logs/eventos.jsonl` |
| `/po` · `/ux` · `/ui` · `/dev` · `/stack` | agentes (skills) | P.O., Designer de UX, Designer de UI, Engenheiro e definição de stack |
| `revisor-plano` · `qa` | subagentes | Gate do planejamento (1x por fatia) e QA no fim da fatia |
| `tools/jornada.py` · `/proximo` | CLI | Progressão guiada: o próximo passo do projeto, sem gastar tokens |
| `tools/modo.py` | CLI | Troca PLANEJAMENTO ↔ EXECUÇÃO com registro (P.O. com seu sim, ou botão do cockpit) |
| `tools/equipar.py` | CLI | Instala itens de `catalogo/` e mede o orçamento (padrão 3%, extras 2%; subagentes até 20% da fatia) |
| Hook **SessionStart** | hook | `tools/contexto.py resumo` no início de cada sessão |
| Hook **PreToolUse** | hook | `tools/contexto.py guarda`: bloqueia edição proibida pelo modo |
| `tools/contexto.py` | CLI | `resumo`, `mapa`, `refs`, `orcamento`, `sessao` |

## 2. Catálogo do template (generalista)

Sugestões para qualquer projeto `ai-saas-template`. **Nada aqui vem instalado**: a rodada de equipamento escolhe o que serve.

| # | Item | Tipo | Para que | Quando | Custo de tokens / risco | Fonte |
|---|---|---|---|---|---|---|
| 1 | Playwright MCP | mcp | Testes E2E e roteiro de review navegando o sistema | só na fatia com tela, para conferir o fluxo principal; desligue depois | alto: definições das ferramentas ficam carregadas e cada captura de tela consome contexto | github.com/microsoft/playwright-mcp |
| 2 | MCP do banco (Postgres/Supabase) em leitura | mcp | Conferir schema e migrações sem colar DDL no chat | EXECUÇÃO, só ambiente de dev | médio · risco: papel somente leitura | documentação do provedor do banco |
| 3 | MCP do provedor de cobrança (ex.: Stripe) | mcp | Conferir produtos, preços e webhooks em modo teste | EXECUÇÃO de cobrança | médio · risco: só chaves de teste | documentação do provedor escolhido em D2 |
| 4 | MCP de observabilidade (ex.: Sentry) | mcp | Ler erros de produção para abrir issues de Bug | operação e incidentes | baixo | documentação do provedor |
| 5 | product-management:write-spec | skill (plugin) | Transformar features da Ficha em requisitos com critérios de aceite | PLANEJAMENTO de `requisitos.md` | baixo (carrega só quando usada) | plugin product-management |
| 6 | engineering:system-design / architecture | skill (plugin) | Modelo de dados, multi-tenancy e ADRs | PLANEJAMENTO técnico | baixo | plugin engineering |
| 7 | security-review | skill (embutida no Claude Code) | Revisão de segurança antes do merge em issues `risco:*` | EXECUÇÃO | baixo | Claude Code |
| 8 | DIREÇÃO: frontend-design (Anthropic) | skill | Define a direção estética antes de codificar | primeira tela de um produto com interface | baixo fixo (~50 tokens) · ~2,3 mil ao acionar · repositório sem licença declarada: instale pelo comando oficial | github.com/anthropics/skills |
| 9 | DIREÇÃO: ui-ux-pro-max | skill | Escolher estilo, paleta e fontes de um catálogo | primeira tela, se preferir escolher entre estilos prontos | baixo fixo · ~4,7 mil ao acionar (a maior) · MIT | github.com/nextlevelbuilder/ui-ux-pro-max-skill |
| 10 | POLIMENTO: Impeccable | skill | Auditar e polir espaçamento, layout e tipografia de telas prontas | uma vez, ao fechar a fatia com tela | baixo fixo · ~1,9 mil ao acionar, mais a pasta reference/ (não medida) · Apache-2.0 | github.com/pbakaus/impeccable |
| 11 | POLIMENTO (alternativa): Taste Skill | skill | Regras com medidas contra layout genérico de IA | no lugar do Impeccable, nunca junto | baixo fixo · ~1,5 mil ao acionar · MIT | github.com/Leonxlnx/taste-skill |
| 12 | REVISÃO: web-design-guidelines (Vercel) | skill | Revisar o código da interface contra regras de acessibilidade e UX | antes de publicar a fatia | baixo fixo · ~0,5 mil ao acionar, mais a busca das regras · sem licença declarada: instale pelo comando oficial | github.com/vercel-labs/agent-skills |

> Comandos de instalação mudam: confirme sempre na fonte oficial no momento de instalar.

### Pesquisar na rodada do projeto (depende das escolhas do projeto)

- **Design de interface (produto com tela):** Escolha UMA skill de direção e UMA de polimento (nunca várias: regras se repetem e custam contexto). Polimento roda uma vez ao fechar a fatia; Playwright MCP só nas fatias com tela. Leia o SKILL.md antes de instalar e confirme comando e licença na fonte.

## 3. Equipamento do projeto

Preenchido pela skill `equipar-projeto` (no startup e em cada `/equipar`).

| Data | Item | Tipo | Motivo neste projeto | Onde ficou (`.mcp.json`, `.claude/settings.json`, skill, comando) | Aprovado por |
|---|---|---|---|---|---|
| 2026-12-18 | engineering:architecture | skill | ADR da stack e do motor de áudio (TSK-001) | já disponível (plugin engineering) | Usuário |
| 2026-12-18 | engineering:system-design | skill | Modelo de dados, fila offline e API | já disponível (plugin engineering) | Usuário |
| 2026-12-18 | security-review | skill | Revisar login, áudio e dados pessoais antes do merge | já disponível (embutida no Claude Code) | Usuário |
| 2026-12-18 | Skills do Expo (`expo-overview`, `expo-router`, `expo-native-ui`, `expo-module`, `expo-dev-client`, `eas-app-stores`, `expo-design-system`, `expo-ui`) | skill | App mobile; substituem o plugin, que estourava o orçamento de extras | `.claude/skills/` e `skills-lock.json` | Usuário |
| 2026-12-18 | Skills da Supabase | plugin | Auth, RLS e Storage | plugin instalado no escopo do projeto (`.claude/settings.json`) | Usuário |
| 2026-12-18 | Skill oficial do FastAPI | skill | Padrões da API | quando houver código (vem em `fastapi/.agents/skills/fastapi`) | Usuário |
| 2026-12-18 | Supabase CLI | CLI | Banco local e migrações (precisa de Docker) | planejado: TSK-002 | Usuário |
| 2026-12-18 | Boas práticas de Postgres da Supabase | plugin | Esquema e RLS | planejado: TSK-002 | Usuário |
| 2026-12-18 | Maestro CLI (sem MCP) | CLI | Teste do app no aparelho ou emulador | planejado: fechar a fatia 1 | Usuário |
| 2026-12-18 | Plugin da Sentry | plugin | Erros do app e da API | planejado: antes do piloto | Usuário |

**Pendências do humano** (login OAuth, chaves, reiniciar sessão):

- Reiniciar a sessão para os plugins valerem.

## 4. Regras

1. Só entra o que alguém **escolheu**; cada item com motivo.
2. Prefira **CLI ou skill** a MCP quando fizerem o mesmo: cada servidor MCP carrega as definições das ferramentas em toda sessão.
3. **Sem segredos** no repositório: `.mcp.json` usa `${VARIAVEL}`; as variáveis vão no `.env.example`.
4. MCP que escreve em sistema real (banco, pagamento, deploy) só em leitura ou ambiente de teste.
5. Item sem uso há um ciclo sai (remova e registre aqui).
