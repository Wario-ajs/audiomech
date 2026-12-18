#!/usr/bin/env python3
"""Backlog no repositório (BACKLOG.md). Somente biblioteca padrão.

  python tools/backlog.py nova "título" --epico features --fatia 1 [--prio agora] [--esforco M] [--depende TSK-001] [--refs RF-01]
  python tools/backlog.py proxima          # a próxima tarefa, respeitando dependências
  python tools/backlog.py mover TSK-001 fazendo
  python tools/backlog.py lista
  python tools/backlog.py cobertura        # liga os IDs do SOURCE (Refs) às tarefas na matriz
  python tools/backlog.py fatia 1 --testa "o que a fatia prova" --sinal "o que esperamos ver"

Cada criação e mudança de status fica em ARTEFATO/_logs/backlog-historico.jsonl (datas para o cockpit).
"""
import argparse
import datetime
import json
import os
import re
import subprocess
import sys

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ARQ = os.path.join(RAIZ, "BACKLOG.md")
MATRIZ = os.path.join(RAIZ, "ARTEFATO", "_logs", "matriz-cobertura.md")
CAMPOS = ["id", "epico", "fatia", "prio", "esforco", "status", "depende", "refs", "tarefa"]
EPICOS = ["stack", "features", "interface"]
PRIOS = ["critico", "agora", "depois"]
STATUS = ["a-fazer", "fazendo", "revisao", "feito"]
HIST = os.path.join(RAIZ, "ARTEFATO", "_logs", "backlog-historico.jsonl")
FATIAS = os.path.join(RAIZ, "FATIAS.md")


def historico(item, de, para):
    os.makedirs(os.path.dirname(HIST), exist_ok=True)
    reg = {"t": datetime.datetime.now().isoformat(timespec="seconds"), "id": item["id"], "de": de, "para": para,
           "fatia": item["fatia"], "epico": item["epico"], "prio": item["prio"], "esforco": item["esforco"]}
    with open(HIST, "a", encoding="utf-8", newline="\n") as f:
        f.write(json.dumps(reg, ensure_ascii=False) + "\n")


def ler_fatias():
    if not os.path.exists(FATIAS):
        return {}
    with open(FATIAS, encoding="utf-8") as f:
        linhas = [ln for ln in f.read().split("\n") if re.match(r"^\|\s*\d+\s*\|", ln)]
    out = {}
    for ln in linhas:
        c = [x.strip() for x in ln.strip().strip("|").split("|")]
        out[c[0]] = {"testa": c[1] if len(c) > 1 else "", "sinal": c[2] if len(c) > 2 else ""}
    return out

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")


def ler():
    with open(ARQ, encoding="utf-8") as f:
        linhas = f.read().rstrip("\n").split("\n")
    cab = [ln for ln in linhas if not ln.startswith("| TSK-")]
    itens = [dict(zip(CAMPOS, (c.strip() for c in ln.strip().strip("|").split("|"))))
             for ln in linhas if ln.startswith("| TSK-")]
    return cab, itens


def gravar(cab, itens):
    with open(ARQ, "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(cab + ["| " + " | ".join(i[c] for c in CAMPOS) + " |" for i in itens]) + "\n")


def lista_de(texto):
    return [x for x in re.split(r"[,\s]+", texto) if x and x != "-"]


def linha(i):
    return f"{i['id']} [{i['epico']} · fatia {i['fatia']} · {i['prio']} · {i['status']}] {i['tarefa']}"


def ordenar(itens):
    """Elegíveis (a fazer, não 'depois', dependências feitas): crítico, menor fatia, destrava mais, menor esforço."""
    feitos = {i["id"] for i in itens if i["status"] == "feito"}
    destrava = lambda t: sum(t["id"] in lista_de(o["depende"]) for o in itens if o["status"] != "feito")
    ok = [i for i in itens if i["status"] == "a-fazer" and i["prio"] != "depois"
          and set(lista_de(i["depende"])) <= feitos]
    return sorted(ok, key=lambda i: (i["prio"] != "critico", int(i["fatia"]), -destrava(i), "PMG".index(i["esforco"]), i["id"]))


def cmd_nova(a):
    cab, itens = ler()
    ids = {i["id"] for i in itens}
    faltam = [d for d in lista_de(a.depende) if d not in ids]
    if faltam:
        sys.exit("ERRO: dependência inexistente: " + ", ".join(faltam))
    n = max((int(i["id"][4:]) for i in itens), default=0) + 1
    novo = {"id": f"TSK-{n:03d}", "epico": a.epico, "fatia": str(a.fatia), "prio": a.prio, "esforco": a.esforco,
            "status": "a-fazer", "depende": " ".join(lista_de(a.depende)) or "-", "refs": " ".join(lista_de(a.refs)) or "-",
            "tarefa": a.titulo.replace("|", "/").replace("\n", " ")}
    gravar(cab, itens + [novo])
    historico(novo, None, "a-fazer")
    print("OK:", linha(novo))


def cmd_mover(a):
    cab, itens = ler()
    alvo = next((i for i in itens if i["id"] == a.id), None)
    if not alvo:
        sys.exit(f"ERRO: {a.id} não existe")
    outra = [i["id"] for i in itens if i["status"] == "fazendo" and i is not alvo]
    if a.status == "fazendo" and outra:
        sys.exit(f"ERRO: já há tarefa em andamento ({outra[0]}). Uma por vez.")
    anterior = alvo["status"]
    if anterior == a.status:
        print("Nada mudou:", linha(alvo))
        return
    alvo["status"] = a.status
    gravar(cab, itens)
    historico(alvo, anterior, a.status)
    print("OK:", linha(alvo))


def cmd_fatia(a):
    """Registra o que a fatia testa e o sinal esperado em FATIAS.md (uma linha por fatia)."""
    dados = ler_fatias()
    atual = dados.get(str(a.numero), {"testa": "", "sinal": ""})
    for campo in ("testa", "sinal"):
        valor = getattr(a, campo)
        if valor is not None:
            atual[campo] = valor.replace("|", "/").replace("\n", " ").strip()
    dados[str(a.numero)] = atual
    corpo = ["# Fatias", "", "> O que cada fatia testa da hipótese e o sinal que esperamos ver. Edite com `python tools/backlog.py fatia`.", "",
             "| Fatia | O que testa | Sinal esperado |", "|---|---|---|"]
    corpo += [f"| {k} | {v['testa']} | {v['sinal']} |" for k, v in sorted(dados.items(), key=lambda x: int(x[0]))]
    with open(FATIAS, "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(corpo) + "\n")
    print(f"OK: fatia {a.numero} → testa: {atual['testa'] or '-'} · sinal: {atual['sinal'] or '-'}")


def cmd_proxima(_a):
    _, itens = ler()
    andamento = [i for i in itens if i["status"] in ("fazendo", "revisao")]
    for i in andamento:
        print("Em aberto:", linha(i))
    fila = ordenar(itens)
    if fila:
        print("Próxima:", linha(fila[0]))
    else:
        presas = sum(i["status"] == "a-fazer" and i["prio"] != "depois" for i in itens)
        print(f"Nenhuma tarefa liberada ({presas} esperando dependência).")


def cmd_lista(_a):
    for i in ler()[1]:
        print(linha(i))


def cmd_cobertura(_a):
    subprocess.run([sys.executable, os.path.join(RAIZ, "tools", "cobertura.py"), "matriz"], check=True)
    por_id = {}
    for i in ler()[1]:
        for ref in lista_de(i["refs"]):
            por_id.setdefault(ref, []).append(i["id"])
    with open(MATRIZ, encoding="utf-8") as f:
        linhas = f.read().split("\n")
    for n, ln in enumerate(linhas):
        cel = ln.split("|")
        if len(cel) == 9 and cel[1].strip() in por_id:
            cel[5] = " " + ", ".join(por_id[cel[1].strip()]) + " "
            linhas[n] = "|".join(cel)
    with open(MATRIZ, "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(linhas))
    print(f"OK: {len(por_id)} ID(s) citados no backlog ligados à matriz")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("nova")
    s.add_argument("titulo")
    s.add_argument("--epico", choices=EPICOS, required=True)
    s.add_argument("--fatia", type=int, required=True)
    s.add_argument("--prio", choices=PRIOS, default="agora")
    s.add_argument("--esforco", choices=["P", "M", "G"], default="M")
    s.add_argument("--depende", default="")
    s.add_argument("--refs", default="")
    s = sub.add_parser("mover")
    s.add_argument("id")
    s.add_argument("status", choices=STATUS)
    s = sub.add_parser("fatia")
    s.add_argument("numero", type=int)
    s.add_argument("--testa")
    s.add_argument("--sinal")
    for nome in ("proxima", "lista", "cobertura"):
        sub.add_parser(nome)
    a = ap.parse_args()
    {"nova": cmd_nova, "mover": cmd_mover, "proxima": cmd_proxima, "lista": cmd_lista, "cobertura": cmd_cobertura,
     "fatia": cmd_fatia}[a.cmd](a)


if __name__ == "__main__":
    main()
