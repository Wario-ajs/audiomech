#!/usr/bin/env python3
"""Contexto barato: o agente pergunta à ferramenta em vez de abrir arquivos inteiros (somente biblioteca padrão).

Uso (na raiz do projeto):
  python tools/contexto.py resumo                 # estado do projeto em ~20 linhas (o hook de início de sessão roda este)
  python tools/contexto.py refs RF-04 MEC-02 ...  # só o trecho do SOURCE que define cada ID (linha da tabela ou bloco do título)
  python tools/contexto.py refs SOURCE/x.md#Seção # só uma seção (título) de um arquivo
  python tools/contexto.py mapa                   # só o mapa "leia quando..." do contexto-master
  python tools/contexto.py orcamento              # tokens estimados por arquivo e leitura fixa de cada sessão
  python tools/contexto.py sessao "texto"         # registra a nota de fim de sessão (mantém as 15 últimas)
  python tools/contexto.py guarda                 # (hook PreToolUse do Claude Code) bloqueia edição proibida pelo modo

Tokens estimados = caracteres / 4 (aproximação suficiente para comparar arquivos).
A ferramenta só escreve em ARTEFATO/_logs/ (comando `sessao`).
"""
import datetime
import json
import os
import re
import sys

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ID_RE = r"([A-Z]{2,4})-(\d{2,4})"
TAB_ID = re.compile(r"^\|\s*(?:\*\*)?" + ID_RE + r"(?:\*\*)?\s*\|")
TIT_ID = re.compile(r"^(#{2,4})\s+(?:\*\*)?" + ID_RE + r"\b")
TITULO = re.compile(r"^(#{1,6})\s+(.*)$")
SESSOES = os.path.join("ARTEFATO", "_logs", "sessoes.md")
MAX_SESSOES = 15
# leitura fixa de toda sessão (o que o agente lê antes de trabalhar)
FIXOS = ["AGENTS.md", "MODO.md", "SOURCE/contexto-master.md"]
# arquivos para humanos: o agente não lê sem pedido
HUMANOS = ["README.md", "PROCESSO.md", "NIVEIS.md", "PROMPTS-PLANEJAMENTO.md", "NOMENCLATURA.md", "EQUIPAMENTO.md", "INTEGRACOES.md", "ANTES-DE-COMECAR.md"]
LIMITE_ARQUIVO = 1500   # tokens; acima disso o arquivo provavelmente mistura assuntos
SEMPRE_PROTEGIDOS = ["MODO.md", "AGENTS.md", "CLAUDE.md", "niveis.json", "tools/"]

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")


def p(*partes):
    return os.path.join(RAIZ, *partes)


def ler(caminho):
    with open(caminho, encoding="utf-8") as f:
        return f.read()


def front(texto, chave):
    m = re.search(r"^" + chave + r":\s*([^\s#]+)", texto, re.M)
    return m.group(1).strip() if m else None


def estado():
    t = ler(p("MODO.md")) if os.path.exists(p("MODO.md")) else ""
    return {k: front(t, k) or "-" for k in ("modo", "nivel", "projeto", "ciclo", "versao_do_source")}


def tokens(texto):
    return (len(texto) + 3) // 4


def arquivos_source():
    out = []
    for d, dirs, fs in os.walk(p("SOURCE")):
        dirs.sort()
        for f in sorted(fs):
            out.append(os.path.relpath(os.path.join(d, f), RAIZ).replace(os.sep, "/"))
    return out


# ------------------------------------------------------------------ resumo
def linhas_tabela(caminho):
    if not os.path.exists(caminho):
        return []
    out = []
    for ln in ler(caminho).split("\n"):
        if ln.startswith("|") and not re.match(r"^\|\s*[-:| ]+\|?\s*$", ln):
            out.append([c.strip() for c in ln.strip().strip("|").split("|")])
    return out[1:]  # sem cabeçalho


def cmd_resumo(_a):
    e = estado()
    print(f"📍 {e['projeto']} · modo {e['modo']} · nível {e['nivel']} · ciclo {e['ciclo']} · SOURCE {e['versao_do_source']}")
    regras = {
        "PLANEJAMENTO": "SOURCE editável só no arquivo que o usuário indicar · nada final em ARTEFATO/ · log em changelog-source.md",
        "EXECUCAO": "SOURCE somente leitura (mudança = proposta em ARTEFATO/_propostas-source/) · log em changelog-ia.md",
        "STARTUP": "siga STARTUP.md · nada é criado antes do diagnóstico aprovado",
    }
    print("Regra do modo:", regras.get((e["modo"] or "").upper(), "modo inválido: aja como EXECUCAO"))
    mz = p("ARTEFATO", "_logs", "matriz-cobertura.md")
    linhas = [ln for ln in linhas_tabela(mz) if ln and re.match(ID_RE, ln[0])]
    if linhas:
        sem = sum(1 for ln in linhas if len(ln) > 4 and not ln[4])
        abertas = sum(1 for ln in linhas if len(ln) > 5 and ln[5].lower() not in ("feito", "concluída", "concluida", "ok", "entregue"))
        sem_rev = sum(1 for ln in linhas if len(ln) > 6 and not ln[6])
        print(f"Cobertura: {len(linhas)} IDs · {sem} sem issue · {abertas} não entregues · {sem_rev} sem review")
    pend = [ln for ln in linhas_tabela(p("ARTEFATO", "_logs", "pendencias-startup.md")) if ln and ln[0] and not ln[0].startswith("~~")]
    if pend:
        print(f"Pendências do startup: {len(pend)} (ARTEFATO/_logs/pendencias-startup.md)")
    prop_dir = p("ARTEFATO", "_propostas-source")
    if os.path.isdir(prop_dir):
        props = [f for f in os.listdir(prop_dir) if f.endswith(".md") and f not in ("README.md", "modelo-proposta.md")]
        if props:
            print(f"Propostas de SOURCE abertas: {len(props)} → " + ", ".join(sorted(props)[:5]) + (" ..." if len(props) > 5 else ""))
    if os.path.exists(p("tools", "ciclo.py")):
        import subprocess
        r = subprocess.run([sys.executable, p("tools", "ciclo.py"), "status"], cwd=RAIZ, capture_output=True, text=True, encoding="utf-8")
        for ln in (r.stdout or "").strip().split("\n")[:8]:
            if ln:
                print("Ciclo: " + ln if not ln.startswith("  ") else ln)
    if os.path.exists(p(SESSOES)):
        blocos = re.split(r"\n(?=### )", ler(p(SESSOES)))
        ult = [b for b in blocos if b.startswith("### ")]
        if ult:
            print("Última sessão:")
            for ln in ult[-1].strip().split("\n")[:8]:
                print("  " + ln)
    print("Leia agora só: o mapa do contexto-master (python tools/contexto.py mapa) e os Refs da tarefa (python tools/contexto.py refs ...).")
    return 0


# ------------------------------------------------------------------ refs
def bloco_titulo(linhas, i, nivel):
    fim = len(linhas)
    for j in range(i + 1, len(linhas)):
        m = TITULO.match(linhas[j])
        if m and len(m.group(1)) <= nivel:
            fim = j
            break
    return linhas[i:fim]


def achar_id(ident):
    for rel in arquivos_source():
        if not rel.endswith(".md"):
            continue
        linhas = ler(p(rel)).split("\n")
        cerca = False
        for i, ln in enumerate(linhas):
            if ln.lstrip().startswith("```"):
                cerca = not cerca
                continue
            if cerca:
                continue
            m = TAB_ID.match(ln)
            if m and f"{m.group(1)}-{m.group(2)}" == ident:
                k = i
                while k > 0 and linhas[k - 1].startswith("|"):
                    k -= 1
                cab = linhas[k:k + 2] if k < i - 1 else []
                return rel, i + 1, cab + [ln]
            m = TIT_ID.match(ln)
            if m and f"{m.group(2)}-{m.group(3)}" == ident:
                return rel, i + 1, bloco_titulo(linhas, i, len(m.group(1)))
    return None, None, None


def secao(rel, nome):
    if not os.path.exists(p(rel)):
        return None
    linhas = ler(p(rel)).split("\n")
    for i, ln in enumerate(linhas):
        m = TITULO.match(ln)
        if m and nome.lower() in m.group(2).lower():
            return bloco_titulo(linhas, i, len(m.group(1)))
    return None


def cmd_refs(a):
    if not a:
        print("Use: refs ID [ID...] | refs SOURCE/arquivo.md#Seção")
        return 1
    erro = 0
    for alvo in a:
        if re.fullmatch(ID_RE, alvo):
            rel, n, trecho = achar_id(alvo)
            if not rel:
                print(f"## {alvo}: não encontrado no SOURCE")
                erro = 1
                continue
            print(f"## {alvo} — {rel}:{n}")
            print("\n".join(trecho).rstrip() + "\n")
        elif "#" in alvo:
            rel, nome = alvo.split("#", 1)
            trecho = secao(rel, nome)
            if trecho is None:
                print(f"## {alvo}: seção não encontrada")
                erro = 1
                continue
            print(f"## {alvo}")
            print("\n".join(trecho).rstrip() + "\n")
        elif os.path.exists(p(alvo)):
            txt = ler(p(alvo))
            print(f"## {alvo} ({tokens(txt)} tokens)")
            print(txt.rstrip() + "\n")
        else:
            print(f"## {alvo}: não encontrado")
            erro = 1
    return erro


# ------------------------------------------------------------------ mapa
def cmd_mapa(_a):
    cm = p("SOURCE", "contexto-master.md")
    if not os.path.exists(cm):
        print("SOURCE/contexto-master.md não existe")
        return 1
    linhas = ler(cm).split("\n")
    for i, ln in enumerate(linhas):
        if TITULO.match(ln) and "mapa" in ln.lower():
            print("\n".join(bloco_titulo(linhas, i, len(TITULO.match(ln).group(1)))).rstrip())
            return 0
    print("Mapa não encontrado no contexto-master")
    return 1


# ------------------------------------------------------------------ orçamento
def cmd_orcamento(_a):
    print("| Arquivo | Tokens (≈) | Observação |\n|---|---:|---|")
    fixo = 0
    for rel in FIXOS:
        if os.path.exists(p(rel)):
            t = tokens(ler(p(rel)))
            fixo += t
            print(f"| `{rel}` | {t} | leitura fixa de toda sessão |")
    grandes = 0
    for rel in arquivos_source():
        if rel in FIXOS or not rel.endswith((".md", ".csv", ".json")):
            continue
        t = tokens(ler(p(rel)))
        obs = ""
        if t > LIMITE_ARQUIVO:
            obs = f"⚠️ acima de {LIMITE_ARQUIVO}: divida por assunto ou mova detalhe para referência"
            grandes += 1
        if re.search(r"<[^<>\n]{2,60}>", ler(p(rel))):
            obs = (obs + " · " if obs else "") + "ainda com placeholders"
        print(f"| `{rel}` | {t} | {obs} |")
    for rel in HUMANOS:
        if os.path.exists(p(rel)):
            print(f"| `{rel}` | {tokens(ler(p(rel)))} | para humanos: o agente não lê sem pedido |")
    print(f"\nLeitura fixa por sessão ≈ {fixo} tokens · arquivos grandes no SOURCE: {grandes}")
    return 0


# ------------------------------------------------------------------ sessão
def cmd_sessao(a):
    texto = " ".join(a).strip()
    if not texto:
        print('Use: sessao "feito: ... | próximo: ... | atenção: ..."')
        return 1
    e = estado()
    agora = datetime.datetime.now().strftime("%Y-%m-%d %H:%M")
    itens = [x.strip() for x in texto.split("|") if x.strip()]
    bloco = f"### {agora} · {e['modo']} · {e['ciclo']}\n" + "\n".join(f"- {x}" for x in itens)
    arq = p(SESSOES)
    antigo = ler(arq) if os.path.exists(arq) else "# Sessões (notas de passagem)\n\n> Gerado por `tools/contexto.py sessao`. Mantém as últimas sessões; o resumo do início de sessão mostra a mais recente.\n"
    partes = re.split(r"\n(?=### )", antigo.rstrip())
    cab, blocos = partes[0], [b for b in partes[1:] if b.startswith("### ")]
    blocos = (blocos + [bloco])[-MAX_SESSOES:]
    os.makedirs(os.path.dirname(arq), exist_ok=True)
    with open(arq, "w", encoding="utf-8") as f:
        f.write(cab.rstrip() + "\n\n" + "\n\n".join(blocos) + "\n")
    print(f"OK: sessão registrada em ARTEFATO/_logs/sessoes.md ({len(blocos)} guardadas)")
    return 0


def camada_viva():
    """Caminhos do SOURCE editáveis em EXECUÇÃO (niveis.json → camada_viva). Vazio = SOURCE todo congelado."""
    try:
        with open(p("niveis.json"), encoding="utf-8") as f:
            return json.load(f).get("camada_viva", [])
    except Exception:
        return []


# ------------------------------------------------------------------ guarda (hook)
def cmd_guarda(_a):
    """Lê o JSON do hook PreToolUse (stdin). Sai com 2 (bloqueia) se a edição for proibida."""
    try:
        dados = json.load(sys.stdin)
    except Exception:
        return 0
    ti = dados.get("tool_input") or {}
    alvo = ti.get("file_path") or ti.get("notebook_path") or ti.get("path") or ""
    if not alvo:
        return 0
    try:
        rel = os.path.relpath(os.path.abspath(alvo), RAIZ).replace(os.sep, "/")
    except ValueError:
        return 0
    if rel.startswith(".."):
        return 0
    for prot in SEMPRE_PROTEGIDOS:
        if rel == prot or (prot.endswith("/") and rel.startswith(prot)):
            print(f"BLOQUEADO pelo MODO.md: '{rel}' só é alterado por humanos.", file=sys.stderr)
            return 2
    modo = (estado()["modo"] or "").upper()
    if rel.startswith("SOURCE/") and modo == "EXECUCAO" and any(rel.startswith(v) for v in camada_viva()):
        return 0  # camada viva: editável na execução (registre em changelog-source.md)
    if rel.startswith("SOURCE/") and modo not in ("PLANEJAMENTO",):
        print(f"BLOQUEADO: modo {modo or 'inválido'} — o SOURCE é somente leitura. "
              "Registre a mudança desejada em ARTEFATO/_propostas-source/.", file=sys.stderr)
        return 2
    return 0


def main():
    cmds = {"resumo": cmd_resumo, "refs": cmd_refs, "mapa": cmd_mapa, "orcamento": cmd_orcamento,
            "sessao": cmd_sessao, "guarda": cmd_guarda}
    if len(sys.argv) < 2 or sys.argv[1] not in cmds:
        print(__doc__)
        return 1
    return cmds[sys.argv[1]](sys.argv[2:])


if __name__ == "__main__":
    sys.exit(main())
