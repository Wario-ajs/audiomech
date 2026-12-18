# Cockpit do setup (extensão do VS Code)

Mostra o cockpit do projeto numa aba do VS Code e um resumo na barra de status (tarefa atual, fatia e tokens). Não gasta tokens: lê o servidor local `tools/cockpit.py`.

- **Instalar:** `python tools/extensao.py instalar` (precisa do comando `code` no PATH).
- **Abrir:** clique no item `cockpit` da barra de status ou rode **Cockpit: abrir painel** na paleta de comandos.
- Se o servidor não estiver no ar, a extensão o inicia e o encerra ao fechar a janela.
- Ajustes: `cockpitSetup.porta`, `cockpitSetup.python`, `cockpitSetup.intervaloSegundos`.
