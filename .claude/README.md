# .claude/ — adaptadores do Claude Code

O conteúdo real do projeto está em `SOURCE/`. Aqui ficam automações e ponteiros finos (gerados pela factory; não edite à mão, exceto o que a skill `equipar-projeto` adicionar).

| Item | O que faz |
|---|---|
| `settings.json` → hook **SessionStart** | Roda `python tools/contexto.py resumo` e entrega ao agente o estado do projeto (modo, nível, ciclo, cobertura, pendências, última sessão). O agente não precisa abrir `MODO.md`, matriz nem logs. |
| `settings.json` → hook **PreToolUse** | Roda `python tools/contexto.py guarda` antes de Edit/Write: bloqueia `SOURCE/` fora de PLANEJAMENTO e `MODO.md`, `AGENTS.md`, `CLAUDE.md`, `niveis.json`, `tools/` sempre. |
| `skills/trabalhar-issue` · `commands/issue.md` | Issue colada (ou `/issue`) vira prompt |
| `skills/retomar-sessao` · `/status` | Retoma a sessão gastando poucos tokens |
| `skills/fechar-sessao` · `/fechar` | Grava a nota de passagem em `ARTEFATO/_logs/sessoes.md` |
| `skills/manter-contexto` · `/manter-contexto` | Enxuga o SOURCE (limite, duplicação, mapa) |
| `skills/equipar-projeto` · `/equipar` | Propõe e instala skills, plugins, MCP e hooks específicos do projeto (`EQUIPAMENTO.md`) |
| `skills/revisar-entrega` | Ponteiro para a skill do SOURCE |

**Python:** os hooks chamam `python`. Se no seu sistema o comando for `py` ou `python3`, troque no `settings.json`. Sem Python, os hooks falham sem bloquear nada (o agente segue as regras do `AGENTS.md`).

**Reforço extra (opcional):** `exemplos/settings.*.json` têm regras `permissions.deny` por modo. O hook `guarda` já cobre o mesmo caso sem precisar trocar arquivo ao mudar de modo. Valide a sintaxe na documentação do Claude Code.

Se o projeto não usar Claude Code, apague esta pasta; o `AGENTS.md` aponta os mesmos arquivos para outros agentes.
