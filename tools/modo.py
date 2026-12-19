#!/usr/bin/env python3
"""Troca o modo do projeto (PLANEJAMENTO <-> EXECUCAO) com registro no histórico do MODO.md.

Só roda com aprovação humana: o P.O. pergunta sim/não e só então chama este script; o cockpit
chama pelo botão (o clique é a aprovação).

  python tools/modo.py                                   # mostra o modo atual
  python tools/modo.py execucao --por "Rafa" --motivo "fatia 1 planejada e revisada"
  python tools/modo.py planejamento --por "Rafa" --motivo "replanejar a fatia 2"
"""
import argparse
import datetime
import os
import re
import sys

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MODO = os.path.join(RAIZ, "MODO.md")
VALIDOS = {"planejamento": "PLANEJAMENTO", "execucao": "EXECUCAO"}

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")


def ler():
    with open(MODO, encoding="utf-8") as f:
        return f.read()


def campo(texto, k):
    m = re.search(r"^" + k + r":\s*([^\s#]+)", texto, re.M)
    return m.group(1) if m else "-"


def atual():
    return campo(ler(), "modo").upper()


def trocar(destino, por, motivo):
    novo = VALIDOS[destino.lower()]
    t = ler()
    antigo = campo(t, "modo").upper()
    if antigo == "STARTUP":
        raise SystemExit("ERRO: o projeto ainda está em STARTUP.")
    if antigo == novo:
        return f"Já está em {novo}."
    hoje = datetime.date.today().isoformat()
    t = re.sub(r"^modo:[^\n#]*", f"modo: {novo}  ", t, count=1, flags=re.M)
    t = re.sub(r"^alterado_em:[^\n]*", f"alterado_em: {hoje}", t, count=1, flags=re.M)
    t = re.sub(r"^alterado_por:[^\n]*", f"alterado_por: {por}", t, count=1, flags=re.M)
    linha = f"| {hoje} | {antigo} → {novo} | {campo(t, 'ciclo')} | {campo(t, 'versao_do_source')} | {motivo} | {por} |"
    t = t.rstrip("\n") + "\n" + linha + "\n"
    with open(MODO, "w", encoding="utf-8", newline="\n") as f:
        f.write(t)
    return f"Modo: {antigo} → {novo} (aprovado por {por})."


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("destino", nargs="?", choices=list(VALIDOS))
    ap.add_argument("--por", default="humano")
    ap.add_argument("--motivo", default="-")
    a = ap.parse_args()
    if not a.destino:
        print(atual())
        return 0
    print(trocar(a.destino, a.por.replace("|", "/"), a.motivo.replace("|", "/")))
    return 0


if __name__ == "__main__":
    sys.exit(main())
