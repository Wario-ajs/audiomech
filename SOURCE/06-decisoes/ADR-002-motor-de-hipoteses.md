---
quando_ler: dúvida sobre como as hipóteses são geradas a partir do áudio
modulo: codigo
modo_de_edicao: IA edita só em PLANEJAMENTO; em EXECUCAO é somente leitura
ultima_revisao: 2026-12-18
---

# ADR-002 — Motor de hipóteses híbrido (regras + LLM multimodal)

**Status:** aceita (usuário, 2026-12-18).

## Contexto
O MVP precisa exibir hipóteses ranqueadas como triagem (RF-03, RN-01) e ainda não há áudios rotulados em volume para treinar um modelo próprio.

## Decisão
A base curada da 1ª família de motor filtra as candidatas por veículo e categoria do ruído. Um LLM multimodal analisa o áudio, ordena e explica essas candidatas, sem criar hipótese fora da base. Provedor e modelo: a confirmar.

## Alternativas descartadas
- Só regras: não testa a análise acústica.
- LLM multimodal direto: maior risco de hipótese inventada.
- Classificador acústico próprio: faltam dados de treino.

## Consequências a validar
- Testar com 20–30 áudios reais antes de construir o ranking; o teste define provedor e modelo.
- Depende da base curada com fontes licenciadas; fora dela, lacuna explícita.
- Há custo por análise e dependência de rede (sem internet, o áudio fica na fila).
- O provedor passa a ser suboperador de dados: o áudio pode conter voz, e o consentimento precisa cobrir o envio (LGPD).
