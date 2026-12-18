---
name: manter-contexto
description: Use para manutenção do contexto do projeto - quando o usuário pedir "enxugar contexto", "otimizar tokens", "o contexto-master está grande", /manter-contexto, ou ao fim de cada PLANEJAMENTO antes do gate. Só em modo PLANEJAMENTO edita; em EXECUÇÃO apenas relata.
---
# Manter o contexto enxuto

**Objetivo:** cada sessão lê pouco e certo. Regra de ouro: um fato mora em **um** arquivo; os outros apontam para ele.

1. Rode `python tools/contexto.py orcamento` e `python tools/nivel.py verificar`.
2. Analise, sem editar ainda, e liste em até 10 itens:
   - `contexto-master.md` acima do limite do nível ou com detalhe que pertence a outro arquivo;
   - arquivos do SOURCE acima de 1500 tokens (sinal de assuntos misturados) → proposta de divisão;
   - **duplicação**: o mesmo número, regra ou lista em dois arquivos → qual fica, qual vira ponteiro;
   - exemplos do template ainda presentes, seções vazias, módulo opcional sem uso (candidato a `tools/nivel.py podar`);
   - linhas do mapa "leia quando..." vagas (ex.: "quando precisar") → gatilho concreto;
   - `ARTEFATO/_logs/` com changelog muito longo → arquivar entradas de ciclos fechados em `_logs/arquivo/`.
3. Peça "ok" com a lista numerada. Em **PLANEJAMENTO**, aplique só os itens aprovados, um arquivo por vez, sem mudar significado nem IDs, e registre em `changelog-source.md`. Em **EXECUÇÃO**, grave os itens como proposta em `ARTEFATO/_propostas-source/`.
4. Rode `orcamento` de novo e informe a economia (tokens antes → depois na leitura fixa).
