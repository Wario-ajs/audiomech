#!/usr/bin/env python3
"""Barra de status do Claude Code: tarefa atual, fatia, uso do plano (5h e semana) e custo da sessão.

O Claude Code manda um JSON da sessão pela entrada padrão; a linha impressa aparece no rodapé do terminal
e não entra no contexto do modelo. Lê só o BACKLOG.md (rápido); nunca falha.
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")


USO = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "ARTEFATO", "_logs", "uso-plano.json")


def registrar_uso(dados):
    """Guarda os limites do plano (5h e semanal) e estima quanto da semana este projeto consumiu.

    O Claude Code só manda `rate_limits` em planos Pro/Max/Ultra e depois da 1ª resposta da sessão.
    Estimativa do projeto: soma das altas do % semanal entre duas leituras seguidas da MESMA sessão
    deste projeto (outras sessões em paralelo podem inflar um pouco).
    """
    rl = dados.get("rate_limits") or {}
    if not isinstance(rl, dict) or not rl:
        return None
    try:
        with open(USO, encoding="utf-8") as f:
            u = json.load(f)
    except (OSError, ValueError):
        u = {}
    antes = json.dumps(u, sort_keys=True)
    for janela in ("five_hour", "seven_day"):
        j = rl.get(janela) or {}
        if isinstance(j.get("used_percentage"), (int, float)):
            u[janela] = {"pct": round(float(j["used_percentage"]), 1), "resets_at": j.get("resets_at")}
    sem = rl.get("seven_day") or {}
    pct = sem.get("used_percentage")
    if isinstance(pct, (int, float)):
        proj = u.get("projeto_semana") or {}
        if proj.get("resets_at") != sem.get("resets_at"):
            proj = {"resets_at": sem.get("resets_at"), "pct": 0.0, "sessoes": {}}
        sid = str(dados.get("session_id") or "?")
        ult = proj["sessoes"].get(sid)
        if isinstance(ult, (int, float)) and pct > ult:
            proj["pct"] = round(proj["pct"] + (pct - ult), 2)
        proj["sessoes"][sid] = pct
        proj["sessoes"] = dict(list(proj["sessoes"].items())[-20:])
        u["projeto_semana"] = proj
    if json.dumps(u, sort_keys=True) != antes:
        import datetime
        u["atualizado"] = datetime.datetime.now().isoformat(timespec="seconds")
        try:
            os.makedirs(os.path.dirname(USO), exist_ok=True)
            with open(USO, "w", encoding="utf-8") as f:
                json.dump(u, f, ensure_ascii=False)
        except OSError:
            pass
    return u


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
    try:
        u = registrar_uso(dados)
    except Exception:
        u = None
    if u and u.get("five_hour"):
        partes.append(f"5h {u['five_hour']['pct']:.0f}%")
    if u and u.get("seven_day"):
        partes.append(f"semana {u['seven_day']['pct']:.0f}%")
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
