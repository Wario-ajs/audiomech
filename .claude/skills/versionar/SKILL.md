---
name: versionar
description: Use depois de equipar o projeto (criar o repositório) e depois de cada revisão aprovada (commit e push).
---
## Criar o repositório (uma vez, obrigatório, logo após o startup e o equipamento)
1. Confira `gh auth status`. Sem login, peça para a pessoa rodar `gh auth login`.
2. `git init -b main` se preciso; confira o `.gitignore` (`.env*`, `.startup-backup/`, dependências, build).
3. Mostre o nome (o de `projeto:` no `MODO.md`) e a visibilidade (**privado** por padrão) e peça confirmação.
4. `git add -A`, confira a lista, commit `chore: setup inicial` e `gh repo create <nome> --private --source . --push`.

## Commit e push (depois da revisão aprovada)
1. Só com `verificar-pronto` cumprido e a pessoa tendo aprovado.
2. `git status` e `git diff`: só arquivos da tarefa.
3. Procure segredos no diff (chaves, tokens, senhas, `.env`). Achou: pare.
4. Um commit por tarefa: `tipo(épico): título (TSK-001)`. Tipos: feat, fix, chore, docs, refactor, test.
5. `git push`. Nunca use `--force` nem reescreva histórico sem pedido.
