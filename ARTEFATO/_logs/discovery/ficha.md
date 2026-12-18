# Ficha da Hipótese · AudioMech

Versão: Final congelada para startup (ai-saas-template) · Data: 2026-12-18 · Dono: a definir no kickoff · Decisor: Usuário (S09)

**Atualizada em:**2026-12-18 · **Última issue:** S09 · Gate e handoff

## Aprendizados (1 linha por issue concluída)

| Issue | Resultado | Aprendizado em 1 frase |
| :---- | :---- | :---- |
| Pré-PDF | Inconclusiva (base inicial) | Áudio de celular tem ruído e compressão que exigem triagem ranqueada \+ contexto mecânico, e a escolha entre B2B (oficinas) e B2C (donos de carro) ainda está aberta. |
| S01 | Parcial / Em validação (viés de oficina familiar) | Validação inicial será feita na oficina do pai (sem entrevistas externas prévias), e o milestone consolida atuação nas 3 frentes com foco de ticket em B2B/avaliadores e B2C como motor viral. |
| S03 | Validada | MVP B2B no teto (7 features) combina diagnóstico guiado por sistema/OBD2 com proposta por urgência para expandir ticket além da queixa inicial. |
| S06 | Validada | MVP desktop-first single-tenant com e-mail/senha, cadastro de cliente/veículo, áudio e catálogos críticos e cobrança com fallback manual destrava o piloto sem bloqueio de integração. |
| S05 | Validada (condicional) | Solução única sob duas engines distintas: B2B (tenant exclusivo, cotas/franquia, hardware e implantação) sustenta margem; B2C (freemium, avulso, afiliados e revenda/leilão) captura escala. |
| S04 | Validada | Requisitos F-R01–F-R08 e RNFs ganham critérios testáveis, ancorando login simples no MVP, LGPD (Arts. 7, 12, 15, 16 e 18), SLA por estratégia de mercado e curadoria na decisão de stack. |
| S07 | Validada | 5 riscos críticos mapeados com plano (áudio, DAP/viés, bases OEM, LGPD/laudo e sync/OBD2); S08 postergada para teste real com build satisfatória. |

| S09 | Validada (Go) | Gate concluído com nível Médio (6 pts); Ficha congelada para o startup (saas-audiomech), com lacunas e S08 transferidas para acompanhamento durante a build. |
| :---- | :---- | :---- |

## A. Identidade (vem do projeto)

> Hipótese no formato: Acreditamos que \[quem\] tem \[problema\] e vai \[comportamento\] se oferecermos \[solução\]. Saberemos que é verdade quando \[métrica, limite e prazo\].

* **Nome provisório:** AudioMech (alternativas sugeridas: MotorVox, MechPulse, SonicCheck, AcousticAuto, DiagAI, SpecSound, EchoTech, Projeto Estetoscópio, Projeto RPM, Cofre Motor)  
* **Nome do repositório (`saas-<slug>`):** saas-audiomech \[proposta\]  
* **Hipótese em 1 frase:** Acreditamos que oficinas mecânicas independentes, compradores/avaliadores de usados e donos de carro enfrentam diagnósticos demorados de ruídos mecânicos e dificuldade para reunir especificações/peças, e vão adotar uma triagem inteligente guiada por áudio se oferecermos hipóteses ranqueadas, checklist prático e referências técnicas (com validação inicial na oficina do pai e foco comercial em B2B e avaliadores, alavancando o B2C para viralização). Saberemos que é verdade quando \[métrica, limite e prazo — a confirmar\].  
* **Objetivo em 1 a 3 frases (o que o produto faz e para que):** Gerar relatórios de triagem de possíveis problemas mecânicos a partir de áudio guiado do funcionamento do motor, ranqueando hipóteses com checklist de confirmação e agregando códigos OEM/equivalentes, torques de aperto e referências técnicas para reduzir tempo de diagnóstico e incerteza no orçamento.  
* **Prazo desejado da primeira entrega:** a confirmar  
* **Milestone de produto:** Atuação final nas 3 frentes (B2B oficinas, compradores/avaliadores de usados e B2C donos de carro), com maior foco de desenvolvimento e ticket em B2B e compradores/avaliadores, usando o B2C como canal de aquisição/impulsionamento viral.

## B. Problema e público (issue 1 e 8\)

* **Problema:** Ruídos intermitentes ou anômalos exigem diagnóstico demorado, consulta dispersa a catálogos/manuais e geram insegurança sobre falsos positivos (ex.: confusão causada por compressão/ruído de microfone de celular) ou orçamentos abusivos.  
* **Persona principal (quem usa) e dor:**  
  * **1\. Oficinas independentes (B2B — foco de ticket e recorrência):** Perdem tempo caçando ruídos intermitentes, diagnosticando carros fora da especialidade e procurando diagramas, torques de aperto e códigos de peças (OEM) no catálogo.  
  * **2\. Compradores e avaliadores de usados (B2B/Profissional — triagem pré-compra):** Precisam de agilidade e confiabilidade na vistoria cautelar e avaliação mecânica para identificar problemas ocultos antes da compra/revenda e calcular custos de reparo.  
  * **3\. Proprietários de carros / entusiastas (B2C — aquisição e efeito viral):** Sofrem com ansiedade ao ouvir ruídos anômalos e receio de orçamentos abusivos na oficina; servem como porta de entrada de grande escala para impulsionar e popularizar o produto.  
* **Observação de validação:** MVP testado diretamente na oficina do pai (viés de proximidade/familiaridade a ser monitorado; entrevistas externas com outras oficinas/compradores continuam recomendadas antes de escalar).  
* **Quem paga (se for outra pessoa):** A definir no Discovery (recorte inicial favorece B2B SaaS por assinatura pela recorrência e menor sensibilidade a erros pontuais).  
* **Como resolvem hoje:** Escuta empírica, tentativa e erro, pesquisa dispersa em fóruns e vídeos no YouTube, consulta manual a catálogos de autopeças e segunda opinião informal.  
* **Jornada até o primeiro valor (4 a 6 etapas):**  
1. Selecionar marca, modelo, ano e motorização do veículo.  
2. Gravar áudio guiado do motor (ex.: 10s em marcha lenta e depois acelerando até 2.500 RPM).  
3. Receber laudo com hipóteses ranqueadas e probabilidades estimadas.  
4. Executar o checklist rápido de confirmação (playbook prático).  
5. Consultar pacote de ação com códigos OEM/equivalentes, torques de aperto e referências técnicas.

## C. Mercado e diferencial (issue 2\)

*   
* 

| Concorrente / alternativa | Público | Preço | Pontos fortes | Pontos fracos | Fonte |
| :---- | :---- | :---- | :---- | :---- | :---- |
| FixioCar | B2C | a confirmar | IA multimodal (som, foto e chat) voltada ao proprietário | Sem integração aprofundada com fluxo de oficina, catálogo técnico e peças | [https\://fixiocar.com/pt](https://fixiocar.com/pt) |
| Naira Autos | B2C | a confirmar | Ferramenta focada em análise de barulho do motor por IA | Triagem isolada sem checklist prático ou catálogo de peças acionável | [https\://www\.naira.autos/ferramentas/analisador-de-barulho-do-motor](https://www.naira.autos/ferramentas/analisador-de-barulho-do-motor) |
| Evo Scanner | B2C / Técnico | a confirmar | Diagnóstico via OBD2 aliado a interpretação com IA | Depende de porta OBD2/hardware plugado; não diagnostica ruídos mecânicos acústicos puros | [https\://www\.evoscanner.com/pt](https://www.evoscanner.com/pt) |
| Soften Sistemas | B2B | a confirmar | ERP consolidado para gestão automotiva, OS, estoque e fiscal | Não realiza triagem técnica nem diagnóstico assistido por inteligência artificial | [https\://www\.softensistemas.com.br/segmentos/sistema-para-automotivo](https://www.softensistemas.com.br/segmentos/sistema-para-automotivo) |
| vhsys | B2B | a confirmar | ERP especializado para oficina com OS, checklist e consulta de placas | Foco estrito em gestão e financeiro, sem análise técnica de áudio ou defeitos | [https\://www\.vhsys.com.br/segmentos/sistema-para-oficina-mecanica/](https://www.vhsys.com.br/segmentos/sistema-para-oficina-mecanica/) |
| EXP Frota / Global Fleet | B2B | a confirmar | Gestão e manutenção robusta para frotistas | Foco em telemetria e controle operacional, sem triagem acústica preditiva de mecânica | [https\://www\.expfrota.com.br/](https://www.expfrota.com.br/) e [https\://www\.globalfleet.com.br/](https://www.globalfleet.com.br/) |

* **Diferencial em 1 frase:** Triagem inteligente por áudio guiado combinada a checklist de confirmação e pacote acionável de peças/especificações (OEM, equivalentes, torque e referências), em vez de um "wrapper" genérico de IA.  
* **O que não vamos copiar:** Promessa de sentença 100% definitiva apenas com áudio de celular sem validação mecânica.

## D. Features e MVP (issue 3\)

*   
* 

| Código | Feature | Prioridade (Essencial, Desejável, Depois) | Persona |
| :---- | :---- | :---- | :---- |
| F-01 | Entrada multimodal guiada \+ campo de Suspeitas \+ categoria do ruído (motor, freio, correias, câmbio, escapamento, suspensão, rodas, não tenho certeza) | Essencial | B2B (com apoio B2C) |
| F-02 | Catálogo por sistema/setor (estilo Car Mechanic Simulator) \+ laudo com hipóteses ranqueadas | Essencial | B2B |
| F-03 | Checklist de confirmação (rotinas de teste por sintoma/sistema) | Essencial | B2B |
| F-04 | Pacote técnico (parts list, OEM/equivalentes, torques, diagramas elétricos e apoio) | Essencial | B2B |
| F-05 | Base curada por família de motor (1 família inicial de alta frota) | Essencial | B2B |
| F-06 | Leitura OBD2 Bluetooth (cruzamento DTC \+ acústica) | Essencial | B2B |
| F-07 | Lógica comercial / proposta por urgência (crítico → leve \+ riscos paralelos) | Essencial | B2B |
| F-08 | Central de compras / afiliação de autopeças e distribuidores | Desejável | B2B / B2C |
| F-09 | Exportação de laudo/proposta em PDF ou link compartilhável (sem anúncios) | Desejável | B2B / B2C |
| F-10 | Fluxo viral / triagem expressa B2C (captura para oficina) | Desejável | B2C |
| F-11 | Acessório de hardware (estetoscópio eletrônico Bluetooth/plugável) | Depois | B2B |
| F-12 | Gestão completa de oficina / ERP / emissão fiscal | Depois | B2B |

* **Dentro do MVP:** 7 features Essenciais (F-01 a F-07), ancoradas em oficinas independentes (B2B) com mecânica inspirada em Car Mechanic Simulator (sistemas/setores, suspeitas, categoria de ruído, checklists, parts list/diagramas, leitura OBD2 Bluetooth) e proposta comercial por urgência (crítico → leve).  
* **Fora do escopo (até 5):** Hardware proprietário no dia 1; ERP financeiro/estoque/NF; fine-tuning pesado de áudio antes de 20–30 casos reais; cobertura irrestrita de frota e diagramas OEM licenciados no dia 1; diagnóstico jurídico/garantia.  
* **Regras inegociáveis (até 3):** Nunca apresentar áudio ou OBD2 como certeza absoluta; exigir contexto mínimo do veículo/captura (e manter códigos F-nn provisórios até o SOURCE); separar queixa/risco crítico de sugestão preventiva na proposta.

### Primeiras fatias (o menor caminho até o valor, 2 a 4\)

| Fatia | O que o usuário consegue fazer | O que testa da hipótese | Sinal esperado |
| :---- | :---- | :---- | :---- |
| 1 | Preencher veículo, suspeitas e categoria do ruído \+ enviar áudio guiado para ver Top 3 hipóteses e checklist por sistema | Se o recorte guiado reduz ambiguidade na triagem de bancada | Mecânico confirma relevância do ranking e usa o checklist |
| 2 | Cruzar leitura OBD2 Bluetooth (quando houver DTC) e abrir pacote técnico (OEM, torque, diagramas/apoio) | Se a combinação acústica \+ OBD2 \+ dados técnicos acelera a confirmação | Menor tempo de busca em catálogos/fóruns |
| 3 | Montar proposta por urgência (crítico, moderado, leve) e exportar/compartilhar com o cliente | Se a lógica comercial aumenta ticket/aprovação sem atrito | Aprovação de ≥ 1 item adicional além da queixa inicial |

## E. Requisitos candidatos (issue 4\)

*   
* 

| Código | Requisito (o sistema deve...) | Critério de aceite (Dado / Quando / Então) | Feature |
| :---- | :---- | :---- | :---- |
| F-R01 | Exigir contexto mínimo do veículo (marca, modelo, ano, motorização), categoria do ruído e campo de suspeitas antes de iniciar a triagem por áudio guiado. | Dado um usuário na tela de captura, quando tentar enviar o áudio sem preencher contexto mínimo ou categoria, então o sistema bloqueia o envio e destaca os campos obrigatórios. | F-01 |
| F-R02 | Validar a qualidade mínima da captura de áudio e sinalizar ruído excessivo ou baixa duração antes de gerar o laudo. | Dado um áudio enviado fora do padrão mínimo, quando o processamento de entrada rodar, então o sistema exibe alerta de baixa qualidade e oferece regravação guiada. | F-01 |
| F-R03 | Organizar o diagnóstico por sistema/setor (estilo Car Mechanic Simulator) e exibir um laudo com hipóteses ranqueadas, sem tratá-las como certeza absoluta. | Dado uma captura válida processada, quando o laudo for exibido, então apresenta ranking de hipóteses com aviso explícito de triagem/confirmação em bancada. | F-02 |
| F-R04 | Gerar um checklist de confirmação específico para o sistema e as hipóteses retornadas. | Dado um laudo com hipóteses ranqueadas, quando o mecânico abrir a aba de testes, então exibe rotinas passo a passo vinculadas às hipóteses do topo. | F-03 |
| F-R05 | Exibir um pacote técnico por hipótese contendo lista de peças, códigos OEM/equivalentes, torques e diagramas/apoio (ou a confirmar quando não houver fonte curada). | Dado uma hipótese selecionada no laudo, quando o usuário abrir o pacote técnico, então mostra os campos disponíveis com indicação de origem/lacuna sem inventar dados. | F-04 |
| F-R06 | Restringir ou sinalizar claramente o nível de cobertura à família de motor curada no MVP. | Dado um veículo fora da família inicial curada, quando o usuário iniciar a triagem, então o sistema informa a limitação de cobertura e marca a precisão como reduzida/a confirmar. | F-05 |
| F-R07 | Permitir anexar ou ler códigos DTC via OBD2 Bluetooth e cruzá-los com as hipóteses acústicas (Fatia 2 do MVP). | Dado um scanner OBD2 Bluetooth conectado com DTCs ativos, quando o cruzamento for executado, então o laudo destaca correlações ou divergências em relação ao áudio. | F-06 |
| F-R08 | Estruturar a proposta comercial separando queixa/risco crítico, moderado, leve e sugestões preventivas/riscos paralelos. | Dado um diagnóstico concluído, quando o usuário gerar a proposta, então os itens aparecem agrupados por urgência com distinção visual entre crítico e preventivo. | F-07 |

**Requisitos não funcionais candidatos (dia 1):**

* **Login & RBAC (MVP):** Iniciar com login simples (ex.: e-mail/senha ou link mágico) e isolamento básico por conta/oficina, sem matriz complexa de permissões no Dia 1\. Critério: bloqueio de acesso a IDs de terceiros. (Fechado para MVP; refino em S06/G.)  
* **LGPD & Retenção:** Exigir aviso de captura/consentimento antes do envio de áudio, aplicar política de retenção/anonimização e suportar exclusão a pedido (Lei nº 13.709/2018 — Arts. 7º, 8º, 11, 12, 15, 16 e 18). Não usar voz para identificação biométrica. Prazo exato a travar no jurídico/política.  
* **SLA & Limites:** Aplicar limites de uso, tamanho de áudio e latência definidos como estratégia de mercado/planos (S05/F), com feedback claro de progresso e erro.  
* **Curadoria Técnica:** Exibir pacote técnico por hipótese conectado aos bancos/repositórios escolhidos na etapa de arquitetura/stack (S06/G), marcando lacunas explicitamente sem inventar dados.  
* **Disponibilidade:** Degradar com graciosidade se OBD2 Bluetooth ou fonte técnica falhar, mantendo laudo acústico e checklist utilizáveis com aviso.

> Rascunho. A versão oficial, com IDs, é escrita no SOURCE.

## F. Negócio e planos (issue 5\)

* **Unidade de cobrança:** Dual por engine — B2B: assinatura por tenant exclusivo (franquia mensal de diagnósticos ou cotas semanais/horas) \+ hardware/implantação/treinamento; B2C: freemium multi-tenant \+ laudo completo avulso \+ afiliados/marketplaces \+ plano revenda/leilão.  
* **Planos (nome, preço estimado, limites):** B2B Box Essencial (R\$ 149/mês, 60 triagens), Oficina Pro (R\$ 299/mês, 180 triagens \+ OBD2/proposta), Avaliador/Multi-Box (R\$ 599/mês, 500 triagens) \+ add-ons de implantação/treinamento/hardware; B2C Freemium (limite simples), Avulso Completo, Afiliados e Plano Revenda/Leilão (a confirmar).  
* **Provedor de cobrança:** Asaas (candidato inicial; alternativas: Stripe, Pagar.me ou 'ainda não cobra' no piloto).  
* **Custo mensal estimado e margem:** \~R\$ 5.300/mês para 100 contas B2B ilustrativas (\~R\$ 53/cliente; margem bruta estimada \~82% antes de impostos, hardware e implantação).  
* **Métrica de sucesso (como saberemos que deu certo):** ≥ 15 oficinas pagantes ativas, retenção ≥ 75% em 60 dias e ≥ 30% de laudos com aprovação adicional (pendente de prazo final na Ficha).

## G. Técnico, dados e integrações (issue 6\)

* **Stack:** Desktop-first B2B (agente/app local em Rust/Tauri v2 ou C\#/.NET para hardware/USB-Serial/OBD2 e fila offline \+ espelho web de leitura/relatórios) com captação auxiliar via mobile/ferramentas externas; API em Python (FastAPI) ou Node/TS; base única no protótipo (PostgreSQL \+ object storage \+ tabela curada da 1ª família de motor com flag curado \| lacuna). B2C (mobile \+ espelho web) fica para fase posterior.  
* **Login:** E-mail e senha simples no MVP; evolução para login de instância com SSO na fase B2C.  
* **Papéis de usuário:** Dono/Admin, Mecânico de bancada e Consultor/Orçamentista.  
* **Multi-empresa (multi-tenant)?** Não no MVP — single-tenant isolado por oficina/instância (evolução para multi-tenant/SSO na fase B2C).  
* **Dados pessoais guardados:** Credenciais/e-mail/papéis dos usuários da instância; dados de cliente/contato (quando informado na OS), placa, VIN/chassi (quando disponível), metadados de veículo, DTCs, checklists, propostas e áudios (com risco incidental de voz, sem biometria vocal).  
* **Dado sensível, financeiro ou fiscal?** Sem dado sensível intencional (política de retenção/anonimização/eliminação LGPD a confirmar); financeiro restrito a cobrança/cotas e orçamentos (sem ERP fiscal/NF-e no MVP).  
* **Integrações (críticas e fallback):** Áudio multimodal (crítica — fila offline/regravação); Catálogos/base curada (crítica — lacuna explícita); OBD2 Bluetooth (alta condicional à Fatia 2 — fallback acústico/manual); Notificações (média — fila/exportação manual); Cobrança/Asaas (não bloqueante no Dia 1 — fallback manual até critério de ativação).

## H. Pontuação e riscos (issues 7 e 9\)

* 

| \# | Pergunta | Resposta | Pontos | Justificativa |
| :---- | :---- | :---- | :---- | :---- |
| C1 | Clientes e receita | B | 1 | Arquitetura dual (B2B franquia/cotas \+ B2C avulso/freemium); cobrança via Asaas com fallback manual no Dia 1\. |
| C2 | Contas e permissões | B | 1 | MVP single-tenant com 3 papéis mínimos (Dono/Admin, Mecânico, Consultor); multi-tenant/SSO na evolução B2C. |
| C3 | Dados | B | 1 | Metadados de veículo, DTCs, checklists e áudios (sem biometria vocal); retenção/LGPD refinadas no projeto. |
| C4 | Integrações | C | 2 | 5 integrações mapeadas (áudio, base curada, OBD2 Bluetooth, notificações e cobrança/fallback) — aciona piso de Médio. |
| C5 | Escopo e equipe | B | 1 | MVP desktop-first com 7 features (F-01–F-07) em 3 fatias. |

* **Total e nível sugerido (0 a 3 Simples, 4 a 7 Médio, 8 a 10 Complexo):** 6 pontos — Médio (faixa 4–7; piso de Médio acionado por C4 \= 2\)  
* **Pisos:** C1 ≥ 1, C3 \= 2 ou C4 \= 2 → no mínimo Médio; três respostas 2 → Complexo  
* **Riscos críticos e plano (ordenados do mais crítico ao menos crítico):**  
  * **1\. Falsos positivos / baixa confiabilidade do áudio** (Produto / Técnico \| Prob: Alta \| Impacto: Alto \| Bloqueia Go: Sim / condição na build): Wizard of Oz com 20–30 áudios reais (marcha lenta \+ 2.500 RPM), validação de qualidade na captura, Top 3 com aviso de triagem e checklist obrigatório.  
  * **2\. Viés de bancada e falta de DAP (disposição a pagar)** (Mercado \| Prob: Alta \| Impacto: Alto \| Bloqueia Go: Condicional — teste real pós-build): Testar em oficinas independentes fora do círculo familiar quando houver build satisfatória (S08 postergada para pós-build).  
  * **3\. Lacuna, custo ou licenciamento de bases OEM/diagramas** (Técnico / Legal \| Prob: Média \| Impacto: Alto \| Bloqueia Go: Sim, antes do Go): Mapear fontes licenciadas/abertas para 1 família de motor, usar flag explícita curado \| lacuna e proibir invenção de torque/código.  
  * **4\. Risco jurídico/reputacional e LGPD (voz incidental, placa/VIN, laudo)** (Legal / LGPD \| Prob: Média \| Impacto: Alto \| Bloqueia Go: Sim, antes do Go): Disclaimer explícito de "triagem, não perícia/garantia", aviso/consentimento de captura, sem biometria vocal, retenção/anonimização (Arts. 7, 12, 15, 16 e 18\) e foco B2B no MVP.  
  * **5\. Fragmentação de superfícies e perda de sync offline / OBD2** (Técnico / Equipe \| Prob: Média \| Impacto: Médio \| Bloqueia Go: Não — refino no PLANEJAMENTO / Fatia 2): Validar protótipo único de fila offline \+ teste de bancada com adaptador OBD2 Bluetooth antes de escalar B2C mobile/SSO; manter fallback manual.  
* **Decisão sobre S08 (Validação externa):** Postergada para pós-build — sem uma build satisfatória em mãos, a validação externa agora seria especulativa. O teste real com usuários/oficinas ocorrerá sobre a primeira build funcional.  
* **Premissas ainda sem prova:** Acurácia em áudios reais de bancada, disposição a pagar fora da oficina familiar, licenciamento de dados técnicos, conversão B2C sem ruído jurídico e estabilidade do fluxo offline/OBD2.  
* **Gancho S06 (C1–C5 e riscos):** single-tenant reduz C2 no MVP, mas cadastro de cliente/veículo, áudio e fallback manual mantêm atenção em C3 (dados) e C4 (integrações). Riscos novos mapeados: fragmentação entre agente desktop e captura auxiliar, e perda de sincronização offline em bancada.

## I. Decisão (issue 9\)

* **Gate (7 critérios):** Avaliado e aprovado para início de projeto (com acompanhamento contínuo das pendências técnicas/comerciais durante o ciclo de desenvolvimento).  
* **Decisão:** Go (Congelada para Startup)  
* **Condições e itens transferidos para o projeto (ai-saas-template):**  
  * Validação externa (S08) em oficinas independentes sobre a primeira build funcional.  
  * Conferência oficial de preços (S02), taxas Asaas (S05) e prazos exatos de retenção LGPD (S06) durante a implementação.  
  * Definição de repositório (saas-audiomech), datas de entrega da Fatia 1 e métrica numérica no kickoff de engenharia.  
* **Quem aprova as entregas do projeto:** Decisor do projeto (a nomear no kickoff).  
* **Decisores e data:** Decisão humana confirmada em 2026-12-18.