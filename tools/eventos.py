#!/usr/bin/env python3
"""Hook silencioso do Claude Code: grava um evento por linha em ARTEFATO/_logs/eventos.jsonl para o cockpit.

Não imprime nada (o que um hook imprime pode entrar no contexto do agente) e nunca bloqueia: sai sempre com 0.
Não grava texto de prompts nem conteúdo de arquivos: só nomes de ferramentas, skills e subagentes.
"""
import datetime
import json
import os
import sys

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ARQ = os.path.join(RAIZ, "ARTEFATO", "_logs", "eventos.jsonl")
LIMITE_BYTES = 1_000_000
MANTER = 3000


def registrar(d):
    ev = d.get("hook_event_name") or "?"
    e = {"t": datetime.datetime.now().isoformat(timespec="seconds"), "ev": ev, "s": str(d.get("session_id") or "")[:40]}
    if ev in ("SessionStart", "Stop") and d.get("transcript_path"):
        e["tp"] = d["transcript_path"]
    tn = d.get("tool_name")
    ti = d.get("tool_input") or {}
    if tn:
        e["tool"] = tn
    if tn == "Skill":
        e["skill"] = str(ti.get("skill") or ti.get("command") or "?")[:60]
    if tn in ("Agent", "Task"):
        e["agente"] = str(ti.get("subagent_type") or "geral")[:60]
        e["desc"] = str(ti.get("description") or "")[:80]
    if ev == "SubagentStop":
        e["agente"] = str(d.get("agent_type") or "")[:60]
    os.makedirs(os.path.dirname(ARQ), exist_ok=True)
    with open(ARQ, "a", encoding="utf-8") as f:
        f.write(json.dumps(e, ensure_ascii=False) + "\n")
    if os.path.getsize(ARQ) > LIMITE_BYTES:
        with open(ARQ, encoding="utf-8") as f:
            linhas = f.readlines()[-MANTER:]
        with open(ARQ, "w", encoding="utf-8") as f:
            f.writelines(linhas)


def main():
    try:
        registrar(json.load(sys.stdin))
    except Exception:
        pass
    return 0


if __name__ == "__main__":
    sys.exit(main())
