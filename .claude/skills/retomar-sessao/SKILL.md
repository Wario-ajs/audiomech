---
name: retomar-sessao
description: Use no início de uma sessão de trabalho, quando o usuário disser "retomar", "onde paramos", "status" ou digitar /status, para recuperar o estado do projeto gastando o mínimo de tokens.
---
# Retomar sessão (barato)

1. Rode `python tools/contexto.py resumo`. Se o hook de início de sessão já mostrou o resumo, **não rode de novo**.
2. **Não abra** `MODO.md`, a matriz, os logs nem o SOURCE inteiro: o resumo já traz modo, nível, ciclo, cobertura, pendências, propostas e a nota da última sessão.
3. Responda em até 6 linhas: onde o projeto está, o que a última sessão deixou como "próximo" e **uma** sugestão de próximo passo (issue, arquivo do SOURCE ou prompt de `PROMPTS-PLANEJAMENTO.md`).
4. Só depois que o usuário escolher a tarefa, leia o mapa (`python tools/contexto.py mapa`) e os Refs (`python tools/contexto.py refs <IDs ou arquivo#seção>`).
