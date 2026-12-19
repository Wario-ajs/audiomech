---
name: definir-stack
description: Use no /stack ou quando a stack do projeto ainda não foi decidida: compara até 3 stacks com prós e contras, a pessoa escolhe e o equipamento da stack começa.
---
1. Base (barata): `python tools/contexto.py resumo`, a Ficha ou o diagnóstico do startup e `SOURCE/02-tecnico/stack.md`. Identifique a **plataforma** do artefato (web, app mobile, desktop, API, automação, CLI): ela manda na escolha.
2. Proponha **até 3 stacks** aplicáveis, numa tabela:
   `| # | Stack | Plataforma | Prós | Contras | Custo (hospedagem/licença) | Curva p/ 1 pessoa | Risco |`
   Confirme na documentação oficial o que for versão, preço ou limite; o que não confirmar, marque "a confirmar". Destaque uma como recomendada, com o motivo em 1 linha.
3. A pessoa escolhe por múltipla escolha (ferramenta de perguntas). Nada é decidido sem a escolha.
4. Registre: ADR com o próximo número a partir de `SOURCE/06-decisoes/ADR-000-modelo.md` (alternativas com prós e contras) e atualize `SOURCE/02-tecnico/stack.md`. Marque: `python tools/jornada.py marcar stack`.
5. **Equipamento da stack** (skill `equipar-projeto`, foco na stack): bibliotecas, skills, extensões do editor, ambiente (SDK, emulador, banco local), CLI e MCP **da stack escolhida**. Inclua as skills de código da stack que o agente Engenheiro vai usar junto com a `ponytail`. Registre em `EQUIPAMENTO.md` e marque `python tools/jornada.py marcar equip-stack`.
6. Feche com o bloco de próximo passo (`python tools/jornada.py proximo`): o startup termina aqui; recomende encerrar a sessão e abrir uma nova com `/po`.
