# 🧩 ai-saas-template

> Template para produtos SaaS (do MVP de validação ao B2B com contratos). Arquitetura **SOURCE / ARTEFATO**, modos **PLANEJAMENTO / EXECUÇÃO** e **3 níveis de complexidade** escolhidos automaticamente no *Startup building*.

## Como iniciar um projeto
1. No GitHub, **Use this template** → *Download ZIP* (ou clone) e abra a pasta **localmente**.
2. Abra o agente na pasta:
   - **Claude Code:** digite `/startup`
   - **Cowork / Codex / outros:** digite `startup`
3. Responda as perguntas (até 2 rodadas) **ou entregue a Ficha do Discovery** (`/startup caminho/ficha.md`): o agente valida a Ficha, pergunta só o que bloqueia e monta o diagnóstico a partir dela. **Aprove o diagnóstico.**
4. O agente cria a estrutura do nível, pré-preenche o SOURCE, faz a **rodada de equipamento** (skills, plugins, MCP para este projeto; você escolhe), renomeia a pasta (ex.: `saas-gestao-fiscal`, `saas-agenda-clinicas`) e entra em **PLANEJAMENTO**.
5. Logo após o startup e o equipamento, o projeto vira um repositório privado no GitHub (skill `versionar`).
6. A partir daí o projeto evolui em **ciclos** (v0, v1...): PLANEJAMENTO → EXECUÇÃO → review humano. A gestão é humana e a IA trabalha com a **issue colada no chat** (skill `trabalhar-issue`, `/issue`). Tudo em `PROCESSO.md`, dentro do projeto.

## Níveis

| Nível | Exemplos | Arquivos no SOURCE |
|---|---|---|
| 🟢 SIMPLES | MVP de validação, micro-SaaS sem cobrança, ferramenta web de um usuário | 12 |
| 🟡 MÉDIO | SaaS com assinatura, times e papéis, poucas integrações | 27 |
| 🔴 COMPLEXO | B2B com contrato, multi-empresa com SSO, dados fiscais/sensíveis, várias integrações | 32 + opcionais |

## Estrutura do template
```
📦 ai-saas-template/
├── 📄 README.md         → este arquivo (humanos)
├── 🚀 STARTUP.md        → instruções do Startup building (o agente lê só ele)
├── 🧾 STARTUP-FICHA.md  → startup a partir da Ficha do Discovery (lido só se houver Ficha)
├── 🚦 MODO.md           → modo: STARTUP
├── 📄 AGENTS.md · CLAUDE.md · .claude/commands/startup.md
├── 📁 niveis/           → simples.zip · medio.zip · complexo.zip · niveis.json
├── 📁 tools/startup.py  → aplica o nível, renomeia a pasta, checa os pacotes
└── 📁 .github/workflows/checar-template.yml
```

## Uso manual (sem agente)
Baixe `niveis/<nivel>.zip`, descompacte numa pasta `<prefixo>-<nome>` e siga o `README.md` de dentro do pacote.

## Outros templates
`ai-project-template`, `ai-game-framework (ai-game-factory)`

## Manutenção
Os pacotes são **gerados** pelo repositório `ai-po-setup-factory` (`python build.py`). Não edite os zips à mão; o check `checar-template` falha se pacote, `niveis.json` e `STARTUP.md` divergirem.
