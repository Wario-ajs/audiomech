---
quando_ler: for construir, alterar ou validar uma funcionalidade
modulo: nucleo   # nucleo | codigo | cowork | multiagente
responsavel: <nome ou time>
modo_de_edicao: IA edita só em PLANEJAMENTO; em EXECUCAO é somente leitura
ultima_revisao: 2026-12-18
---


# 📋 Requisitos (PRD enxuto)

> Pré-preenchido no startup a partir da Ficha. `<...>` e `a confirmar` ficam para o PLANEJAMENTO.

## Requisitos funcionais
| ID | Requisito | Prioridade | Critério de aceite |
|---|---|---|---|
| RF-01 | Exigir marca, modelo, ano, motorização, categoria do ruído e campo de suspeitas antes da triagem | Alta | Sem o contexto mínimo, o envio é bloqueado e os campos são destacados. Categorias: motor, freio, correias, câmbio, escapamento, suspensão, rodas, não tenho certeza. Na fatia 1 só motor e correias são analisados; as demais aparecem como "sem cobertura" (origem: F-R01) |
| RF-02 | Validar qualidade e duração do áudio antes do laudo | Alta | Áudio fora do padrão gera alerta e regravação guiada (origem: F-R02) |
| RF-03 | Organizar o diagnóstico por sistema e exibir hipóteses ranqueadas | Alta | Ranking com aviso explícito de triagem/confirmação em bancada; mostra ordem e justificativa, sem percentual de probabilidade (origem: F-R03) |
| RF-04 | Gerar checklist de confirmação por sistema e hipóteses | Alta | Rotinas passo a passo vinculadas às hipóteses do topo (origem: F-R04) |
| RF-05 | Exibir pacote técnico por hipótese (peças, OEM/equivalentes, torques, diagramas) | Alta | Campos com origem ou lacuna, sem dado inventado (origem: F-R05) |
| RF-06 | Sinalizar a cobertura limitada à família de motor curada | Alta | Veículo fora da família vê o aviso de falta de cobertura, a análise é bloqueada e a triagem não é descontada da franquia (origem: F-R06) |
| RF-07 | Ler ou anexar DTCs via OBD2 Bluetooth e cruzar com as hipóteses (fatia 2) | Alta | Laudo destaca correlações e divergências (origem: F-R07) |
| RF-08 | Montar proposta por urgência (crítico, moderado, leve, preventivo) | Alta | Itens agrupados, com crítico visualmente distinto de preventivo (origem: F-R08) |
| RF-09 | Registrar o resultado da confirmação em bancada (fatia 1) | Alta | Cada hipótese pode ser marcada como confirmada ou descartada, e a causa real pode ser informada quando não estiver entre elas; o registro fica ligado à triagem |

## Requisitos não funcionais
| ID | Requisito | Critério |
|---|---|---|
| RNF-01 | Login simples (e-mail/senha) e isolamento por oficina | Acesso a IDs de terceiros é bloqueado |
| RNF-02 | LGPD: aviso/consentimento antes do áudio, retenção/anonimização e exclusão a pedido; sem biometria vocal | Lei 13.709/2018, arts. 7, 8, 11, 12, 15, 16 e 18; prazo a confirmar |
| RNF-03 | Limites de uso, tamanho de áudio e latência por plano | Progresso e erro com retorno claro; valores a confirmar |
| RNF-04 | Curadoria técnica: pacote ligado a bases definidas, com lacunas explícitas | Nenhum dado técnico sem origem |
| RNF-05 | Degradação graciosa se OBD2 ou fonte técnica falhar | Laudo acústico e checklist seguem utilizáveis, com aviso |

## Histórias de usuário (opcional)
- a confirmar

## Fora desta versão (backlog)
- Central de compras/afiliação (F-08), PDF/link do laudo (F-09) e triagem expressa B2C (F-10): desejáveis.
- Estetoscópio eletrônico (F-11) e ERP/emissão fiscal (F-12): depois.
