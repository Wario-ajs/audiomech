#!/usr/bin/env python3
"""Progressão guiada: diz qual é o próximo passo do projeto. Somente biblioteca padrão, não gasta tokens.

  python tools/jornada.py proximo            # bloco "▶ Próximo passo" (use no fim de toda resposta)
  python tools/jornada.py marcar stack       # registra uma etapa concluída (ver ETAPAS)
  python tools/jornada.py marcar ui-2 --pular "fatia sem tela nova"
  python tools/jornada.py fatia 2            # o P.O. abre o planejamento da fatia 2
  python tools/jornada.py estado             # JSON (usado pelo cockpit)

Etapas: equip-projeto, stack, equip-stack (startup) e, por fatia N: po-N, ux-N, ui-N, equip-N,
design-N (decisão de polimento), gate-N (revisor do planejamento) e qa-N (fim da fatia).
Marcas ficam em ARTEFATO/_logs/jornada.json.
"""
import datetime
import json
import os
import re
import sys

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(RAIZ, "tools"))
ARQ = os.path.join(RAIZ, "ARTEFATO", "_logs", "jornada.json")

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

NOVA = "🔄 Abra uma **sessão nova** para este passo (cache e contexto limpos)."


def ler_json():
    try:
        with open(ARQ, encoding="utf-8") as f:
            d = json.load(f)
        return d if isinstance(d, dict) else {}
    except (OSError, ValueError):
        return {}


def gravar_json(d):
    os.makedirs(os.path.dirname(ARQ), exist_ok=True)
    with open(ARQ, "w", encoding="utf-8", newline="\n") as f:
        json.dump(d, f, ensure_ascii=False, indent=2)


def modo():
    try:
        with open(os.path.join(RAIZ, "MODO.md"), encoding="utf-8") as f:
            m = re.search(r"^modo:\s*([A-Za-zÇç]+)", f.read(), re.M)
        return (m.group(1) if m else "EXECUCAO").upper().replace("Ç", "C")
    except OSError:
        return "EXECUCAO"


def itens():
    try:
        import backlog
        return [i for i in backlog.ler()[1] if i.get("prio") != "depois"]
    except Exception:
        return []


def passo(etapa, titulo, comando, porque, nova=False):
    return {"etapa": etapa, "titulo": titulo, "comando": comando, "porque": porque, "nova_sessao": nova}


def calcular():
    d = ler_json()
    marcas = d.get("marcas", {})
    feito = lambda k: k in marcas
    n = str(d.get("fatia", 1))
    m = modo()
    if m == "STARTUP":
        return passo("startup", "Startup", "/startup", "o projeto ainda não foi criado")
    for k, t, c, pq in (("equip-projeto", "Equipamento do projeto", "/equipar projeto", "ferramentas de gestão e organização do escopo"),
                        ("stack", "Definir a stack", "/stack", "até 3 stacks com prós e contras; você escolhe"),
                        ("equip-stack", "Equipamento da stack", "/equipar stack", "bibliotecas, skills, extensões e ambiente da stack escolhida")):
        if not feito(k):
            return passo(k, t, c, pq)
    da = [i for i in itens() if str(i.get("fatia")) == n]
    abertas = [i for i in da if i.get("status") != "feito"]
    if m == "PLANEJAMENTO":
        ordem = [("po-" + n, "P.O.: planejar a fatia " + n, "/po", "requisitos que precisam estar decididos antes de executar"),
                 ("ux-" + n, "UX: fluxos e protótipo da fatia " + n, "/ux", "telas e caminho do usuário do que a fatia precisa"),
                 ("ui-" + n, "UI: design visual da fatia " + n, "/ui", "referências, 3 opções de tela e protótipo com design"),
                 ("equip-" + n, "Equipamento do planejamento", "/equipar planejamento", "skills de interface e testes para a fatia"),
                 ("design-" + n, "Polimento de design?", "/po design", "decidir se a fatia terá refatoração ou polimento do design"),
                 ("gate-" + n, "Revisão do planejamento", "/revisar-plano", "o revisor confere o planejamento antes de executar")]
        for k, t, c, pq in ordem:
            if not feito(k):
                return passo(k, t, c, pq, nova=k == "po-" + n)
        return passo("modo", "Passar para EXECUÇÃO", "/po execucao",
                     "planejamento da fatia " + n + " revisado; o P.O. pede seu sim/não para trocar o modo")
    # EXECUCAO
    if abertas:
        em = next((i for i in abertas if i.get("status") in ("fazendo", "revisao")), None)
        if em:
            return passo("tarefa", f"Continuar {em['id']}", f"/dev {em['id']}", em.get("tarefa", "")[:60])
        try:
            import backlog
            fila = [i for i in backlog.ordenar(backlog.ler()[1]) if str(i.get("fatia")) == n]
            prox = fila[0] if fila else None
        except Exception:
            prox = None
        alvo = prox or abertas[0]
        return passo("tarefa", f"Próxima tarefa {alvo['id']}", f"/dev {alvo['id']}", alvo.get("tarefa", "")[:60], nova=True)
    if da and not feito("qa-" + n):
        return passo("qa-" + n, "QA da fatia " + n, "/qa", "revisão da fatia inteira antes da sua aprovação", nova=True)
    return passo("replanejar", "Planejar a fatia " + str(int(n) + 1 if n.isdigit() else n), "/po proxima-fatia",
                 "fatia " + n + " concluída; o P.O. volta o modo para PLANEJAMENTO (com seu sim)", nova=True)


def bloco(ps):
    linhas = ["---", f"▶ **Próximo passo:** {ps['titulo']} → `{ps['comando']}`", f"   {ps['porque']}"]
    if ps["nova_sessao"]:
        linhas.append("   " + NOVA)
    return "\n".join(linhas)


def main():
    a = sys.argv[1:]
    cmd = a[0] if a else "proximo"
    if cmd == "proximo":
        print(bloco(calcular()))
    elif cmd == "estado":
        d = ler_json()
        print(json.dumps({"fatia": d.get("fatia", 1), "marcas": d.get("marcas", {}), "modo": modo(), "proximo": calcular()},
                         ensure_ascii=False))
    elif cmd == "marcar" and len(a) >= 2:
        d = ler_json()
        valor = datetime.date.today().isoformat()
        if "--pular" in a:
            i = a.index("--pular")
            valor = "pulado: " + (a[i + 1] if i + 1 < len(a) else "sem motivo")
        d.setdefault("marcas", {})[a[1]] = valor
        gravar_json(d)
        print(f"marcado: {a[1]} ({valor})")
        print(bloco(calcular()))
    elif cmd == "fatia" and len(a) == 2:
        d = ler_json()
        d["fatia"] = int(a[1]) if a[1].isdigit() else a[1]
        gravar_json(d)
        print(f"fatia atual: {a[1]}")
        print(bloco(calcular()))
    else:
        print(__doc__)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
