---
name: fechar-sessao
description: Use quando o usuário encerrar a sessão ("fechar", "por hoje é isso", "encerrar", /fechar) ou antes de uma troca de agente, para deixar uma nota de passagem curta que a próxima sessão lê em vez de redescobrir o contexto.
---
# Fechar sessão (nota de passagem)

1. Escreva **uma** linha por campo, sem repetir o que já está no SOURCE ou nos changelogs:
   - `feito:` o que mudou nesta sessão (arquivos ou IDs, chave da issue)
   - `próximo:` a próxima ação concreta
   - `atenção:` bloqueio, pergunta em aberto ou decisão pendente (ou "nada")
2. Grave com `python tools/contexto.py sessao "feito: ... | próximo: ... | atenção: ..."` (a ferramenta guarda só as 15 últimas).
3. Se houve decisão que muda o SOURCE e o modo é EXECUÇÃO, confirme que existe a proposta em `ARTEFATO/_propostas-source/`.
4. Sugira o commit (`tipo(escopo): resumo (chave)`) se houver mudança não commitada. Não faça commit sem pedido.
