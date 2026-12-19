# AGENTS.md

Projeto **SaaS** com **SOURCE / ARTEFATO** e dois modos (**PLANEJAMENTO** e **EXECUÇÃO**).

## Início de sessão (barato)
1. O estado vem do resumo (hook de início de sessão ou `python tools/contexto.py resumo`). Não abra `MODO.md` inteiro, matriz nem logs para "se situar".
2. Obedeça o `modo:`: **PLANEJAMENTO** edita só o arquivo do SOURCE que o usuário indicar; **EXECUÇÃO** nunca edita `SOURCE/`. Modo ausente ou inválido = EXECUÇÃO.
3. Leia o mapa "leia quando..." (`python tools/contexto.py mapa`) e **só** os arquivos ou trechos que a tarefa pede (`python tools/contexto.py refs <ID ou arquivo#seção>`).
4. Trabalhe só com os arquivos do `nivel:`. Respeite `SOURCE/03-agentes/guardrails.md` antes de ação com efeito externo. Em dúvida, pergunte.
5. **Não leia sem pedido** (são para humanos): `README.md`, `PROCESSO.md`, `NIVEIS.md`, `PROMPTS-PLANEJAMENTO.md`, `NOMENCLATURA.md`, `EQUIPAMENTO.md`, `INTEGRACOES.md` (se existir), `GUIA-DA-ARQUITETURA-SAAS.md`, `ARTEFATO/_logs/discovery/`, a pasta `cockpit/` e `ARTEFATO/_logs/eventos.jsonl`.

## PLANEJAMENTO
- Edite `SOURCE/` só por indicação do usuário, um arquivo por vez. Nada final em `ARTEFATO/` (só `_rascunhos/`).
- Troque exemplos pelos dados do usuário; **não invente** (`a confirmar`). Log em `ARTEFATO/_logs/changelog-source.md`.

## EXECUÇÃO
- **Nunca edite `SOURCE/`**: erro ou lacuna vira proposta em `ARTEFATO/_propostas-source/`.
- Toda consulta com filtro de tenant; segredos só em variáveis de ambiente; nenhum dado pessoal em log.
- Documento: `_rascunhos/` → skill `verificar-pronto` → pasta final. Log em `ARTEFATO/_logs/changelog-ia.md`.

## Trabalho por issue e skills
- Issue colada ou `/issue`: siga `SOURCE/03-agentes/skills/trabalhar-issue.md` (a issue é o prompt; só os Refs; relatório no fim). Não acesse a ferramenta de gestão sem pedido.
- IDs (ex.: `API-07`) são estáveis: nunca reaproveite nem renumere. Próximo livre: `python tools/cobertura.py proximo <TIPO>`.
- Skills padrão em `.claude/skills/` (outros agentes: leia o `SKILL.md` correspondente): `retomar-sessao` (/status), `fechar-sessao` (/fechar), `manter-contexto`, `equipar-projeto` (/equipar).

## Backlog e fatias
- As tarefas vivem em `BACKLOG.md` (use `python tools/backlog.py`; skill `priorizar-backlog`). Entrega por fatias; épicos stack, features e interface. Linear e Trello são opcionais.
- Tarefa do backlog vale como issue: Refs e título vêm dele. Código sempre com a skill `ponytail`; commit e push com `versionar`, depois da revisão aprovada.

## Agentes e progressão guiada
- Papéis (skills em `.claude/skills/`, comandos em `.claude/commands/`): **P.O.** `/po` (planejamento, triagem de novidade, troca de modo com sim/não), **UX** `/ux`, **UI** `/ui`, **Engenheiro** `/dev <TSK>`; subagentes **revisor-plano** (`/revisar-plano`, 1x por fatia antes de executar), **qa** (`/qa`, 1x no fim da fatia) e **revisor** (diff da fatia).
- Novidade durante a EXECUÇÃO (mudança, funcionalidade nova, spike): pare e chame a skill `po` antes de continuar.
- **Toda resposta termina com o próximo passo:** rode `python tools/jornada.py proximo` e cole o bloco, mesmo que a pessoa siga outro caminho. Ao concluir uma etapa, marque-a (`python tools/jornada.py marcar <etapa>`).
- O modo só muda por `python tools/modo.py` depois de um **sim** explícito da pessoa (ou pelo botão do cockpit).

## Sempre
- Nunca edite à mão `MODO.md` (só via `tools/modo.py` com aprovação), `AGENTS.md`, `CLAUDE.md`, `niveis.json` nem `tools/`. Só humanos aprovam.
