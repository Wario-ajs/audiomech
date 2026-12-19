# Backlog

> Fonte das tarefas. Edite com `python tools/backlog.py`. Épicos: stack, features, interface. Entrega por fatias.

| ID | Épico | Fatia | Prio | Esforço | Status | Depende | Refs | Tarefa |
|---|---|---|---|---|---|---|---|---|
| TSK-001 | stack | 1 | agora | M | a-fazer | - | RF-03 | Definir motor de hipóteses a partir do áudio e provar a captura sem filtro (ADR) |
| TSK-002 | stack | 1 | critico | M | a-fazer | TSK-001 | RNF-01 DAD-01 DAD-02 | Login e isolamento por oficina |
| TSK-003 | features | 1 | agora | M | a-fazer | TSK-001 | RF-01 RF-02 RN-02 DAD-04 DAD-05 | Captura guiada: contexto do veículo, categoria, suspeitas e áudio com validação |
| TSK-004 | features | 1 | critico | M | a-fazer | TSK-003 | RNF-02 | Aviso, consentimento e exclusão do áudio (LGPD) |
| TSK-005 | features | 1 | agora | G | a-fazer | TSK-003 | RF-03 RF-06 RN-01 RN-04 | Top 3 hipóteses por sistema com aviso de triagem e cobertura da família |
| TSK-006 | features | 1 | agora | M | a-fazer | TSK-005 | RF-04 DAD-07 | Checklist de confirmação das hipóteses |
| TSK-007 | stack | 1 | agora | G | a-fazer | - | RF-06 RNF-04 RN-04 | Montar a base curada da 1ª família de motor (hipóteses, fontes e lacunas) |
| TSK-008 | stack | 1 | agora | M | a-fazer | TSK-007 | RF-02 RF-03 | Testar o motor de hipóteses com 20-30 áudios reais e escolher provedor |
| TSK-009 | features | 1 | agora | P | a-fazer | TSK-006 | RF-09 | Registrar o resultado da confirmação em bancada |
| TSK-010 | interface | 1 | agora | M | feito | - | RF-13 | Protótipo visual aprovado e design system (tokens e componentes base) |
| TSK-011 | interface | 1 | agora | M | feito | TSK-010 | RF-13 | Navegação por abas, início e lista de triagens |
| TSK-012 | features | 1 | agora | M | feito | TSK-002 | RF-10 RF-11 | Cadastro de clientes e veículos com histórico |
| TSK-013 | features | 1 | agora | M | a-fazer | TSK-012 | RF-12 RF-13 | Rotinas e testes guiados com progresso |
| TSK-014 | features | 1 | agora | M | a-fazer | TSK-006 | RF-08 RF-14 | Diagnóstico final e aprovação por item |
| TSK-015 | features | 1 | agora | M | a-fazer | TSK-014 | RF-15 | Manutenção, checklist de validação e arquivamento |
| TSK-016 | interface | 1 | agora | M | a-fazer | TSK-015 | - | Polimento do design ao fechar a fatia 1 |
