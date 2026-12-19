#!/usr/bin/env python3
"""Instala itens do catálogo e mede o custo fixo. Somente biblioteca padrão.

  python tools/equipar.py selecionar C1,C2,C3,C4,C5 [--sem-banco] [--sem-tela] [--api]
  python tools/equipar.py adicionar publicar medir-uso
  python tools/equipar.py remover api
  python tools/equipar.py orcamento
  python tools/equipar.py medir <etiqueta> [tokens do /context]
"""
import argparse
import os
import re
import shutil
import sys

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
JANELA = 200_000
# itens que vêm na base: o resto de .claude/skills conta como "do catálogo ou extra"
SEMPRE = ["planejar-fatia", "testar-antes", "depurar", "verificar-pronto"]

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")


def p(*partes):
    return os.path.join(RAIZ, *partes)


def escolher(c, sem_banco=False, sem_tela=False, api=False):
    """c = respostas da pontuação: receita, contas, dados, integrações, escopo."""
    receita, contas, dados, integracoes, _ = c
    skills = list(SEMPRE)
    if not sem_banco:
        skills.append("dados")
    if dados >= 1 or contas >= 1:
        skills.append("seguranca-lgpd")
    if receita >= 1:
        skills.append("cobranca")
    if integracoes >= 1 or api:
        skills.append("api")
    if not sem_tela:
        skills += ["interface", "design-system", "componentes", "acessibilidade", "desempenho-web", "testes-interface"]
    agentes = ["revisor", "revisor-plano", "qa"]
    if dados == 2 or contas == 2 or receita >= 1:
        agentes.append("revisor-seguranca")
    return skills, agentes


def instalar(nome):
    if os.path.isdir(p("catalogo", "skills", nome)):
        shutil.copytree(p("catalogo", "skills", nome), p(".claude", "skills", nome), dirs_exist_ok=True)
    elif os.path.isfile(p("catalogo", "agents", nome + ".md")):
        os.makedirs(p(".claude", "agents"), exist_ok=True)
        shutil.copyfile(p("catalogo", "agents", nome + ".md"), p(".claude", "agents", nome + ".md"))
    else:
        sys.exit(f"ERRO: '{nome}' não está no catálogo")
    print("instalado:", nome)


def remover(nome):
    if os.path.isdir(p("catalogo", "skills", nome)):
        shutil.rmtree(p(".claude", "skills", nome), ignore_errors=True)
    elif os.path.isfile(p(".claude", "agents", nome + ".md")):
        os.remove(p(".claude", "agents", nome + ".md"))
    else:
        sys.exit(f"ERRO: '{nome}' não é um item removível")
    print("removido:", nome)


def cabecalho(arquivo):
    """Só nome e descrição ficam no contexto; o corpo entra quando o item é usado."""
    with open(arquivo, encoding="utf-8") as f:
        texto = f.read()
    return "".join(re.findall(r"^(?:name|description):.*$", texto.split("\n---", 1)[0], re.M))


def orcamento():
    chars = 0
    for rel in ("AGENTS.md", "CLAUDE.md"):
        if os.path.exists(p(rel)):
            with open(p(rel), encoding="utf-8") as f:
                chars += len(f.read())
    itens = []
    for pasta, sufixo in (("skills", "SKILL.md"), ("agents", ".md"), ("commands", ".md")):
        for d, _, fs in os.walk(p(".claude", pasta)):
            itens += [os.path.join(d, f) for f in fs if f.endswith(sufixo)]
    chars += sum(len(cabecalho(i)) for i in itens)
    tk = chars // 4
    pct = 100 * tk / JANELA
    print(f"Custo fixo estimado: {tk} tokens = {pct:.1f}% de {JANELA} ({len(itens)} itens)")
    print("Limites: padrão 3% · extras 2% · total 5%. MCPs não entram nesta conta: confira com /context.")
    if pct > 3:
        print("AVISO: acima de 3%. Remova itens sem uso ou aprove como extra.")


def medir(etiqueta, tokens_ctx):
    """Registra o custo fixo estimado (e o número do /context, se informado) em ARTEFATO/_logs/custo.md."""
    import datetime
    arq = p("ARTEFATO", "_logs", "custo.md")
    os.makedirs(os.path.dirname(arq), exist_ok=True)
    if not os.path.exists(arq):
        with open(arq, "w", encoding="utf-8", newline="\n") as f:
            f.write("# Custo de contexto\n\n> Antes e depois de mudar o equipamento ou de uma passada de design. "
                    "Cole aqui o total do `/context`.\n\n| Data | Etiqueta | Fixo estimado (tokens) | /context (tokens) |\n|---|---|---:|---:|\n")
    chars = 0
    for rel in ("AGENTS.md", "CLAUDE.md"):
        if os.path.exists(p(rel)):
            with open(p(rel), encoding="utf-8") as f:
                chars += len(f.read())
    for pasta, sufixo in (("skills", "SKILL.md"), ("agents", ".md"), ("commands", ".md")):
        for d, _, fs in os.walk(p(".claude", pasta)):
            chars += sum(len(cabecalho(os.path.join(d, x))) for x in fs if x.endswith(sufixo))
    with open(arq, "a", encoding="utf-8", newline="\n") as f:
        f.write(f"| {datetime.date.today().isoformat()} | {etiqueta} | {chars // 4} | {tokens_ctx or '-'} |\n")
    print(f"OK: registrado em ARTEFATO/_logs/custo.md (fixo estimado {chars // 4} tokens)")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("selecionar")
    s.add_argument("respostas")
    for flag in ("--sem-banco", "--sem-tela", "--api"):
        s.add_argument(flag, action="store_true")
    for nome in ("adicionar", "remover"):
        sub.add_parser(nome).add_argument("itens", nargs="+")
    sub.add_parser("orcamento")
    s = sub.add_parser("medir")
    s.add_argument("etiqueta")
    s.add_argument("tokens", nargs="?")
    a = ap.parse_args()
    if a.cmd == "selecionar":
        c = [int(x) for x in a.respostas.split(",")]
        if len(c) != 5 or any(x not in (0, 1, 2) for x in c):
            sys.exit("ERRO: informe 5 respostas de 0 a 2, ex.: 1,1,2,0,1")
        skills, agentes = escolher(c, a.sem_banco, a.sem_tela, a.api)
        for nome in skills + agentes:
            instalar(nome)
        orcamento()
    elif a.cmd == "orcamento":
        orcamento()
    elif a.cmd == "medir":
        medir(a.etiqueta, a.tokens)
    else:
        for nome in a.itens:
            (instalar if a.cmd == "adicionar" else remover)(nome)


if __name__ == "__main__":
    main()
