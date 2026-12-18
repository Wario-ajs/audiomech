# Resumo da Ficha — ficha.md
Tipo: Ficha da Hipótese (Discovery SaaS (doc 20)) · status: Final congelada para startup (ai-saas-template) · congelada: sim · decisão: go
Seções lidas: _ (sem seção), A Identidade, B Problema e público, C Mercado e diferencial, D Features e MVP, E Requisitos candidatos, F Negócio e planos, G Técnico, dados e integrações, H Pontuação e riscos, I Decisão

RESPOSTAS DO STARTUP (Ficha → formulário):
- B1 Nome provisório: AudioMech (alternativas sugeridas: MotorVox, MechPulse, SonicCheck, AcousticAuto, DiagAI, SpecSound, EchoTech, Projeto Estetoscópio, Projeto RPM, Cofre Motor)  [ok §A]
- NOME Nome do repositório: saas-audiomech \[proposta\]  [ok §A]
- B2 Objetivo: Gerar relatórios de triagem de possíveis problemas mecânicos a partir de áudio guiado do funcionamento do motor, ranqueando hipóteses com checklist de confirmaç  [ok §A]
- B3 Quem usa e dor: —  [vazio §B]
- B3b Problema: Ruídos intermitentes ou anômalos exigem diagnóstico demorado, consulta dispersa a catálogos/manuais e geram insegurança sobre falsos positivos (ex.: confusão ca  [ok §B]
- B4 Prazo da primeira entrega: —  [vazio §A]
- D1 Stack: Desktop-first B2B (agente/app local em Rust/Tauri v2 ou C\#/.NET para hardware/USB-Serial/OBD2 e fila offline \+ espelho web de leitura/relatórios) com captação  [ok §G]
- D2 Cobrança: Asaas (candidato inicial; alternativas: Stripe, Pagar.me ou 'ainda não cobra' no piloto).  [ok §F]
- D3 Login: E-mail e senha simples no MVP; evolução para login de instância com SSO na fase B2C.  [ok §G]
- R2-fora Fora do escopo: Hardware proprietário no dia 1; ERP financeiro/estoque/NF; fine-tuning pesado de áudio antes de 20–30 casos reais; cobertura irrestrita de frota e diagramas OEM  [ok §D]
- R2-regras Regras inegociáveis: Nunca apresentar áudio ou OBD2 como certeza absoluta; exigir contexto mínimo do veículo/captura (e manter códigos F-nn provisórios até o SOURCE); separar queixa  [ok §D]
- R2-metrica Métrica de sucesso: ≥ 15 oficinas pagantes ativas, retenção ≥ 75% em 60 dias e ≥ 30% de laudos com aprovação adicional (pendente de prazo final na Ficha).  [ok §F]
- R2-aprova Quem aprova as entregas: Decisor do projeto (a nomear no kickoff).  [ok §I]
- R2-planos Planos e preços: B2B Box Essencial (R\$ 149/mês, 60 triagens), Oficina Pro (R\$ 299/mês, 180 triagens \+ OBD2/proposta), Avaliador/Multi-Box (R\$ 599/mês, 500 triagens) \+ add-o  [ok §F]
- R2-papeis Papéis de usuário: Dono/Admin, Mecânico de bancada e Consultor/Orçamentista.  [ok §G]
- R2-dados Dados pessoais: Credenciais/e-mail/papéis dos usuários da instância; dados de cliente/contato (quando informado na OS), placa, VIN/chassi (quando disponível), metadados de veíc  [ok §G]
- C1..C5: 1,1,1,2,1 → nível pela Ficha: MEDIO

BLOQUEIOS (1) — perguntar ANTES de começar:
- Quem usa e dor (§B vazio)

PENDÊNCIAS (1) — viram 'a confirmar':
- Prazo da primeira entrega (§A vazio)

Campos ❔ ou vazios por seção (ficam para o PLANEJAMENTO): A=1, B=2, H=1, I=1

MAPA Ficha → SOURCE (pré-preenchimento):
- A, B → `contexto-master.md` (produto, clientes), `00-produto/visao-e-escopo.md`
- B (personas, jornada) → `00-produto/personas-e-jornadas.md`
- C (mercado) → `00-produto/visao-e-escopo.md` (contexto e diferencial)
- D (features, MVP, fora, regras) → `00-produto/visao-e-escopo.md`, `contexto-master.md` §3
- E (requisitos candidatos) → `00-produto/requisitos.md` (cada `F-Rnn` vira `RF-nn`/`RNF-nn` novo, citando a origem)
- F (planos, cobrança, métrica) → `00-produto/planos-e-precos.md`, `02-tecnico/cobranca-e-assinaturas.md`, `00-produto/metricas-de-produto.md`
- G (stack, login, papéis, dados, integrações) → `02-tecnico/stack.md`, `autenticacao-e-permissoes.md`, `04-qualidade/seguranca-e-lgpd.md`, `02-tecnico/arquitetura.md`
- H (riscos, premissas) → `07-operacao/roadmap-e-releases.md` (riscos) e pendências
- I (decisão, condições) → `ARTEFATO/_logs/pendencias-startup.md` (condições do Go)

FICHA_OK=nao
