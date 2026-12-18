#!/usr/bin/env python3
"""Cobertura SOURCE -> issues (somente biblioteca padrão; não usa IA nem API de ferramenta).

Todo requisito, regra ou entrega do SOURCE tem um ID estável (ex.: RF-012). Esta ferramenta
confere se cada ID tem pelo menos uma issue, seja na matriz local ou num CSV exportado de
qualquer ferramenta (Linear, Jira, GitHub, planilha).

Uso (na raiz do projeto):
  python tools/cobertura.py ids [--tipo RF] [--json]      # lista os IDs definidos no SOURCE
  python tools/cobertura.py proximo RF                     # próximo número livre de um tipo
  python tools/cobertura.py matriz                         # cria/atualiza ARTEFATO/_logs/matriz-cobertura.md
  python tools/cobertura.py checar                         # confere a matriz (IDs sem issue)
  python tools/cobertura.py checar --csv issues.csv        # confere um CSV exportado da ferramenta
  python tools/cobertura.py checar --ci                    # para o CI: só bloqueia em EXECUCAO

Onde um ID é DEFINIDO: na 1ª célula de uma linha de tabela (`| RF-012 | ... |`) ou num título
(`### RN-03 — Nome`), nos arquivos do SOURCE. Linhas com `<placeholder>` ou "Exemplo" ainda não
contam (são do template). Citações de IDs em outros lugares são só referências.

Quem roda: humanos (ou o agente, a pedido). A ferramenta só escreve em ARTEFATO/_logs/.
"""
import argparse
import csv
import io
import json
import os
import re
import sys

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MATRIZ = os.path.join("ARTEFATO", "_logs", "matriz-cobertura.md")
PLACEHOLDER = re.compile(r"<[^<>\n]{2,60}>")
ID_RE = r"([A-Z]{2,4})-(\d{2,4})"
LINHA_TABELA = re.compile(r"^\|\s*(?:\*\*)?" + ID_RE + r"(?:\*\*)?\s*\|(.*)$")
TITULO = re.compile(r"^#{2,4}\s+(?:\*\*)?" + ID_RE + r"(?:\*\*)?\s*[—–:-]?\s*(.*)$")
SEM_ISSUE_OK = re.compile(r"^\s*n/?a\b", re.I)   # "n/a (motivo)" = sem issue de propósito


# ------------------------------------------------------------------ util
def ler(caminho):
    with open(caminho, encoding="utf-8") as f:
        return f.read()


def gravar(caminho, texto):
    os.makedirs(os.path.dirname(caminho), exist_ok=True)
    with open(caminho, "w", encoding="utf-8") as f:
        f.write(texto.rstrip("\n") + "\n")


def carregar_cfg():
    for p in ("niveis.json", os.path.join("niveis", "niveis.json")):
        c = os.path.join(RAIZ, p)
        if os.path.exists(c):
            with open(c, encoding="utf-8") as f:
                return json.load(f)
    return {}


def tipos(cfg):
    """{'RF': {'nome':..., 'arquivos': [...], 'cobrir': True}, ...}"""
    return cfg.get("ids", {})


def modo_atual():
    m = os.path.join(RAIZ, "MODO.md")
    if not os.path.exists(m):
        return ""
    r = re.search(r"^modo:\s*([A-Za-z]+)", ler(m), re.M)
    return r.group(1).upper() if r else ""


def limpar(texto, n=80):
    t = re.sub(r"\*\*|`", "", texto).strip(" |—–-:")
    t = re.sub(r"\s+", " ", t)
    return (t[: n - 1] + "…") if len(t) > n else t


# ------------------------------------------------------------------ leitura do SOURCE
def varrer_source(cfg):
    """Retorna (definidos, pendentes, duplicados).
    definidos: {ID: {tipo, arquivo, linha, resumo, a_confirmar}}
    pendentes: [(ID, arquivo, linha)] linhas ainda de template (placeholder ou exemplo)
    duplicados: {ID: [arquivo:linha, ...]}
    """
    conhecidos = set(tipos(cfg))
    definidos, pendentes, vistos = {}, [], {}
    base = os.path.join(RAIZ, "SOURCE")
    for d, dirs, fs in os.walk(base):
        dirs.sort()
        for f in sorted(fs):
            if not f.endswith(".md"):
                continue
            caminho = os.path.join(d, f)
            rel = os.path.relpath(caminho, RAIZ).replace(os.sep, "/")
            cerca = False
            for i, ln in enumerate(ler(caminho).split("\n"), 1):
                if ln.lstrip().startswith("```"):
                    cerca = not cerca
                    continue
                if cerca:
                    continue
                m = LINHA_TABELA.match(ln) or TITULO.match(ln)
                if not m:
                    continue
                prefixo, num, resto = m.group(1), m.group(2), m.group(3)
                if conhecidos and prefixo not in conhecidos:
                    continue
                ident = f"{prefixo}-{num}"
                if PLACEHOLDER.search(ln) or "exemplo" in ln.lower():
                    pendentes.append((ident, rel, i))
                    continue
                vistos.setdefault(ident, []).append(f"{rel}:{i}")
                if ident in definidos:
                    continue
                if LINHA_TABELA.match(ln):
                    celulas = [c.strip() for c in resto.split("|") if c.strip()]
                    resumo = " · ".join(celulas[:2])
                else:
                    resumo = resto
                definidos[ident] = {
                    "tipo": prefixo, "arquivo": rel, "linha": i,
                    "resumo": limpar(resumo), "a_confirmar": "a confirmar" in ln.lower(),
                }
    duplicados = {k: v for k, v in vistos.items() if len(v) > 1}
    return definidos, pendentes, duplicados


def ordenar(ids):
    return sorted(ids, key=lambda x: (x.split("-")[0], int(x.split("-")[1])))


# ------------------------------------------------------------------ matriz (markdown)
CAB = "| ID | Tipo | Resumo | Arquivo do SOURCE | Issue(s) | Status | Review |"


def ler_matriz(caminho):
    """{ID: {'issues':..., 'status':..., 'review':...}} a partir das linhas da tabela principal."""
    out = {}
    if not os.path.exists(caminho):
        return out
    for ln in ler(caminho).split("\n"):
        m = re.match(r"^\|\s*" + ID_RE + r"\s*\|", ln)
        if not m:
            continue
        cel = [c.strip() for c in ln.strip().strip("|").split("|")]
        ident = f"{m.group(1)}-{m.group(2)}"
        if len(cel) >= 7:
            out[ident] = {"issues": cel[4], "status": cel[5], "review": cel[6]}
        elif len(cel) >= 3 and ident not in out:   # seção "IDs que saíram do SOURCE"
            out[ident] = {"issues": cel[1], "status": cel[2], "review": ""}
    return out


def cmd_matriz(cfg, a):
    definidos, pendentes, duplicados = varrer_source(cfg)
    caminho = os.path.join(RAIZ, a.saida or MATRIZ)
    antigo = ler_matriz(caminho)
    nomes = {k: v.get("nome", k) for k, v in tipos(cfg).items()}
    linhas = []
    for ident in ordenar(definidos):
        d = definidos[ident]
        ant = antigo.get(ident, {})
        resumo = d["resumo"] + (" ⚠️ a confirmar" if d["a_confirmar"] else "")
        linhas.append(f"| {ident} | {nomes.get(d['tipo'], d['tipo'])} | {resumo} | `{d['arquivo']}` | "
                      f"{ant.get('issues', '')} | {ant.get('status', '') or 'a fazer'} | {ant.get('review', '')} |")
    removidos = [k for k in ordenar(antigo) if k not in definidos]
    com_issue = sum(1 for k in definidos if antigo.get(k, {}).get("issues"))
    texto = f"""# 🧭 Matriz de cobertura — SOURCE → issues

> Gerada por `python tools/cobertura.py matriz`. Rode de novo sempre que o SOURCE mudar: as colunas
> **Issue(s)**, **Status** e **Review** são preservadas; o resto é refeito a partir do SOURCE.
> Sem ferramenta de gestão, esta tabela **é** a lista de tarefas. Com ferramenta, cole aqui a chave da issue
> (ex.: `{cfg.get('chave_exemplo', 'ABC-123')}`). Use `n/a (motivo)` quando um ID não precisar de issue.

**IDs no SOURCE:** {len(definidos)} · **com issue:** {com_issue} · **sem issue:** {len(definidos) - com_issue} · **linhas ainda de template:** {len(pendentes)}

Status sugeridos: `a fazer` · `planejando` · `pronta` · `em execução` · `aguardando review` · `concluída`.
Review: `aprovada` · `ressalvas` · `reprovada`.

{CAB}
|---|---|---|---|---|---|---|
""" + "\n".join(linhas)
    if not linhas:
        texto += "| — | — | Nenhum ID preenchido ainda. Numere os itens do SOURCE (ex.: RF-01) no PLANEJAMENTO. | — | — | — | — |"
    if removidos:
        texto += "\n\n## IDs que saíram do SOURCE (revise as issues ligadas)\n\n| ID | Issue(s) | Status |\n|---|---|---|\n"
        texto += "\n".join(f"| {k} | {antigo[k]['issues']} | {antigo[k]['status']} |" for k in removidos)
    if duplicados:
        texto += "\n\n## ⚠️ IDs duplicados no SOURCE (corrija: IDs são únicos)\n\n"
        texto += "\n".join(f"- {k}: " + ", ".join(v) for k, v in sorted(duplicados.items()))
    if a.simular:
        print(texto)
        return 0
    gravar(caminho, texto)
    print(f"OK: {os.path.relpath(caminho, RAIZ)} — {len(definidos)} ID(s), {com_issue} com issue, "
          f"{len(removidos)} removido(s), {len(duplicados)} duplicado(s)")
    return 0


# ------------------------------------------------------------------ CSV de qualquer ferramenta
CHAVES = ["id", "identifier", "issue key", "key", "chave", "número", "numero", "number", "issue id"]
TITULOS = ["title", "título", "titulo", "summary", "resumo", "name", "nome"]


def ler_csv(caminho, col_chave=None):
    bruto = open(caminho, encoding="utf-8-sig", newline="").read()
    try:
        dialeto = csv.Sniffer().sniff(bruto[:4096], delimiters=",;\t")
    except csv.Error:
        dialeto = csv.excel
    linhas = list(csv.DictReader(io.StringIO(bruto), dialect=dialeto))
    if not linhas:
        return []
    campos = {c.lower().strip(): c for c in linhas[0].keys() if c}
    kc = col_chave or next((campos[c] for c in CHAVES if c in campos), None)
    tc = next((campos[c] for c in TITULOS if c in campos), None)
    out = []
    for n, r in enumerate(linhas, 2):
        chave = (r.get(kc) or "").strip() if kc else f"linha {n}"
        texto = " ".join(str(v) for k, v in r.items() if v and k != kc)
        out.append({"chave": chave or f"linha {n}", "titulo": (r.get(tc) or "").strip() if tc else "", "texto": texto})
    return out


# ------------------------------------------------------------------ checar
def cmd_checar(cfg, a):
    modo = modo_atual()
    definidos, pendentes, duplicados = varrer_source(cfg)
    obrig = {k for k in definidos if tipos(cfg).get(definidos[k]["tipo"], {}).get("cobrir", True)}
    erros, avisos = [], []
    cobertura, sem_id, citados = {}, [], set()

    if a.csv:
        for issue in ler_csv(a.csv, a.coluna_chave):
            achados = {f"{p}-{n}" for p, n in re.findall(ID_RE, issue["texto"])}
            achados = {x for x in achados if x.split("-")[0] in tipos(cfg)} if tipos(cfg) else achados
            achados.discard(issue["chave"])
            citados |= achados
            if not achados:
                sem_id.append(f"{issue['chave']} {issue['titulo']}".strip())
            for x in achados:
                cobertura.setdefault(x, []).append(issue["chave"])
        fonte = f"CSV {os.path.basename(a.csv)}"
    else:
        caminho = os.path.join(RAIZ, a.matriz or MATRIZ)
        if not os.path.exists(caminho):
            msg = f"matriz não encontrada ({os.path.relpath(caminho, RAIZ)}). Rode: python tools/cobertura.py matriz"
            if a.ci:
                print("AVISO:", msg)
                return 0
            print("ERRO:", msg)
            return 1
        for k, v in ler_matriz(caminho).items():
            citados.add(k)
            if v["issues"]:
                cobertura[k] = [v["issues"]]
        fonte = "matriz " + os.path.relpath(caminho, RAIZ)
        novos = [k for k in definidos if k not in citados]
        if novos:
            avisos.append(f"{len(novos)} ID(s) do SOURCE fora da matriz (rode 'matriz'): " + ", ".join(ordenar(novos)[:15]))

    mat = {} if a.csv else ler_matriz(os.path.join(RAIZ, a.matriz or MATRIZ))
    justificados = [k for k in ordenar(obrig) if SEM_ISSUE_OK.match(mat.get(k, {}).get("issues", ""))]
    sem = [k for k in ordenar(obrig) if k not in cobertura and k not in justificados]
    fantasmas = [k for k in ordenar(citados) if k not in definidos]
    reprovados = [k for k, v in mat.items() if v["review"].lower().startswith("reprov")]

    for k, v in sorted(duplicados.items()):
        erros.append(f"ID duplicado no SOURCE: {k} em " + ", ".join(v))
    if sem:
        (erros if (not a.ci or modo == "EXECUCAO") else avisos).append(
            f"{len(sem)} ID(s) sem issue: " + ", ".join(f"{k} ({definidos[k]['arquivo']})" for k in sem))
    if fantasmas:
        avisos.append(f"{len(fantasmas)} ID(s) citados que não existem no SOURCE (removidos ou digitados errado): " + ", ".join(fantasmas))
    if sem_id:
        avisos.append(f"{len(sem_id)} issue(s) sem ID do SOURCE (justifique: origem agente/cliente/review): "
                      + "; ".join(sem_id[:20]) + (" …" if len(sem_id) > 20 else ""))
    if pendentes:
        avisos.append(f"{len(pendentes)} linha(s) com ID ainda de template (placeholder ou exemplo)")
    a_conf = [k for k in obrig if definidos[k]["a_confirmar"]]
    if a_conf:
        (erros if modo == "EXECUCAO" and not a.ci else avisos).append(
            f"{len(a_conf)} ID(s) com 'a confirmar': " + ", ".join(ordenar(a_conf)))
    if reprovados:
        avisos.append(f"{len(reprovados)} ID(s) reprovados no review (entram no próximo ciclo): " + ", ".join(ordenar(reprovados)))

    total = len(obrig)
    ok = total - len(sem)
    pct = (100 * ok // total) if total else 100
    print(f"Fonte: {fonte} | modo={modo or '?'} | IDs a cobrir: {total} | cobertos: {ok} ({pct}%)"
          + (f" | n/a: {len(justificados)}" if justificados else ""))
    for x in avisos:
        print("AVISO:", x)
    for x in erros:
        print("ERRO: ", x)
    if not erros:
        print("OK")
    return 1 if erros else 0


# ------------------------------------------------------------------ ids / proximo
def cmd_ids(cfg, a):
    definidos, pendentes, duplicados = varrer_source(cfg)
    sel = {k: v for k, v in definidos.items() if not a.tipo or v["tipo"] == a.tipo.upper()}
    if a.json:
        print(json.dumps({k: sel[k] for k in ordenar(sel)}, ensure_ascii=False, indent=2))
        return 0
    for k in ordenar(sel):
        v = sel[k]
        print(f"{k:10} {v['arquivo']}:{v['linha']}  {v['resumo']}" + ("  [a confirmar]" if v["a_confirmar"] else ""))
    print(f"-- {len(sel)} ID(s) preenchido(s); {len(pendentes)} linha(s) de template; {len(duplicados)} duplicado(s)")
    for t, info in sorted(tipos(cfg).items()):
        if not a.tipo or t == a.tipo.upper():
            n = sum(1 for v in definidos.values() if v["tipo"] == t)
            print(f"   {t}-nn  {info.get('nome', '')}: {n}  (onde: {', '.join(x.replace('SOURCE/', '') for x in info.get('arquivos', []))})")
    return 0


def cmd_proximo(cfg, a):
    t = a.tipo.upper()
    definidos, pendentes, _ = varrer_source(cfg)
    usados = [int(k.split("-")[1]) for k in definidos if k.startswith(t + "-")]
    usados += [int(i.split("-")[1]) for i, _, _ in pendentes if i.startswith(t + "-")]
    print(f"{t}-{(max(usados) + 1 if usados else 1):02d}")
    return 0


def main():
    cfg = carregar_cfg()
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("ids"); s.add_argument("--tipo"); s.add_argument("--json", action="store_true")
    s = sub.add_parser("proximo"); s.add_argument("tipo")
    s = sub.add_parser("matriz"); s.add_argument("--saida"); s.add_argument("--simular", action="store_true")
    s = sub.add_parser("checar")
    s.add_argument("--csv", help="CSV exportado da ferramenta de gestão (qualquer uma)")
    s.add_argument("--coluna-chave", help="nome da coluna com a chave da issue (se não for detectada)")
    s.add_argument("--matriz", help=f"caminho da matriz (padrão {MATRIZ})")
    s.add_argument("--ci", action="store_true", help="só bloqueia IDs sem issue quando MODO.md estiver em EXECUCAO")
    a = ap.parse_args()
    return {"ids": cmd_ids, "proximo": cmd_proximo, "matriz": cmd_matriz, "checar": cmd_checar}[a.cmd](cfg, a)


if __name__ == "__main__":
    sys.exit(main())
