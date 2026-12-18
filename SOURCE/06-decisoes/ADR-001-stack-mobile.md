---
quando_ler: dúvida sobre por que mobile/Expo, Supabase ou banco compartilhado
modulo: codigo
modo_de_edicao: IA edita só em PLANEJAMENTO; em EXECUCAO é somente leitura
ultima_revisao: 2026-12-18
---

# ADR-001 — Mobile com Expo e web para desktop

**Status:** aceita (usuário, 2026-12-18). Substitui o "desktop primeiro" da Ficha §G.

## Contexto
O áudio é gravado ao lado do motor e a ferramenta no navegador do celular é pouco amigável. Desktop primeiro exigiria três superfícies.

## Decisão
Um projeto Expo (Android primeiro, depois iOS, e web no desktop), API FastAPI, Supabase (PostgreSQL, Auth, Storage) e banco compartilhado com `tenant_id` + RLS.

## Consequências a validar
- Gravar sem filtro de ruído ou ganho automático; pode exigir módulo nativo.
- OBD2 no iPhone tende a exigir adaptador BLE.
- Publicação exige contas de desenvolvedor Apple e Google.
- Supabase passa a ser suboperador de dados (LGPD).
