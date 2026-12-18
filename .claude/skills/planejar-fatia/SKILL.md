---
name: planejar-fatia
description: Use antes de começar uma fatia do produto, para quebrá-la em tarefas testáveis.
---
1. Defina o valor da fatia em uma frase e registre o que ela testa da hipótese e o sinal esperado: `python tools/backlog.py fatia N --testa "..." --sinal "..."` (aparece no cockpit, aba PRODUTO).
2. Liste arquivos a criar ou mudar, seguindo os padrões existentes.
3. Quebre em tarefas que se testam sozinhas, com nomes, interfaces e teste esperado (sem escrever o código).
4. Registre cada uma com `priorizar-backlog`, com dependências.
5. Peça aprovação antes de implementar.

<!-- Adaptado de Superpowers (c) 2025 Jesse Vincent, MIT -->
