---
quando_ler: precisar entender o porquê do projeto e seus limites
modulo: nucleo   # nucleo | codigo | cowork | multiagente
responsavel: <nome ou time>
modo_de_edicao: IA edita só em PLANEJAMENTO; em EXECUCAO é somente leitura
ultima_revisao: 2026-12-18
---


# 🎯 Visão e Escopo

> Pré-preenchido no startup a partir da Ficha. `<...>` e `a confirmar` ficam para o PLANEJAMENTO.

## Hipótese de negócio
Acreditamos que oficinas mecânicas independentes, compradores/avaliadores de usados e donos de carro enfrentam diagnósticos demorados de ruídos mecânicos e dificuldade para reunir especificações/peças, e vão adotar uma triagem guiada por áudio se oferecermos hipóteses ranqueadas, checklist prático e referências técnicas. Saberemos que é verdade quando houver ≥ 15 oficinas pagantes ativas, retenção ≥ 75% em 60 dias e ≥ 30% de laudos com aprovação adicional (prazo a confirmar).

## Problema
Ruídos intermitentes ou anômalos exigem diagnóstico demorado e consulta dispersa a catálogos e manuais, e geram insegurança sobre falsos positivos (ex.: compressão e ruído do microfone do celular) ou orçamentos abusivos. Hoje se resolve com escuta empírica, tentativa e erro, fóruns, vídeos, catálogos manuais e segunda opinião informal.

## Objetivo
Gerar relatórios de triagem a partir de áudio guiado do motor, ranqueando hipóteses com checklist de confirmação e agregando códigos OEM/equivalentes, torques e referências técnicas. Validação inicial na oficina do pai (viés de proximidade a monitorar). Prazo da primeira entrega: a confirmar.

**Diferencial:** triagem por áudio guiado + checklist + pacote acionável de peças e especificações, em vez de um "wrapper" genérico de IA. Alternativas: FixioCar e Naira Autos (B2C, sem checklist/catálogo), Evo Scanner (OBD2, sem ruído acústico), Soften e vhsys (ERP, sem diagnóstico), EXP Frota e Global Fleet (frotas). Não copiar: promessa de sentença definitiva só com áudio de celular.

## Resultado esperado (o que o usuário recebe)
- Top 3 hipóteses ranqueadas por sistema, com aviso de triagem.
- Checklist de confirmação.
- Pacote técnico (com origem ou lacuna em cada campo).
- Proposta por urgência, exportável (exportação é desejável).

## ✅ Dentro do escopo
- F-01 a F-07 (essenciais): captura guiada com suspeitas e categoria do ruído; catálogo por sistema e hipóteses ranqueadas; checklist; pacote técnico; base curada de 1 família de motor; OBD2 Bluetooth; proposta por urgência.
- Fatias: (1) veículo + áudio → Top 3, checklist e proposta por urgência com aprovação; (2) OBD2 + pacote técnico; (3) exportação e compartilhamento da proposta.
- Desejáveis: central de compras/afiliação (F-08), PDF/link do laudo (F-09), triagem expressa B2C (F-10).

## ⛔ Fora do escopo (importante: evita que o agente "ajude demais")
- Hardware proprietário no dia 1 (F-11 fica para depois).
- ERP financeiro, estoque e nota fiscal (F-12).
- Fine-tuning pesado de áudio antes de 20–30 casos reais.
- Cobertura irrestrita de frota e diagramas OEM licenciados no dia 1.
- Diagnóstico jurídico ou de garantia.

## Premissas e restrições
- Sem prova ainda: acurácia em áudios reais, disposição a pagar fora da oficina familiar, licenciamento de dados técnicos, conversão B2C sem ruído jurídico, estabilidade offline/OBD2.
- Antes de qualquer piloto com áudio ou dado real de cliente: resolver bases OEM e LGPD/laudo.

## Métricas de sucesso
| Métrica | Hoje | Meta |
|---|---|---|
| Oficinas pagantes ativas | a confirmar | ≥ 15 |
| Retenção em 60 dias | a confirmar | ≥ 75% |
| Laudos com aprovação adicional | a confirmar | ≥ 30% |
