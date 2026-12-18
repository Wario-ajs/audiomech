# AudioMech: requisitos a melhorar e lacunas (rascunho, 2026-12-18)

## 1. Decisões de produto que mudam o desenho
| # | Lacuna | Por que importa | Sugestão |
|---|---|---|---|
| L1 | Categorias incluem freio, suspensão e rodas, mas a captura é do motor parado (lenta e 2.500 RPM) e a base curada é de uma família de motor | Esses ruídos não aparecem nessa captura | Na fatia 1, só motor e correias; o resto aparece como "sem cobertura" |
| L2 | Veículo fora da família: RF-06 promete "precisão reduzida", mas o ADR-002 proíbe hipótese fora da base | Sem base não há o que ranquear | Bloquear a análise, avisar e não descontar da franquia |
| L3 | A jornada fala em "probabilidades estimadas"; RF-03 só em ranking | LLM não dá probabilidade calibrada | Sem percentual; ordem e justificativa |
| L4 | Não há registro do resultado da confirmação (confirmada, descartada, causa real) | Sem isso não se mede acerto nem o sinal da fatia 1 | Novo requisito na fatia 1 |
| L5 | A métrica "laudos com aprovação adicional" não tem requisito que registre a aprovação | A métrica não pode ser medida | Ampliar o RF-08 |
| L6 | O avaliador de usados tem plano e persona, mas o tenant é "oficina" e não há papel dele | Afeta cadastro, papéis e proposta | Fora do MVP, ou tratado como oficina de um usuário |
| L7 | OBD2 e proposta são essenciais no MVP, mas só o Oficina Pro os cita | Define bloqueio por plano | a decidir |

## 2. Requisitos a melhorar
| ID | O que falta |
|---|---|
| RF-01 | Lista de categorias no SOURCE; dizer se "suspeitas" é obrigatório (RN-02 não o exige) |
| RF-02 | Critérios mensuráveis: duração, formato, taxa de amostragem, volume mínimo, saturação |
| RF-03 | Quantas hipóteses, o que mostrar quando houver menos de 3 ou nenhuma, falha ou demora do LLM |
| RF-05 | Fontes permitidas; torques e diagramas dependem de licença |
| RNF-02 | Prazo de retenção, texto de consentimento (envio a terceiro), uso do áudio para testes, quem consente quando há voz de terceiros |
| RNF-03 | Latência, tamanho do áudio, o que ocorre ao atingir o limite e se regravação conta |

## 3. Requisitos que não existem
- Cadastro da oficina, convite de usuários e recuperação de senha.
- Assinatura, trial e controle da franquia de triagens.
- Fila offline e reenvio (citados só na arquitetura).
- Histórico de triagens por veículo.
- Manutenção da base curada: quem cadastra, revisa e versiona.
- Exclusão e exportação de dados do titular.

## 4. Lacunas técnicas
- Modelo de dados: faltam família de motor, hipótese da base, fonte técnica, consentimento, assinatura e uso; relacionamentos "a confirmar".
- Contratos de API: só o modelo, sem endpoint real.
- Matriz de permissões: vazia.
- Convenções, testes e infraestrutura: só o modelo.
- Glossário e métricas ainda têm exemplos de nota fiscal do template.

## 5. Planejamento
- O backlog não tem tarefa para a base curada (o Top 3, TSK-005, depende dela) nem para o teste com 20-30 áudios.
- Só a fatia 1 tem tarefas e sinal esperado.
- Sem prazo da fatia 1, sem prazo da métrica e sem aprovador nomeado.

## Ordem sugerida
1. Decidir L1 a L4.
2. requisitos.md
3. regras-de-negocio.md (ranqueamento, franquia)
4. modelo-de-dados.md
5. seguranca-e-lgpd.md
