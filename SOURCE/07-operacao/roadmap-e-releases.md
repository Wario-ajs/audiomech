---
quando_ler: priorizar, planejar uma release ou decidir o que entra no MVP
modulo: saas   # nucleo | saas | codigo | multiagente
responsavel: <nome ou time>
modo_de_edicao: IA edita só em PLANEJAMENTO; em EXECUCAO é somente leitura
ultima_revisao: 2026-12-18
---


# 🗓️ Roadmap e releases

> Pré-preenchido no startup a partir da Ficha. `<...>` e `a confirmar` ficam para o PLANEJAMENTO.

## MVP (o que precisa existir para cobrar o primeiro cliente)
- F-01 a F-07 (RF-01 a RF-08), B2B oficinas.

## Agora / Próximo / Depois
| Agora | Próximo | Depois |
|---|---|---|
| Fatia 1: veículo + áudio → Top 3, checklist e proposta por urgência com aprovação | Fatia 2: OBD2 + pacote técnico; Fatia 3: exportação e compartilhamento da proposta | B2C, hardware, afiliação |

### Riscos (ordem de criticidade)
1. Falsos positivos do áudio: teste manual (Wizard of Oz) com 20–30 áudios reais, validação de qualidade, Top 3 com aviso e checklist obrigatório.
2. Viés de bancada e falta de disposição a pagar: testar fora do círculo familiar com build satisfatória (S08).
3. Bases OEM (lacuna, custo, licença): mapear fontes para 1 família; flag curado/lacuna.
4. Jurídico e LGPD (voz, placa/VIN, laudo): disclaimer, consentimento, retenção, foco B2B.
5. Offline/sync e OBD2: protótipo de fila offline e teste de bancada com adaptador; fallback manual.

## Releases
| Versão | Data-alvo | Conteúdo | Critério de lançamento |
|---|---|---|---|
| `v0.1.0` | <data> | <itens> | <ex.: 5 clientes beta usando por 2 semanas> |

## Feature flags
<Ferramenta e regra: toda feature arriscada nasce desligada.>
