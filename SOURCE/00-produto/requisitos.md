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
| RF-02 | Validar qualidade e duração do áudio antes do laudo | Alta | Áudio fora do padrão gera alerta e regravação guiada (origem: F-R02). Padrão **provisório, a validar com áudios reais** (TSK-001/008): 10 a 30 s, WAV ou M4A; rejeita fora da duração, silêncio e volume estourado |
| RF-03 | Organizar o diagnóstico por sistema e exibir hipóteses ranqueadas | Alta | Ranking com aviso explícito de triagem/confirmação em bancada; mostra ordem e justificativa, sem percentual de probabilidade (origem: F-R03) |
| RF-04 | Gerar checklist de confirmação por sistema e hipóteses | Alta | Rotinas passo a passo vinculadas às hipóteses do topo (origem: F-R04) |
| RF-05 | Exibir pacote técnico por hipótese (peças, OEM/equivalentes, torques, diagramas) | Alta | Campos com origem ou lacuna, sem dado inventado (origem: F-R05) |
| RF-06 | Sinalizar a cobertura limitada à família de motor curada | Alta | Veículo fora da família vê o aviso de falta de cobertura, a análise é bloqueada e a triagem não é descontada da franquia (origem: F-R06) |
| RF-07 | Ler ou anexar DTCs via OBD2 Bluetooth e cruzar com as hipóteses (fatia 2) | Alta | Laudo destaca correlações e divergências (origem: F-R07) |
| RF-08 | Montar proposta por urgência (crítico, moderado, leve, preventivo) | Alta | Itens agrupados, com crítico visualmente distinto de preventivo (origem: F-R08) |
| RF-09 | Registrar o resultado da confirmação em bancada (fatia 1) | Alta | Cada hipótese pode ser marcada como confirmada ou descartada, e a causa real pode ser informada quando não estiver entre elas; o registro fica ligado à triagem |
| RF-10 | Cadastrar e listar clientes (PF ou PJ) | Alta | Nome e contato obrigatórios, documento opcional; o cadastro pode ser feito dentro da nova triagem |
| RF-11 | Cadastrar veículos vinculados a um cliente, com histórico | Alta | Marca, modelo, ano, versão/motorização, cor, placa e quilometragem obrigatórios; marca e modelo por seleção (com opção "outro") e prévia isométrica da carroceria (hatch, sedã, SUV ou picape) na cor escolhida; adaptações e outros dados opcionais; triagens arquivadas aparecem no histórico |
| RF-12 | Selecionar rotina de diagnóstico predefinida ou personalizada | Alta | A rotina define os testes da triagem; testes iniciais: áudio/conferência e OBD2 |
| RF-13 | Executar os testes passo a passo, com progresso, e retomar triagens incompletas | Alta | A conclusão só é liberada com todos os passos obrigatórios feitos; o progresso é salvo. Na fatia 1 o passo OBD2 aparece como simulado, é opcional e pode ser pulado |
| RF-14 | Registrar a aprovação do orçamento item a item | Alta | Triagem fica aguardando aprovação; a oficina marca os itens aprovados ou a recusa |
| RF-15 | Conduzir a manutenção aprovada e arquivar a triagem | Alta | Recomendações, peças e diagramas (com lacunas explícitas) e checklist de validação completo antes de arquivar |

## Requisitos não funcionais
| ID | Requisito | Critério |
|---|---|---|
| RNF-01 | Login simples (e-mail/senha) e isolamento por oficina | Acesso a IDs de terceiros é bloqueado |
| RNF-02 | LGPD: aviso/consentimento antes do áudio, retenção/anonimização e exclusão a pedido; sem biometria vocal | Lei 13.709/2018, arts. 7, 8, 11, 12, 15, 16 e 18; o áudio é apagado 90 dias após a gravação (o laudo permanece) ou antes, a pedido |
| RNF-03 | Limites de uso, tamanho de áudio e latência por plano | Progresso e erro com retorno claro; valores a confirmar |
| RNF-04 | Curadoria técnica: pacote ligado a bases definidas, com lacunas explícitas | Nenhum dado técnico sem origem |
| RNF-05 | Degradação graciosa se OBD2 ou fonte técnica falhar | Laudo acústico e checklist seguem utilizáveis, com aviso |

## Primeira família de motor (fatia 1)
- **Fiat Fire 1.0** (RF-06, RNF-04). Carro piloto: Fiat Uno Vivace Celebration 2012 1.0; variante exata do motor a conferir no veículo/documento.
- Cobertura na fatia 1: só o Fiat Uno Vivace 1.0, nos anos que o especialista confirmar (2012 é o piloto). Não há franquia de triagens nesta fatia.
- O relato do especialista vale como fonte identificada das hipóteses e do checklist; torques e códigos sem documento ficam como lacuna.
- Apoio à curadoria: especialista em motores Fiat (pai do responsável pelo projeto). Relato do especialista entra como fonte identificada; fontes técnicas licenciadas (torques, OEM, diagramas): a confirmar.

## Histórias de usuário (opcional)
- a confirmar

## Fora desta versão (backlog)
- Rotina de diagnóstico elaborada por IA a partir de chat ou transcrição de voz das suspeitas.
- Escopo da fatia 1: navegação completa; só o teste de áudio funciona de verdade. OBD2, peças e diagramas ficam simulados.
- Central de compras/afiliação (F-08), PDF/link do laudo (F-09) e triagem expressa B2C (F-10): desejáveis.
- Estetoscópio eletrônico (F-11) e ERP/emissão fiscal (F-12): depois.
