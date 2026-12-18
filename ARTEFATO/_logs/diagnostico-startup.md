# Diagnóstico do startup (aprovado em 2026-12-18)

- Projeto: AudioMech → saas-audiomech
- Tipo: produto SaaS (ai-saas-template)
- Objetivo: gerar relatórios de triagem mecânica a partir de áudio guiado do motor, com hipóteses ranqueadas, checklist de confirmação e referências técnicas.
- Usuários e problema: oficinas independentes (foco), compradores/avaliadores de usados e, depois, donos de carro; diagnóstico de ruídos demorado e consulta a catálogos dispersa.
- Pontuação: C1=1 C2=1 C3=1 C4=2 C5=1 → total 6
- Regras aplicadas: faixa 4–7; piso de Médio por C4=2
- Nível recomendado: MEDIO (não sobrescrito)
- Arquivos do SOURCE: 27 obrigatórios; opcionais mantidos: metricas-de-produto.md, infra-e-observabilidade.md; removido: escrever-documento.md
- Contexto técnico: desktop (Tauri v2 ou .NET) + espelho web; API FastAPI ou Node/TS; PostgreSQL + object storage; Asaas (candidato, fallback manual); login e-mail e senha.

Fonte: Ficha da Hipótese AudioMech · versão final congelada · decisão Go
Nível pela Ficha: Médio · nível calculado: Médio · divergência: não
Bloqueios resolvidos: "Quem usa e dor (§B vazio)" é falso positivo do parser (conteúdo em lista com subitens) · Liberações explícitas: nenhuma
Pendências da Ficha (a confirmar): 8 itens

## Premissas
1. Riscos de bases OEM e LGPD/laudo (§H "antes do Go") valem como condição antes de qualquer piloto com áudio ou dado real de cliente.
2. OBD2 (F-06) e proposta (F-07) são essenciais no MVP, mas o plano Box Essencial parece não incluí-los; limites por plano a confirmar.
3. MVP isola uma oficina por instância; multi-tenant fica para a fase B2C.

## Pendências (a confirmar)
- Prazo da Fatia 1
- Prazo e valor final da métrica
- Quem aprova as entregas
- Como as hipóteses são geradas a partir do áudio (modelo/provedor)
- Primeira família de motor e fontes licenciadas
- Prazo de retenção LGPD
- Preços de concorrentes e taxas do Asaas
- Validação externa (S08) sobre a primeira build
