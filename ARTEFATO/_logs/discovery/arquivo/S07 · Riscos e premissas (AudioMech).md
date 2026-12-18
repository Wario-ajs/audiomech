# S07 · Riscos e premissas (AudioMech)

**Título:** [Riscos] AudioMech: premissas e riscos a testar
**Status:** Concluído · **Hipótese/projeto:** AudioMech (saas-audiomech) · **Data:** 2026-12-18
**Destino na Ficha:** Seção H · **Timebox (dias):** 1
**Labels sugeridas:** `Área: Riscos` · `Tipo: Síntese` · `resultado:validada` · `fonte:gemini` · `ai-assistida`

## Pergunta
Em que estamos apostando sem prova e o que pode inviabilizar a hipótese?

## Hipótese
Existem no máximo 5 riscos críticos, e todos têm teste ou plano.

## Como estudar
1. Liste as premissas (ex.: 'o público paga', 'conseguimos a integração', 'a equipe entrega em 8 semanas').
2. Para cada risco: probabilidade e impacto (alto, médio, baixo), e o que fazer.
3. Marque os que precisam de resposta **antes** do Go e os que podem esperar o PLANEJAMENTO.

**Prompt para o Gemini (copie e ajuste):**
> Revise esta hipótese e as conclusões do Discovery: <cole a Ficha parcial>. Liste as premissas mais frágeis e os riscos de produto, mercado, técnico, legal (LGPD) e de equipe. Para cada um, dê probabilidade, impacto e um teste barato para reduzir o risco. Ordene do mais crítico ao menos crítico.

## Timebox
Até 1 dia(s). Concluído dentro do prazo.

## Saída esperada
Tabela de riscos (descrição, probabilidade, impacto, ação, bloqueia o Go?).

## Critério de decisão
**Validada** se nenhum risco crítico fica sem plano. Risco crítico sem plano é motivo de Pivot ou No-Go.

## Premissas mais frágeis (sem prova em campo)
- **Acurácia acústica em ambiente real:** captura em oficina barulhenta sem excesso de falsos positivos.
- **Disposição a pagar e arquitetura dual:** franquia/cotas por instância B2B e add-ons sem canibalizar o foco técnico com o B2C.
- **Disponibilidade e licenciamento de dados técnicos:** base curada da 1ª família de motor sem raspagem frágil ou violação de direitos.
- **Viabilidade técnica das superfícies:** desktop-first (Tauri/C# + fila offline + OBD2 Bluetooth) e espelho web no dia a dia de bancada.
- **Redução do viés de origem:** sustentação em oficinas independentes externas e aderência à LGPD.

## Tabela de riscos críticos
| # | Risco (categoria) | Prob. | Impacto | Teste barato / mitigação | Bloqueia o Go? |
|---|---|---|---|---|---|
| 1 | Falsos positivos / baixa confiabilidade do áudio (Produto / Técnico) | Alta | Alto | Wizard of Oz com 20–30 áudios reais (marcha lenta + 2.500 RPM), validação de qualidade na captura, Top 3 com aviso de triagem e checklist obrigatório. | Sim (ou condição na build) |
| 2 | Viés de bancada e falta de DAP (Mercado) | Alta | Alto | Testar em oficinas independentes fora do círculo familiar quando houver build satisfatória (S08 postergada para pós-build). | Condicional (teste real pós-build) |
| 3 | Lacuna, custo ou licenciamento de bases OEM/diagramas (Técnico / Legal) | Média | Alto | Mapear fontes licenciadas/abertas para 1 família de motor, usar flag `curado | lacuna` e proibir invenção de torque/código. | Sim (antes do Go) |
| 4 | Risco jurídico/reputacional e LGPD (Legal / LGPD) | Média | Alto | Disclaimer explícito de "triagem, não perícia/garantia", aviso/consentimento, sem biometria vocal, retenção/anonimização (Arts. 7, 12, 15, 16 e 18). | Sim (antes do Go) |
| 5 | Fragmentação de superfícies e perda de sync offline / OBD2 (Técnico / Equipe) | Média | Médio | Validar protótipo único de fila offline + teste de bancada OBD2 Bluetooth; manter fallback manual. | Não (PLANEJAMENTO / Fatia 2) |

## Decisão sobre S08
**Postergada para pós-build:** sem uma build satisfatória em mãos, a validação externa agora seria especulativa. O teste real com usuários/oficinas ocorrerá sobre a primeira build funcional.

## Resultado
- [x] Validada   - [ ] Invalidada   - [ ] Inconclusiva   - [ ] Pivô

**Síntese em 3 a 5 linhas (em suas palavras):**
Os 5 riscos críticos do AudioMech (confiabilidade do áudio, viés/DAP, bases OEM, LGPD/laudo e fragmentação desktop/offline/OBD2) estão mapeados com plano de mitigação. A validação externa (S08) fica explicitamente condicionada à existência de uma build funcional para evitar opiniões especulativas sobre algo abstrato.

## Destino na Ficha
Seção H · [x] atualizada (Google Docs sincronizado)

## Fontes
- [ ] Ficha da Hipótese Audiomech (Seções A–G e Aprendizados até S06)
- [ ] LGPD / ANPD (Lei nº 13.709/2018 — Arts. 7, 12, 15, 16 e 18) — conferência jurídica pendente
- [ ] Registro da sessão S07 (decisão de postergar S08 para pós-build)

**Sessões de chat usadas:** S07 · Riscos e premissas (AudioMech)

+++ Pesquisa do Gemini
Consolidação S07 (AudioMech):
- Premissas sem prova: acurácia acústica em campo, DAP fora da oficina familiar, licenciamento de bases OEM/diagramas, estabilidade do fluxo offline/OBD2 e conversão B2C sem ruído jurídico.
- Riscos críticos ordenados (1 a 5): falsos positivos do áudio, viés de bancada/DAP, lacuna/licenciamento OEM, LGPD/risco de laudo e sync offline/OBD2.
- Encaminhamento: S08 postergada para validação real após build satisfatória; próximo passo S09 · Gate (Seções H e I).
+++