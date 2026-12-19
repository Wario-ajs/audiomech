---
quando_ler: for declarar uma entrega como concluída
modulo: nucleo   # nucleo | codigo | cowork | multiagente
responsavel: <nome ou time>
modo_de_edicao: IA edita só em PLANEJAMENTO; em EXECUCAO é somente leitura
ultima_revisao: 2026-12-18
---


# ✅ Definição de Pronto

> Pré-preenchido no startup a partir da Ficha. `<...>` e `a confirmar` ficam para o PLANEJAMENTO.

Uma entrega só está **pronta para revisão humana** quando:

- [ ] Atende ao requisito indicado (ID: `RF-xx`)
- [ ] Segue `02-tecnico/convencoes.md`
- [ ] Todos os números/normas têm fonte
- [ ] Possui cabeçalho de rastreabilidade completo
- [ ] Passou pela skill `revisar-entrega`
- [ ] Registrada em `ARTEFATO/_logs/changelog-ia.md`
- [ ] Resultado de triagem traz aviso de confirmação e nenhum dado técnico sem origem

**Métrica do produto:** ≥ 15 oficinas pagantes, retenção ≥ 75% em 60 dias, ≥ 30% de laudos com aprovação adicional. **Quem aprova:** somente o responsável pelo projeto (usuário). A oficina piloto dá retorno, sem travar a entrega.

## Estados de um artefato
| Status | Significado | Quem muda |
|---|---|---|
| `rascunho` | Em construção | Agente |
| `revisado` | Passou pelo checklist | Agente revisor |
| `aprovado` | Validado por pessoa | **Humano** |
