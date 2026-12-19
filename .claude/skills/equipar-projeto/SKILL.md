---
name: equipar-projeto
description: Use na rodada de equipamento do startup, quando o usuário pedir /equipar, "quais skills/plugins/MCP usar", ou ao abrir um novo ciclo, para propor melhorias (skills, plugins, conexões MCP, hooks) específicas deste projeto, deixar o usuário escolher e instalar só o aprovado.
---
# Equipar o projeto (rodada específica)

O template já vem com o equipamento **padrão** e um catálogo **generalista** em `EQUIPAMENTO.md`. Esta rodada escolhe o que serve **a este projeto**.

1. **Base de análise (barata):** `python tools/contexto.py resumo`, a seção "Catálogo do template" de `EQUIPAMENTO.md` e o que o projeto já decidiu: stack, integrações, plataforma (no startup: o diagnóstico aprovado e a Ficha, se houver; depois: `refs` dos arquivos técnicos).
2. **Pesquise** primeiro os temas de `EQUIPAMENTO.md` §2 "Pesquisar na rodada do projeto" (obrigatórios quando se aplicam) e depois (busca na web ou marketplace de plugins, se disponível) itens além do catálogo que casem com a stack e os sistemas citados. Para cada um, confirme **na fonte oficial** que existe, como instala hoje e se exige conta ou chave. Sem fonte oficial: não proponha.
3. **Liste** em tabela, sem teto de quantidade, dentro do orçamento (`python tools/equipar.py orcamento`: padrão 3%, extras 2%; mostre o % de cada item e o total), ordenados por valor:
   `| # | Item | Tipo (skill, plugin, MCP, hook, CLI) | Para que neste projeto | Custo de tokens/risco | Fonte |`
   - Prefira CLI e skill a MCP quando fizerem o mesmo (MCP carrega definições de ferramentas em toda sessão).
   - MCP com escrita em sistema real (banco, pagamento, deploy) só em modo leitura ou ambiente de teste, e marcado como risco.
4. **O usuário escolhe** (ferramenta de perguntas com múltipla escolha, se existir). Nada é instalado sem escolha explícita.
5. **Aplique só o escolhido, no escopo do projeto:**
   - MCP → `.mcp.json` na raiz, **sem segredos** (use `${VARIAVEL}` e liste as variáveis no `.env.example`);
   - hook ou permissão → `.claude/settings.json` (preserve os hooks existentes);
   - skill → `.claude/skills/<nome>/SKILL.md` curto, apontando para o conteúdo no SOURCE quando for regra do projeto;
   - plugin/skill externa → registre o comando de instalação; o humano executa.
6. **Registre** na seção "Equipamento do projeto" de `EQUIPAMENTO.md` (item, tipo, motivo, data, quem aprovou) e diga o que o humano ainda precisa fazer (login OAuth, chave, reiniciar sessão).
7. Nunca edite `MODO.md`, `AGENTS.md`, `CLAUDE.md`, `niveis.json` nem `tools/`.

O catálogo local está em `catalogo/` (instale com `python tools/equipar.py adicionar <nome>`). Use Superpowers e ECC como referência para recomendar skills e agentes além dele.
**Fases:** `/equipar projeto` (gestão e organização do escopo), `/equipar stack` (bibliotecas, skills, extensões e ambiente da stack do ADR, incluindo as skills de código do Engenheiro) e `/equipar planejamento` (interface e testes da fatia, compatíveis com a stack). Ao terminar, marque a fase com `python tools/jornada.py marcar <equip-projeto|equip-stack|equip-N>`.
Projeto com tela: no máximo UMA skill de direção e UMA de polimento (EQUIPAMENTO.md §2); Playwright MCP só nas fatias com tela.
