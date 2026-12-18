# S06 · Técnico, dados e integrações (AudioMech)

**Título:** [Técnico] AudioMech: stack, login, dados e integrações
**Status:** Concluído · **Hipótese/projeto:** AudioMech (saas-audiomech) · **Data:** 2026-12-18
**Destino na Ficha:** Seção G · **Timebox (dias):** 2
**Labels sugeridas:** `Área: Técnico e dados` · `Tipo: Estudo` · `resultado:validada` · `fonte:gemini` · `estimativa` · `ai-assistida`

## Pergunta
O MVP é tecnicamente viável com a equipe e que dados, papéis e integrações ele exige?

## Hipótese
Cabe em arquitetura desktop-first com apoio mobile/ferramentas externas, login simples (e-mail e senha), 3 papéis mínimos de usuário, single-tenant isolado no MVP (evoluindo para SSO/multi-tenant B2C) e 5 integrações mapeadas (áudio, OBD2, notificações, catálogos e cobrança com fallback manual), sem dado sensível intencional e com tratamento LGPD definido.

## Como estudar
1. Escolha a stack (ou 'não sei') e o login (e-mail e senha, Google, SSO).
2. Liste papéis de usuário (ex.: admin e membro) e se há várias empresas (multi-tenant).
3. Liste os **dados pessoais** que o produto guarda e se há dado sensível, financeiro ou fiscal.
4. Liste integrações (cobrança, e-mail, ERP, fiscal, banco) e marque as críticas.
5. Anote o que exige cuidado de LGPD.

## Timebox
Até 2 dia(s). Concluído dentro do prazo.

## Saída esperada
Respostas técnicas (stack, login, papéis, multi-tenant, dados pessoais, integrações) prontas para as perguntas do startup.

## Critério de decisão
**Validada** se nenhuma integração crítica ou dado sensível bloqueia o MVP. **Inconclusiva** se depender de API ou autorização ainda desconhecida (vira risco).

## Resultado
- [x] Validada   - [ ] Invalidada   - [ ] Inconclusiva   - [ ] Pivô

**Síntese em 3 a 5 linhas (em suas palavras):**
Proposta para o decisor: o MVP do AudioMech é tecnicamente viável em recorte single-tenant isolado e desktop-first (com espelho web de leitura e captação auxiliar via mobile/ferramentas externas), mantendo login simples por e-mail/senha e 3 papéis mínimos (evoluindo para SSO/multi-tenant B2C na próxima fase). O cadastro de cliente e veículo entra no MVP com atenção LGPD para áudios incidentais, sem dado sensível intencional nem ERP fiscal. Áudio e catálogos curados são críticos; OBD2 é condicional à Fatia 2; notificações têm fila/fallback; e cobrança opera com fallback manual no Dia 1 até critério de ativação.

## Destino na Ficha
Seção G · [x] atualizada (bloco pronto para colar no Google Docs)

## Fontes
- [ ] Registro da sessão S06 (decisões de stack desktop-first, single-tenant, login e fallback de cobrança)
- [ ] Decisões anteriores S03/S04/S05 (MVP F-01 a F-07, requisitos F-R01–F-R08, LGPD Arts. 7, 12, 15, 16 e 18, Asaas)
- [ ] LGPD / ANPD (Lei nº 13.709/2018) — conferência jurídica de prazos de retenção/anonimização pendente

**Sessões de chat usadas:** S06 · Técnico, dados e integrações (AudioMech)

+++ Pesquisa do Gemini
Consolidação da sessão S06 (AudioMech):
- Superfícies e stack: B2B desktop-first (camada local de hardware/diagnóstico em Rust/Tauri v2 ou C#/.NET com fila offline + espelho web de relatórios) com captação auxiliar via mobile/ferramentas externas; B2C em fase posterior (mobile + espelho web). Backend/API em Python (FastAPI) ou Node/TS + PostgreSQL + object storage (base única curada da 1ª família de motor com flag curado | lacuna no protótipo).
- Login, RBAC e isolamento: MVP single-tenant isolado por instância/oficina; login e-mail e senha simples; papéis mínimos: Dono/Admin, Mecânico de bancada, Consultor/Orçamentista. Evolução B2C: login de instância com SSO e multi-tenant.
- Dados e LGPD: cadastro de cliente/contato (quando informado), placa, VIN/chassi (opcional), marca/modelo/ano/motorização, DTCs, checklists, propostas e áudios com risco incidental de voz (sem biometria vocal). Sem ERP fiscal/NF-e no MVP.
- Integrações e criticidade: Áudio multimodal (crítica, fila local/offline), Catálogos/base curada (crítica, flag lacuna), OBD2 Bluetooth (alta condicional à Fatia 2, fallback manual/acústico), Notificações (média, fila/exportação manual), Cobrança Asaas (não bloqueante no Dia 1, fallback manual até critério de saída).
+++