---
name: priorizar-backlog
description: Use para registrar requisito, feature ou bug novo, priorizar o BACKLOG.md ou escolher a próxima tarefa.
---
Fonte: `BACKLOG.md`, sempre pelo script (não edite a tabela à mão). Linear ou Trello são espelhos opcionais.

**Item novo**
1. Épico: `stack` (arquitetura, dados, APIs), `features` (funções sobre a stack) ou `interface` (experiência e acabamento; a tela básica pertence à feature).
2. Pergunte: "sem isso dá para testar a hipótese?" Se der, `--prio depois`. Falha de segurança ou perda de dado é `critico`. O resto é `agora`.
3. Fatia: o menor passo de valor que atravessa os três épicos (1, 2, 3...).
4. `python tools/backlog.py nova "título" --epico features --fatia 1 --prio agora --depende TSK-001 --esforco P --refs RF-01`

**Próxima tarefa:** `python tools/backlog.py proxima`. Explique a sugestão em 2 linhas; a pessoa aprova antes de começar.

**Andamento:** `python tools/backlog.py mover TSK-001 fazendo|revisao|feito`. Uma em andamento por vez. `feito` só com aprovação da pessoa.

Toda mudança de status grava data em `ARTEFATO/_logs/backlog-historico.jsonl` (tempo de ciclo, burnup e previsão no cockpit): por isso, nunca edite a tabela à mão.

Antes de passar para EXECUÇÃO: `python tools/backlog.py cobertura` liga os IDs do SOURCE às tarefas.
