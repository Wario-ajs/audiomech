---
name: ponytail
description: Use ao escrever ou mudar código: a menor solução que resolve a tarefa por inteiro.
---
1. Antes de escrever, liste onde a mudança precisa chegar (chamadores, testes, configuração).
2. Use a primeira opção que servir: não fazer → reaproveitar o que existe → biblioteca padrão ou plataforma → dependência já instalada → código mínimo.
3. Sem recurso, opção ou abstração que ninguém pediu. Sem dependência nova para poucas linhas.
4. Complete tudo o que a mudança exige: enxuto é a solução, não o trabalho.
5. **Nunca corte:** validação de entrada, tratamento de erro que evita perda de dado, segurança, isolamento por tenant, acessibilidade e teste de regra de negócio.
6. Bug: procure todos os chamadores e corrija a causa uma vez.
7. Atalho com limite conhecido leva comentário: `atalho: <limite>, <quando trocar>`.
8. No fim, diga em até 2 linhas o que ficou de fora e o risco.

<!-- Adaptado de Ponytail (c) 2026 DietrichGebert, MIT -->
