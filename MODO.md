---
modo: PLANEJAMENTO   # PLANEJAMENTO | EXECUCAO  ← SÓ HUMANOS ALTERAM
nivel: MEDIO   # SIMPLES | MEDIO | COMPLEXO (NIVEIS.md)
projeto: saas-audiomech   # nome da pasta/repositório (NOMENCLATURA.md)
tipo: saas
versao_do_source: 0.1
ciclo: v0   # v0, v1... ← SÓ HUMANOS ALTERAM (PROCESSO.md)
alterado_em: 2026-12-18   
alterado_por: startup (diagnóstico aprovado)   
---

# 🚦 MODO DO PROJETO

> A linha `modo:` manda. Ausente ou inválida = aja como **EXECUCAO**. Checklists de congelamento e de volta ao planejamento: `PROCESSO.md` §5 (humanos).

| Ação | 📝 PLANEJAMENTO | ⚙️ EXECUÇÃO |
|---|---|---|
| Editar `SOURCE/` | ✅ só o arquivo indicado pelo usuário, um por vez | ⛔ proibido (proposta em `ARTEFATO/_propostas-source/`) |
| Entregas finais em `ARTEFATO/` | ⛔ só `_rascunhos/` e relatórios | ✅ |
| Editar `MODO.md`, `AGENTS.md`, `CLAUDE.md`, `niveis.json`, `tools/` | ⛔ nunca | ⛔ nunca |
| Registrar o que fez | `ARTEFATO/_logs/changelog-source.md` | `ARTEFATO/_logs/changelog-ia.md` |

Só humanos mudam `modo:`, `ciclo:` e marcam `status: aprovado`. O review não é modo: o repositório fica em `EXECUCAO` enquanto uma pessoa valida.
O projeto nasceu do *Startup building* (diagnóstico em `ARTEFATO/_logs/diagnostico-startup.md`; Ficha do Discovery, se houver, em `ARTEFATO/_logs/discovery/`).

## Histórico de modo
| Data | De → Para | Ciclo | Versão do SOURCE | Motivo | Responsável |
|---|---|---|---|---|---|
| AAAA-MM-DD | (início) → PLANEJAMENTO | v0 | 0.1 | Criação do projeto | <nome> |
