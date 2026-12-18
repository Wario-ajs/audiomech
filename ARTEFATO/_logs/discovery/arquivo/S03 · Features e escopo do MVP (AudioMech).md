### S03 · Features e escopo do MVP (AudioMech)
**Título:** [Produto] AudioMech: features e MVP · **Status:** concluída · **Hipótese/projeto:** AudioMech (saas-audiomech) · **Data:** 2026-12-18 · **Destino na Ficha:** Seção D · **Timebox (dias):** 2 · **Labels sugeridas:** Área: Produto e features, Tipo: Estudo, resultado:validada, fonte:gemini, ai-assistida (remover `ai-assistida` após conferência humana)

#### Pergunta
Quais features compõem a hipótese e quais entram no MVP para entregar o primeiro valor ao perfil principal?

#### Hipótese
O MVP precisa de 3 a 7 features para entregar o primeiro valor ao perfil principal (oficinas independentes B2B como centro, com apoio a avaliadores de usados e captura viral B2C).

#### Resultado
* [x] Validada (com ressalva de escopo no teto: 7 features essenciais) - [ ] Invalidada - [ ] Inconclusiva - [ ] Pivô

**Síntese em 3 a 5 linhas (em suas palavras):**
O MVP do AudioMech fica ancorado em oficinas independentes (B2B) com mecânica inspirada em *Car Mechanic Simulator* (sistemas/setores, suspeitas, categoria de ruído, checklists, parts list/diagramas e leitura OBD2 Bluetooth), somada à lógica comercial de proposta por urgência (crítico → leve). Manter `F-06` (OBD2 Bluetooth) e `F-07` (proposta por urgência) como Essenciais atinge o teto de 7 features do template, exigindo fatiamento rigoroso em 3 fatias e validação externa além da oficina familiar.

#### Destino na Ficha
Seção D · [ ] atualizada (bloco pronto em `ficha-audiomech-bloco-s03.md` para colar no Google Docs)

#### Saída entregue

##### Tabela de features (`F-nn` provisórios)

| Código | Feature | Prioridade | Persona |
| ------ | ------ | ------ | ------ |
| F-01 | Entrada multimodal guiada + **campo de Suspeitas** + **categoria do ruído** (motor, freio, correias, câmbio, escapamento, suspensão, rodas, não tenho certeza) | Essencial | B2B (com apoio B2C) |
| F-02 | Catálogo por sistema/setor (estilo *Car Mechanic Simulator*) + **laudo com hipóteses ranqueadas** | Essencial | B2B |
| F-03 | Checklist de confirmação (rotinas de teste por sintoma/sistema) | Essencial | B2B |
| F-04 | Pacote técnico (parts list, OEM/equivalentes, torques, diagramas elétricos e apoio) | Essencial | B2B |
| F-05 | Base curada por família de motor (1 família inicial de alta frota) | Essencial | B2B |
| F-06 | Leitura OBD2 Bluetooth (cruzamento DTC + acústica) | Essencial | B2B |
| F-07 | Lógica comercial / proposta por urgência (crítico → leve + riscos paralelos) | Essencial | B2B |
| F-08 | Central de compras / afiliação de autopeças e distribuidores | Desejável | B2B / B2C |
| F-09 | Exportação de laudo/proposta em PDF ou link compartilhável (sem anúncios) | Desejável | B2B / B2C |
| F-10 | Fluxo viral / triagem expressa B2C (captura para oficina) | Desejável | B2C |
| F-11 | Acessório de hardware (estetoscópio eletrônico Bluetooth/plugável) | Depois | B2B |
| F-12 | Gestão completa de oficina / ERP / emissão fiscal | Depois | B2B |

##### Primeiras fatias (2 a 4)

| Fatia | O que o usuário consegue fazer | O que testa da hipótese | Sinal esperado |
| ------ | ------ | ------ | ------ |
| 1 | Preencher veículo, suspeitas e categoria do ruído + enviar áudio guiado para ver Top 3 hipóteses e checklist por sistema | Se o recorte guiado reduz ambiguidade na triagem de bancada | Mecânico confirma relevância do ranking e usa o checklist |
| 2 | Cruzar leitura OBD2 Bluetooth (quando houver DTC) e abrir pacote técnico (OEM, torque, diagramas/apoio) | Se a combinação acústica + OBD2 + dados técnicos acelera a confirmação | Menor tempo de busca em catálogos/fóruns |
| 3 | Montar proposta por urgência (crítico, moderado, leve) e exportar/compartilhar com o cliente | Se a lógica comercial aumenta ticket/aprovação sem atrito | Aprovação de ≥ 1 item adicional além da queixa inicial |

##### Fora do escopo do MVP (até 5)
1. Hardware proprietário / estetoscópio fabricado por nós no dia 1.
2. ERP financeiro, estoque e emissão fiscal (NF-e/NFS-e).
3. Fine-tuning pesado de áudio antes de validar com 20–30 casos reais.
4. Cobertura irrestrita de toda a frota e todos os diagramas OEM oficiais licenciados no dia 1.
5. Diagnóstico jurídico, laudo pericial ou garantia contratual de peça/serviço.

##### Regras inegociáveis (até 3)
1. Nunca apresentar áudio ou OBD2 como certeza absoluta (sempre triagem + confirmação em bancada).
2. Exigir contexto mínimo do veículo/captura (e manter `F-nn` como código provisório até o SOURCE).
3. Separar claramente **queixa/risco crítico** de **sugestão preventiva** na proposta ao cliente (evitando sensação de "empurroterapia").

##### Itens subestimados para acompanhar nas próximas issues
* **Autenticação e permissões (RBAC):** Dono, mecânico de bancada e consultor/orçamentista.
* **Cobrança e limites:** Controle por oficina/assento ou consumo de análise/OBD2.
* **Notificações:** Alertas de qualidade do áudio, leitura OBD2 concluída e aprovação de orçamento.
* **LGPD e dados de áudio:** Vozes em oficina e placa/chassi exigem base legal, retenção e consentimento.
* **Viés de bancada / áudio:** Validar em ao menos 2–3 oficinas externas além da oficina familiar.
* **Disponibilidade de dados técnicos:** Curadoria ou fontes licenciadas de diagramas/equivalências.

#### Fontes
* [ ] Notebook Discovery — Ficha da Hipótese (Seções A e D, aprendizados S01/S02)
* [ ] Template 3 · Features e escopo do MVP (`v5.7`)
* [ ] Registro da sessão S03 (decisão de manter OBD2 Bluetooth e lógica comercial no MVP)

**Sessões de chat usadas:**
+++ Pesquisa do Gemini
Base consolidada da sessão S03 (AudioMech): manutenção de `F-01` a `F-07` como Essenciais no MVP B2B (incluindo suspeitas, categoria de ruído, catálogo por sistema, OBD2 Bluetooth e proposta por urgência), `F-08` a `F-10` como Desejáveis e `F-11` a `F-12` em Depois; fora do escopo (5), regras inegociáveis (3), itens subestimados (RBAC, cobrança, notificações, LGPD, viés de bancada) e 3 fatias.
+++