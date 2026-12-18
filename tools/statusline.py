#!/usr/bin/env python3
"""Barra de status do Claude Code: uma linha com tarefa atual, fatia e custo da sessão.

O Claude Code manda um JSON da sessão pela entrada padrão; a linha impressa aparece no rodapé do terminal
e não entra no contexto do modelo. Lê só o BACKLOG.md (rápido); nunca falha.
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")


def linha(dados):
    partes = []
    modelo = (dados.get("model") or {}).get("display_name")
    if modelo:
        partes.append(modelo)
    try:
        import backlog
        itens = backlog.ler()[1]
    except Exception:
        itens = []
    atual = next((i for i in itens if i.get("status") == "fazendo"), None) or next((i for i in itens if i.get("status") == "revisao"), None)
    partes.append(f"▶ {atual['id']} {atual['tarefa'][:32]}" if atual else "▶ sem tarefa")
    validos = [i for i in itens if i.get("prio") != "depois"]
    fatias = sorted({i["fatia"] for i in validos}, key=lambda f: int(f) if f.isdigit() else 999)
    for f in fatias:
        da = [i for i in validos if i["fatia"] == f]
        feitos = sum(i["status"] == "feito" for i in da)
        if feitos < len(da):
            partes.append(f"fatia {f} {feitos}/{len(da)}")
            break
    custo = (dados.get("cost") or {}).get("total_cost_usd")
    if isinstance(custo, (int, float)):
        partes.append(f"US$ {custo:.2f} sessão")
    return " · ".join(partes)


def main():
    try:
        dados = json.load(sys.stdin)
    except Exception:
        dados = {}
    try:
        print(linha(dados if isinstance(dados, dict) else {}))
    except Exception:
        print("cockpit")
    return 0


if __name__ == "__main__":
    sys.exit(main())
