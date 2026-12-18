#!/usr/bin/env python3
"""Insights de produto e fluxo ágil para a aba PRODUTO do cockpit. Somente biblioteca padrão; não chama o modelo.

Fontes: BACKLOG.md, FATIAS.md, ARTEFATO/_logs/backlog-historico.jsonl (datas de cada mudança de status),
SOURCE/00-produto/, matriz de cobertura, pendências, propostas e os tokens do cockpit.
  python tools/produto.py      # imprime o JSON (teste)
"""
import datetime
import json
import math
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import backlog as bk  # noqa: E402
import cockpit  # noqa: E402

MIN_PREVISAO = 10          # tarefas concluídas antes de prever datas
IDADE_MIN_DIAS = 3         # alerta de tarefa parada: o maior entre isto e 2× a mediana do ciclo
JANELA = 200_000
LIMITE_FIXO = 3.0
LIMITE_SUBAGENTES = 20.0


def agora():
    return datetime.datetime.now()


def data(t):
    try:
        return datetime.datetime.fromisoformat(str(t).replace("Z", ""))
    except ValueError:
        return None


def dias(a, b):
    return round((b - a).total_seconds() / 86400, 1)


def percentil(xs, p):
    if not xs:
        return None
    xs = sorted(xs)
    return xs[max(0, math.ceil(p * len(xs)) - 1)]


def historico():
    out = []
    for ln in cockpit.ler(bk.HIST).splitlines():
        try:
            r = json.loads(ln)
            r["dt"] = data(r["t"])
            if r["dt"]:
                out.append(r)
        except (ValueError, KeyError):
            pass
    return sorted(out, key=lambda r: r["dt"])


# ------------------------------------------------------------------ hipótese
def secao(rel, palavras):
    linhas = cockpit.ler(cockpit.p(*rel.split("/"))).splitlines()
    for i, ln in enumerate(linhas):
        if ln.startswith("#") and any(w in ln.lower() for w in palavras):
            out = []
            for x in linhas[i + 1:]:
                if x.startswith("#"):
                    break
                x = re.sub(r"^\s*([-*]|\d+\.)\s+", "", x).strip()
                if not x or x.startswith(">") or "exemplo" in x.lower() or re.fullmatch(r"<[^>]*>", x) or x.startswith("|"):
                    continue
                out.append(x)
            return " ".join(out[:2])[:280]
    return ""


def hipotese():
    v = "SOURCE/00-produto/visao-e-escopo.md"
    return {"hipotese": secao(v, ["hipótese", "hipotese"]), "problema": secao(v, ["problema"]),
            "objetivo": secao(v, ["objetivo"]), "metrica": secao(v, ["métricas de sucesso", "metricas de sucesso"])
            or secao("SOURCE/00-produto/metricas-de-produto.md", ["north star"])}


# ------------------------------------------------------------------ fluxo
def linha_do_tempo(itens, hist):
    por = {i["id"]: {"item": i, "criada": None, "inicio": None, "feito": None, "trans": []} for i in itens}
    for r in hist:
        t = por.get(r["id"])
        if not t:
            continue
        t["trans"].append(r)
        if r["de"] is None:
            t["criada"] = r["dt"]
        if r["para"] == "fazendo" and t["inicio"] is None:
            t["inicio"] = r["dt"]
        if r["para"] == "feito":
            t["feito"] = r["dt"]
        elif r["de"] == "feito":
            t["feito"] = None
    return por


def fatia_atual(itens):
    abertas = sorted({int(i["fatia"]) for i in itens if i["prio"] != "depois" and i["status"] != "feito"})
    return str(abertas[0]) if abertas else None


def fluxo(itens, por, hist):
    ag = agora()
    ciclos = [dias(t["inicio"], t["feito"]) for t in por.values() if t["inicio"] and t["feito"] and t["item"]["status"] == "feito"]
    mediana = percentil(ciclos, 0.5)
    limite = max(IDADE_MIN_DIAS, 2 * mediana) if mediana else IDADE_MIN_DIAS
    idades = []
    for t in por.values():
        st = t["item"]["status"]
        if st in ("fazendo", "revisao"):
            ent = next((r["dt"] for r in reversed(t["trans"]) if r["para"] == "fazendo"), None) or \
                next((r["dt"] for r in reversed(t["trans"]) if r["para"] == st), None)
            if ent:
                idade = dias(ent, ag)
                idades.append({"id": t["item"]["id"], "tarefa": t["item"]["tarefa"], "status": st, "dias": idade, "alerta": idade > limite})
    feitos = [t for t in por.values() if t["feito"] and t["item"]["status"] == "feito"]
    semanas = []
    for k in range(5, -1, -1):
        ini = (ag - datetime.timedelta(days=ag.weekday() + 7 * k)).replace(hour=0, minute=0, second=0, microsecond=0)
        fim = ini + datetime.timedelta(days=7)
        semanas.append({"semana": ini.strftime("%d/%m"), "feitas": sum(ini <= t["feito"] < fim for t in feitos)})
    fa = fatia_atual(itens)
    previsao = {"fatia": fa, "status": "dados insuficientes", "minimo": MIN_PREVISAO, "concluidas": len(feitos)}
    if fa and len(feitos) >= MIN_PREVISAO:
        recentes = [t for t in feitos if t["feito"] >= ag - datetime.timedelta(days=14)]
        if recentes:
            taxa = len(recentes) / 14
        else:
            inicio = min(t["feito"] for t in feitos)
            taxa = len(feitos) / max(1, (ag - inicio).days)
        faltam = sum(1 for i in itens if i["fatia"] == fa and i["prio"] != "depois" and i["status"] != "feito")
        if taxa > 0:
            previsao.update(status="ok", faltam=faltam, por_dia=round(taxa, 2),
                            data=(ag + datetime.timedelta(days=faltam / taxa)).strftime("%d/%m/%Y"))
    status_feito = {i["id"] for i in itens if i["status"] == "feito"}
    bloqueadas = [{"id": i["id"], "tarefa": i["tarefa"], "espera": [d for d in bk.lista_de(i["depende"]) if d not in status_feito]}
                  for i in itens if i["status"] == "a-fazer" and i["prio"] != "depois"
                  and any(d not in status_feito for d in bk.lista_de(i["depende"]))]
    # burnup diário desde o primeiro registro (máx. 30 dias)
    burnup = []
    if hist:
        d0 = max(hist[0]["dt"].date(), ag.date() - datetime.timedelta(days=29))
        for k in range((ag.date() - d0).days + 1):
            dia = d0 + datetime.timedelta(days=k)
            fimdia = datetime.datetime.combine(dia, datetime.time.max)
            escopo = sum(1 for t in por.values() if t["criada"] and t["criada"] <= fimdia and t["item"]["prio"] != "depois")
            feito = sum(1 for t in feitos if t["feito"] <= fimdia and t["item"]["prio"] != "depois")
            burnup.append({"dia": dia.strftime("%d/%m"), "escopo": escopo, "feito": feito})
    return {"ciclo": {"mediana": mediana, "p85": percentil(ciclos, 0.85), "amostras": len(ciclos)}, "limite_idade": limite,
            "idades": idades, "vazao": semanas, "previsao": previsao, "bloqueadas": bloqueadas, "burnup": burnup}


# ------------------------------------------------------------------ escopo
def escopo(itens, por, hist):
    inicio_fatia = {}
    for r in hist:
        if r["para"] == "fazendo":
            inicio_fatia.setdefault(r["fatia"], r["dt"])
    fatias = {}
    for t in por.values():
        f = t["item"]["fatia"]
        d = fatias.setdefault(f, {"fatia": f, "planejadas": 0, "adicionadas": 0, "depois": 0})
        if t["item"]["prio"] == "depois":
            d["depois"] += 1
        elif t["criada"] and f in inicio_fatia and t["criada"] > inicio_fatia[f]:
            d["adicionadas"] += 1
        else:
            d["planejadas"] += 1
    retrabalho = sorted({r["id"] for r in hist if (r["de"] == "revisao" and r["para"] in ("fazendo", "a-fazer")) or
                         (r["de"] == "feito" and r["para"] != "feito")})
    total = len(itens)
    depois = sum(i["prio"] == "depois" for i in itens)
    return {"por_fatia": sorted(fatias.values(), key=lambda x: int(x["fatia"])), "retrabalho": retrabalho,
            "taxa_depois": round(100 * depois / total) if total else 0, "depois": depois, "total": total}


def epicos(itens):
    ent = {e: sum(1 for i in itens if i["epico"] == e and i["status"] == "feito") for e in bk.EPICOS}
    alerta = ""
    if ent["stack"] >= 2 and ent["features"] == 0:
        alerta = "Base técnica avançando sem nenhuma feature entregue: o usuário ainda não vê valor."
    return {"entregues": ent, "alerta": alerta}


def cobertura():
    linhas = cockpit.tabela_md(cockpit.ler(bk.MATRIZ))
    ids = [ln for ln in linhas if ln and re.match(r"^[A-Z]{2,4}-\d{2,4}$", ln[0])]
    com = sum(1 for ln in ids if len(ln) > 4 and ln[4])
    return {"ids": len(ids), "com_tarefa": com, "pct": round(100 * com / len(ids)) if ids else None}


# ------------------------------------------------------------------ custo × valor
def custo_valor(itens, por, hist):
    cu = cockpit.custos(cockpit.eventos(), com_pontos=True)
    pontos = [(data(t), n) for t, n in cu["total"].get("pontos", []) if data(t)]
    intervalos = []
    for t in por.values():
        aberto = None
        for r in t["trans"]:
            if r["para"] == "fazendo" and aberto is None:
                aberto = r["dt"]
            elif r["para"] in ("feito", "a-fazer") and aberto is not None:
                intervalos.append((aberto, r["dt"], t["item"]))
                aberto = None
        if aberto is not None:
            intervalos.append((aberto, agora(), t["item"]))
    por_tarefa, por_fatia, sem = {}, {}, 0
    for ts, n in pontos:
        alvo = next((it for a, b, it in intervalos if a <= ts <= b), None)
        if alvo:
            por_tarefa[alvo["id"]] = por_tarefa.get(alvo["id"], 0) + n
            por_fatia[alvo["fatia"]] = por_fatia.get(alvo["fatia"], 0) + n
        else:
            sem += n
    entregues = [i["id"] for i in itens if i["status"] == "feito" and i["id"] in por_tarefa]
    tk = cu["total"]["tokens"]
    total = sum(tk.values())
    base_cache = tk.get("entrada", 0) + tk.get("cache_escrita", 0) + tk.get("cache_leitura", 0)
    med = cockpit.medicoes()
    fixo = None
    if med:
        try:
            fixo = round(100 * int(med[-1][2]) / JANELA, 2)
        except (ValueError, IndexError):
            pass
    nomes = {i["id"]: i["tarefa"] for i in itens}
    return {
        "por_tarefa": sorted(({"id": k, "tarefa": nomes.get(k, ""), "tokens": v} for k, v in por_tarefa.items()), key=lambda x: -x["tokens"])[:10],
        "por_fatia": [{"fatia": k, "tokens": v} for k, v in sorted(por_fatia.items(), key=lambda x: int(x[0]))],
        "media_por_entrega": round(sum(por_tarefa[i] for i in entregues) / len(entregues)) if entregues else None,
        "sem_tarefa": sem, "total": total,
        "cache_pct": round(100 * tk.get("cache_leitura", 0) / base_cache) if base_cache else None,
        "subagentes_pct": round(100 * cu["total"].get("subagentes", 0) / total, 1) if total else None,
        "limite_subagentes": LIMITE_SUBAGENTES, "fixo_pct": fixo, "limite_fixo": LIMITE_FIXO,
    }


# ------------------------------------------------------------------ prontidão
def prontidao(itens, hip, fatias_info, cob):
    essenciais = [i for i in itens if i["prio"] != "depois"]
    pend = [ln for ln in cockpit.tabela_md(cockpit.ler(cockpit.p("ARTEFATO", "_logs", "pendencias-startup.md"))) if ln and ln[0] and not ln[0].startswith("~~")]
    pasta_prop = cockpit.p("ARTEFATO", "_propostas-source")
    props = [f for f in os.listdir(pasta_prop) if f.endswith(".md") and f not in ("README.md", "modelo-proposta.md")] if os.path.isdir(pasta_prop) else []
    fatias = sorted({i["fatia"] for i in essenciais}, key=int)
    itens_check = [
        ("Hipótese e métrica de sucesso escritas no SOURCE", bool(hip["hipotese"] or hip["objetivo"]) and bool(hip["metrica"])),
        ("Toda fatia diz o que testa", bool(fatias) and all(fatias_info.get(f, {}).get("testa") for f in fatias)),
        ("Fatias essenciais concluídas", bool(essenciais) and all(i["status"] == "feito" for i in essenciais)),
        ("Requisitos do SOURCE com tarefa", cob["pct"] == 100 if cob["pct"] is not None else False),
        ("Pacote de passagem gerado (medir-uso)", os.path.exists(cockpit.p("ARTEFATO", "documentos", "passagem-lancamento.md"))),
        ("Pendências do startup resolvidas", not pend),
        ("Propostas de SOURCE respondidas", not props),
    ]
    feitos = sum(ok for _, ok in itens_check)
    return {"itens": [{"item": n, "ok": ok} for n, ok in itens_check], "feitos": feitos, "total": len(itens_check)}


def produto():
    try:
        _, itens = bk.ler()
    except Exception:
        itens = []
    hist = historico()
    por = linha_do_tempo(itens, hist)
    fatias_info = bk.ler_fatias()
    fa = fatia_atual(itens)
    hip = hipotese()
    cob = cobertura()
    modo =cockpit.ler(cockpit.p("MODO.md"))
    m = re.search(r"^alterado_em:\s*(\S+)", modo, re.M)
    candidatos = [x for x in (data(m.group(1)) if m else None, hist[0]["dt"] if hist else None) if x]
    inicio = min(candidatos) if candidatos else None
    primeira = None
    for f in sorted({i["fatia"] for i in itens if i["prio"] != "depois"}, key=int):
        da = [por[i["id"]] for i in itens if i["fatia"] == f and i["prio"] != "depois"]
        if da and all(t["item"]["status"] == "feito" and t["feito"] for t in da):
            primeira = {"fatia": f, "em": max(t["feito"] for t in da)}
            break
    tempo_valor = {"inicio": inicio.strftime("%d/%m/%Y") if inicio else None,
                   "fatia": primeira["fatia"] if primeira else None,
                   "dias": dias(inicio, primeira["em"]) if inicio and primeira else None,
                   "dias_ate_agora": dias(inicio, agora()) if inicio else None}
    return {"hipotese": hip, "fatia_atual": {"fatia": fa, **fatias_info.get(fa or "", {"testa": "", "sinal": ""})},
            "fatias": [{"fatia": k, **v} for k, v in sorted(fatias_info.items(), key=lambda x: int(x[0]))],
            "tempo_ate_valor": tempo_valor, "fluxo": fluxo(itens, por, hist), "escopo": escopo(itens, por, hist),
            "epicos": epicos(itens), "cobertura": cob, "custo_valor": custo_valor(itens, por, hist),
            "prontidao": prontidao(itens, hip, fatias_info, cob), "registros": len(hist)}


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    print(json.dumps(produto(), ensure_ascii=False, indent=2, default=str))
