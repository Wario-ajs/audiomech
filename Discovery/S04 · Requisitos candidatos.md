# S04 · Requisitos candidatos

**Título:** [Produto] AudioMech: requisitos funcionais e não funcionais candidatos do MVP
**Status:** Concluída · **Hipótese/projeto:** AudioMech (saas-audiomech) · **Data:** 2026-12-18
**Destino na Ficha:** Seção E (e linha de Aprendizados) · **Timebox (dias):** 2
**Labels sugeridas:** `Área: Produto e features` · `Área: Técnico e dados` · `Tipo: Síntese` · `resultado:validada` · `fonte:gemini` · `ai-assistida`

## Pergunta
Quais requisitos funcionais e não funcionais o MVP precisa cumprir, com critério de aceite?

## Hipótese
As features Essenciais do MVP (**F-01 a F-07**, fechadas na S03) se traduzem em requisitos funcionais e não funcionais testáveis, ancorando decisões de login simples, LGPD, SLA estratégico e curadoria via stack.

## Requisitos funcionais candidatos (F-01 a F-07)
> Códigos provisórios até o `SOURCE/00-produto/requisitos.md` (`RF-nn`, `RNF-nn`).

| Código | Feature | Requisito candidato (o sistema deve...) | Critério de aceite (Dado / Quando / Então) |
| :--- | :--- | :--- | :--- |
| **F-R01** | F-01 | Exigir contexto mínimo do veículo (marca, modelo, ano, motorização), categoria do ruído e campo de suspeitas antes de iniciar a triagem por áudio guiado. | **Dado** um usuário na tela de captura, **quando** tentar enviar o áudio sem preencher contexto mínimo ou categoria, **então** o sistema bloqueia o envio e destaca os campos obrigatórios. |
| **F-R02** | F-01 | Validar a qualidade mínima da captura de áudio e sinalizar ruído excessivo ou baixa duração antes de gerar o laudo. | **Dado** um áudio enviado fora do padrão mínimo, **quando** o processamento de entrada rodar, **então** o sistema exibe alerta de baixa qualidade e oferece regravação guiada. |
| **F-R03** | F-02 | Organizar o diagnóstico por sistema/setor (estilo *Car Mechanic Simulator*) e exibir um laudo com hipóteses ranqueadas, sem tratá-las como certeza absoluta. | **Dado** uma captura válida processada, **quando** o laudo for exibido, **então** apresenta ranking de hipóteses com aviso explícito de triagem/confirmação em bancada. |
| **F-R04** | F-03 | Gerar um checklist de confirmação específico para o sistema e as hipóteses retornadas. | **Dado** um laudo com hipóteses ranqueadas, **quando** o mecânico abrir a aba de testes, **então** exibe rotinas passo a passo vinculadas às hipóteses do topo. |
| **F-R05** | F-04 | Exibir um pacote técnico por hipótese contendo lista de peças, códigos OEM/equivalentes, torques e diagramas/apoio (ou `a confirmar` quando não houver fonte curada). | **Dado** uma hipótese selecionada no laudo, **quando** o usuário abrir o pacote técnico, **então** mostra os campos disponíveis com indicação de origem/lacuna sem inventar dados. |
| **F-R06** | F-05 | Restringir ou sinalizar claramente o nível de cobertura à família de motor curada no MVP. | **Dado** um veículo fora da família inicial curada, **quando** o usuário iniciar a triagem, **então** o sistema informa a limitação de cobertura e marca a precisão como reduzida/a confirmar. |
| **F-R07** | F-06 | Permitir anexar ou ler códigos DTC via OBD2 Bluetooth e cruzá-los com as hipóteses acústicas (Fatia 2 do MVP). | **Dado** um scanner OBD2 Bluetooth conectado com DTCs ativos, **quando** o cruzamento for executado, **então** o laudo destaca correlações ou divergências em relação ao áudio. |
| **F-R08** | F-07 | Estruturar a proposta comercial separando queixa/risco crítico, moderado, leve e sugestões preventivas/riscos paralelos. | **Dado** um diagnóstico concluído, **quando** o usuário gerar a proposta, **então** os itens aparecem agrupados por urgência com distinção visual entre crítico e preventivo. |

## Requisitos não funcionais candidatos (dia 1)
| Categoria | Requisito candidato (o sistema deve...) | Critério de aceite (Dado / Quando / Então) | Status |
| :--- | :--- | :--- | :--- |
| **Login & RBAC (MVP)** | Iniciar com login simples (ex.: e-mail/senha ou link mágico) e isolamento básico por conta/oficina, sem matriz complexa de permissões no Dia 1. | **Dado** um usuário autenticado no MVP, **quando** acessar seus diagnósticos e propostas, **então** vê apenas os registros da própria conta/oficina e bloqueia acesso direto a IDs de terceiros. | Fechado p/ MVP (refino em S06/G) |
| **LGPD & Retenção** | Exigir aviso de captura/consentimento antes do envio de áudio, aplicar política de retenção/anonimização e suportar exclusão a pedido (Arts. 7º, 8º, 11, 12, 15, 16 e 18 da Lei nº 13.709/2018). Não usar voz para identificação biométrica. | **Dado** um áudio com aviso/consentimento registrado, **quando** expirar o ciclo de retenção definido ou houver pedido de eliminação, **então** o arquivo bruto é removido ou anonimizado conforme política. | Candidato (prazo exato a travar no jurídico/política) |
| **SLA & Limites** | Aplicar limites de uso, tamanho de áudio e latência definidos como estratégia de mercado/planos (conectado à S05/Seção F), com feedback claro de progresso e erro. | **Dado** um envio dentro do limite do plano, **quando** processado na triagem inicial, **então** exibe status contínuo e retorna resposta ou falha acionável dentro do teto definido. | Estratégia de mercado (S05/F) |
| **Curadoria Técnica** | Exibir pacote técnico por hipótese conectado aos bancos/repositórios escolhidos na etapa de arquitetura/stack (S06/G), marcando lacunas explicitamente. | **Dado** uma hipótese sem registro curado no banco conectado, **quando** o pacote técnico for aberto, **então** exibe `a confirmar`/lacuna sem inventar código, torque ou diagrama. | Decisão na stack (S06/G) |
| **Disponibilidade** | Degradar com graciosidade se OBD2 Bluetooth ou fonte técnica falhar. | **Dado** falha na leitura OBD2 ou indisponibilidade de fonte externa, **quando** o usuário prosseguir, **então** o laudo acústico e o checklist continuam utilizáveis com aviso. | Candidato |

## Timebox
Até 2 dia(s). Concluído dentro do prazo.

## Resultado
- [x] Validada   - [ ] Invalidada   - [ ] Inconclusiva   - [ ] Pivô

**Síntese em 3 a 5 linhas (em suas palavras):**
As 7 features Essenciais do MVP (F-01 a F-07) foram traduzidas em 8 requisitos funcionais candidatos (F-R01 a F-R08) e 5 blocos de requisitos não funcionais com critérios de aceite testáveis (Dado/Quando/Então). O MVP começa com login simples e isolamento básico por conta/oficina, sem RBAC complexo no Dia 1. A conformidade de áudio/retenção foi ancorada nos artigos aplicáveis da LGPD, enquanto SLA/limites vão para a estratégia de mercado (S05/F) e a escolha dos bancos/repositórios de curadoria técnica vai para a definição de stack (S06/G).

## Destino na Ficha
Seção E (e linha de Aprendizados) · [x] atualizada

## Fontes
- [x] S03 · Features e escopo do MVP (`F-01` a `F-07`)
- [x] Lei nº 13.709/2018 (LGPD — Arts. 7º, 8º, 11, 12, 15, 16 e 18)
- [ ] Conferência final de prazo de retenção e SLA alvo na S05/S06

**Sessões de chat usadas:** S04 · Requisitos candidatos (AudioMech)