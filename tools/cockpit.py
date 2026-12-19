#!/usr/bin/env python3
"""Cockpit do projeto: painel local (só nesta máquina) que lê os arquivos do setup. Somente biblioteca padrão.

  python tools/cockpit.py              # sobe em http://127.0.0.1:8765
  python tools/cockpit.py --abrir      # sobe e abre o navegador
  python tools/cockpit.py --checar     # diz se já está no ar
  python tools/cockpit.py --porta 9000  # sem --porta: 8765, ou a próxima livre se outro projeto já usa
  python tools/cockpit.py --tema gemini  # cores: auto, claude, gemini, chatgpt, copilot, cursor, terminal

O cockpit não chama o modelo e não gasta tokens. Fontes: BACKLOG.md, MODO.md, ARTEFATO/_logs/
(eventos.jsonl dos hooks, custo.md, sessoes.md), SOURCE/ e o histórico das sessões do Claude Code
(campo de uso de cada resposta). O agente não deve ler a pasta cockpit/ nem estes dados.
"""
import argparse
import datetime
import glob
import json
import os
import re
import sys
import threading
import urllib.parse
import urllib.request
import webbrowser
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(RAIZ, "tools"))
EVENTOS = os.path.join(RAIZ, "ARTEFATO", "_logs", "eventos.jsonl")
ATIVA_MIN = 10          # sessão com evento nos últimos N minutos conta como ativa
PASTAS_DOCS = [("SOURCE", "SOURCE"), ("ARTEFATO", "ARTEFATO"), (".claude/skills", "Skills")]
FORA = {"eventos.jsonl"}

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

# Paleta pela identidade visual do agente que executa o projeto.
# fundo, painel, borda, texto, apagado, destaque (abas, barras), titulo, info, erro
PALETAS = {
    "claude":   {"bg": "#1f1e1d", "pn": "#262624", "cx": "#2b2a27", "ln": "#3d3b38", "tx": "#ece9e4", "dim": "#9a958e",
                 "ok": "#d97757", "am": "#e8a77f", "ci": "#c9c4bd", "er": "#e5675f", "sobre": "#1f1e1d"},
    "gemini":   {"bg": "#0e1117", "pn": "#131823", "cx": "#171e2c", "ln": "#26324a", "tx": "#e3e8f2", "dim": "#8a96ad",
                 "ok": "#4c8df6", "am": "#9b8afb", "ci": "#7cc4ff", "er": "#f28b82", "sobre": "#0e1117"},
    "chatgpt":  {"bg": "#ffffff", "pn": "#f7f7f8", "cx": "#ececf1", "ln": "#d9d9e3", "tx": "#0d0d0d", "dim": "#6e6e80",
                 "ok": "#0d0d0d", "am": "#10a37f", "ci": "#0d6e57", "er": "#d03a3a", "sobre": "#ffffff"},
    "copilot":  {"bg": "#0d1117", "pn": "#161b22", "cx": "#1c2129", "ln": "#30363d", "tx": "#e6edf3", "dim": "#8b949e",
                 "ok": "#a371f7", "am": "#d2a8ff", "ci": "#58a6ff", "er": "#f85149", "sobre": "#0d1117"},
    "cursor":   {"bg": "#141414", "pn": "#1b1b1b", "cx": "#202020", "ln": "#333333", "tx": "#f2f2f2", "dim": "#8c8c8c",
                 "ok": "#f2f2f2", "am": "#bdbdbd", "ci": "#d9d9d9", "er": "#ff6b6b", "sobre": "#141414"},
    "terminal": {"bg": "#0b0e0b", "pn": "#111611", "cx": "#0d120d", "ln": "#2a3a2a", "tx": "#c8e6c8", "dim": "#6f8a6f",
                 "ok": "#7CFC7C", "am": "#ffbf47", "ci": "#6fd3ff", "er": "#ff6b6b", "sobre": "#0b0e0b"},
}
CONFIG = os.path.join(RAIZ, ".cockpit.json")
PORTA_BASE = 8765


def config():
    try:
        with open(CONFIG, encoding="utf-8") as f:
            d = json.load(f)
        return d if isinstance(d, dict) else {}
    except (OSError, ValueError):
        return {}


def salvar_config(**kw):
    d = config()
    d.update(kw)
    with open(CONFIG, "w", encoding="utf-8") as f:
        json.dump(d, f)


def tema():
    """Ordem: escolha salva (--tema) > variável do agente que abriu o cockpit > hooks do Claude Code > terminal."""
    salvo = config().get("tema", "auto")
    if salvo in PALETAS:
        return salvo
    if os.environ.get("CLAUDECODE") or os.environ.get("CLAUDE_CODE_ENTRYPOINT"):
        return "claude"
    if os.environ.get("GEMINI_CLI"):
        return "gemini"
    if any(k.startswith("CODEX") for k in os.environ):
        return "chatgpt"
    if os.path.exists(EVENTOS) and os.path.getsize(EVENTOS) > 0:
        return "claude"  # os hooks de eventos só existem no Claude Code
    return "terminal"


def p(*partes):
    return os.path.join(RAIZ, *partes)


def ler(caminho, padrao=""):
    try:
        with open(caminho, encoding="utf-8") as f:
            return f.read()
    except OSError:
        return padrao


# ------------------------------------------------------------------ fontes
def estado_modo():
    t = ler(p("MODO.md"))
    def campo(k):
        m = re.search(r"^" + k + r":\s*([^\s#]+)", t, re.M)
        return m.group(1) if m else "-"
    return {k: campo(k) for k in ("projeto", "modo", "nivel", "ciclo")}


def eventos():
    out = []
    for ln in ler(EVENTOS).splitlines():
        try:
            out.append(json.loads(ln))
        except ValueError:
            pass
    return out


def tabela_md(texto):
    linhas = [ln for ln in texto.splitlines() if ln.startswith("|") and not re.match(r"^\|[\s\-:|]+\|?\s*$", ln)]
    return [[c.strip() for c in ln.strip().strip("|").split("|")] for ln in linhas[1:]]


def backlog():
    try:
        import backlog as bk
        _, itens = bk.ler()
    except Exception:
        itens = []
    fatias, epicos = {}, {}
    for i in itens:
        if i.get("prio") == "depois":
            continue
        for chave, alvo in ((i.get("fatia", "?"), fatias), (i.get("epico", "?"), epicos)):
            d = alvo.setdefault(chave, {"total": 0, "feitos": 0})
            d["total"] += 1
            d["feitos"] += i.get("status") == "feito"
    ordem = lambda k: int(k) if str(k).isdigit() else 999
    return {"itens": itens,
            "fatias": [{"fatia": k, **fatias[k]} for k in sorted(fatias, key=ordem)],
            "epicos": epicos}


_cache = {}


def uso_transcricao(caminho):
    """Soma o uso de tokens de um histórico .jsonl (uma linha por mensagem; respostas repetidas contam uma vez)."""
    try:
        st = os.stat(caminho)
    except OSError:
        return None
    chave = (caminho, st.st_mtime, st.st_size)
    if chave in _cache:
        return _cache[chave]
    por_id, inicio, fim = {}, None, None
    with open(caminho, encoding="utf-8", errors="replace") as f:
        for n, ln in enumerate(f):
            try:
                d = json.loads(ln)
            except ValueError:
                continue
            ts = d.get("timestamp")
            if ts:
                inicio = inicio or ts
                fim = ts
            m = d.get("message") if isinstance(d.get("message"), dict) else {}
            u = m.get("usage")
            if isinstance(u, dict):
                por_id[m.get("id") or f"linha-{n}"] = (m.get("model") or "?", u, ts)
    tot = {"entrada": 0, "saida": 0, "cache_escrita": 0, "cache_leitura": 0}
    modelos, pontos = {}, []
    for modelo, u, ts in por_id.values():
        v = {"entrada": u.get("input_tokens") or 0, "saida": u.get("output_tokens") or 0,
             "cache_escrita": u.get("cache_creation_input_tokens") or 0, "cache_leitura": u.get("cache_read_input_tokens") or 0}
        for k in tot:
            tot[k] += v[k]
        modelos[modelo] = modelos.get(modelo, 0) + sum(v.values())
        if ts:
            pontos.append((local(ts), sum(v.values())))
    r = {"tokens": tot, "modelos": modelos, "respostas": len(por_id), "inicio": inicio, "fim": fim, "pontos": pontos}
    _cache[chave] = r
    return r


def local(ts):
    """Horário do histórico (UTC, terminado em Z) convertido para o horário local, como os eventos."""
    try:
        return datetime.datetime.fromisoformat(str(ts).replace("Z", "+00:00")).astimezone().replace(tzinfo=None).isoformat(timespec="seconds")
    except ValueError:
        return ts


def somar(a, b):
    for k, v in b["tokens"].items():
        a["tokens"][k] = a["tokens"].get(k, 0) + v
    for k, v in b["modelos"].items():
        a["modelos"][k] = a["modelos"].get(k, 0) + v
    a["respostas"] += b["respostas"]
    a.setdefault("pontos", []).extend(b.get("pontos", []))


def custos(evs, com_pontos=False):
    caminhos = {}
    for e in evs:
        if e.get("tp"):
            caminhos[e["s"]] = e["tp"]
    total = {"tokens": {}, "modelos": {}, "respostas": 0, "pontos": [], "subagentes": 0}
    sessoes = []
    for sid, tp in caminhos.items():
        principal = uso_transcricao(tp)
        if not principal:
            continue
        sub = {"tokens": {}, "modelos": {}, "respostas": 0}
        pasta = os.path.join(os.path.dirname(tp), sid)
        for arq in glob.glob(os.path.join(pasta, "**", "*.jsonl"), recursive=True):
            u = uso_transcricao(arq)
            if u:
                somar(sub, u)
        s = {"id": sid[:8], "inicio": local(principal["inicio"]), "fim": local(principal["fim"]),
             "tokens": dict(principal["tokens"]), "modelos": dict(principal["modelos"]),
             "respostas": principal["respostas"], "subagentes": sum(sub["tokens"].values())}
        somar(total, principal)
        somar(total, sub)
        total["subagentes"] += s["subagentes"]
        sessoes.append(s)
    sessoes.sort(key=lambda s: s["inicio"] or "", reverse=True)
    if not com_pontos:
        total.pop("pontos", None)
    return {"total": total, "sessoes": sessoes, "fonte": "histórico das sessões" if sessoes else "sem dados ainda"}


def ao_vivo(evs):
    agora = datetime.datetime.now()
    por_sessao = {}
    for e in evs:
        s = por_sessao.setdefault(e.get("s", "?"), {"eventos": [], "inicio": e.get("t")})
        if e.get("ev") == "SessionStart":
            s["eventos"], s["inicio"] = [], e.get("t")
        s["eventos"].append(e)
    ativas = []
    for sid, s in por_sessao.items():
        ult = s["eventos"][-1]
        try:
            idade = (agora - datetime.datetime.fromisoformat(ult["t"])).total_seconds() / 60
        except (KeyError, ValueError):
            continue
        if idade > ATIVA_MIN:
            continue
        abertos = sum(1 for e in s["eventos"] if e.get("agente") and e.get("ev") == "PreToolUse") \
            - sum(1 for e in s["eventos"] if e.get("ev") == "SubagentStop")
        skills = []
        for e in s["eventos"]:
            if e.get("skill") and e["skill"] not in skills:
                skills.append(e["skill"])
        ferr = next((e for e in reversed(s["eventos"]) if e.get("tool")), {})
        ativas.append({"id": sid[:8], "trabalhando": ult.get("ev") != "Stop", "ultimo": ult.get("t"),
                       "subagentes": max(abertos, 0), "skills": skills[-8:],
                       "ferramenta": ferr.get("tool"), "agente": ferr.get("agente"), "desc": ferr.get("desc")})
    recentes = [e for e in evs[-40:] if e.get("ev") != "Stop"][-15:]
    return {"sessoes": ativas, "recentes": list(reversed(recentes))}


def medicoes():
    return tabela_md(ler(p("ARTEFATO", "_logs", "custo.md")))


def ultima_sessao():
    blocos = re.split(r"\n(?=### )", ler(p("ARTEFATO", "_logs", "sessoes.md")))
    blocos = [b for b in blocos if b.startswith("### ")]
    return blocos[-1].strip() if blocos else ""


def uso_plano():
    """Limites do plano gravados pela barra de status (tools/statusline.py)."""
    try:
        with open(p("ARTEFATO", "_logs", "uso-plano.json"), encoding="utf-8") as f:
            u = json.load(f)
    except (OSError, ValueError):
        return {"disponivel": False}
    agora = datetime.datetime.now().timestamp()
    out = {"disponivel": True, "atualizado": u.get("atualizado")}
    for k in ("five_hour", "seven_day"):
        j = u.get(k) or {}
        r = j.get("resets_at")
        if isinstance(r, (int, float)) and r < agora:
            continue  # janela já reiniciou; o valor está velho
        if "pct" in j:
            out[k] = {"pct": j["pct"], "reinicia": datetime.datetime.fromtimestamp(r).isoformat(timespec="minutes") if isinstance(r, (int, float)) else None}
    proj = u.get("projeto_semana") or {}
    if "seven_day" in out and isinstance(proj.get("pct"), (int, float)):
        sem = out["seven_day"]["pct"]
        out["projeto"] = {"pct_semana": proj["pct"], "parte_do_gasto": round(100 * proj["pct"] / sem, 1) if sem else 0}
    return out


def jornada():
    try:
        import jornada as jr
        d = jr.ler_json()
        return {"fatia": d.get("fatia", 1), "proximo": jr.calcular()}
    except Exception as e:
        return {"erro": str(e)}


def estado():
    evs = eventos()
    bl = backlog()
    t = tema()
    return {"agora": datetime.datetime.now().isoformat(timespec="seconds"), "modo": estado_modo(), "tema": t, "paleta": PALETAS[t],
            "ao_vivo": ao_vivo(evs), "tarefas": [i for i in bl["itens"] if i.get("status") in ("fazendo", "revisao")],
            "backlog": bl, "custo": custos(evs), "medicoes": medicoes(), "ultima_sessao": ultima_sessao(),
            "uso": uso_plano(), "jornada": jornada()}


def docs():
    grupos = [{"grupo": "Raiz", "arquivos": sorted(f for f in os.listdir(RAIZ) if f.endswith(".md"))}]
    for rel, nome in PASTAS_DOCS:
        arqs = []
        for d, dirs, fs in os.walk(p(*rel.split("/"))):
            dirs.sort()
            for f in sorted(fs):
                if f.endswith(".md") and f not in FORA:
                    arqs.append(os.path.relpath(os.path.join(d, f), RAIZ).replace(os.sep, "/"))
        grupos.append({"grupo": nome, "arquivos": arqs})
    return grupos


def doc(rel):
    alvo = os.path.realpath(p(*rel.split("/")))
    if not alvo.startswith(os.path.realpath(RAIZ) + os.sep) or not alvo.endswith(".md") or not os.path.isfile(alvo):
        return None
    return {"p": rel, "texto": ler(alvo)}


# ------------------------------------------------------------------ servidor
class Pedido(BaseHTTPRequestHandler):
    def log_message(self, *_):
        pass

    def responder(self, corpo, tipo="application/json; charset=utf-8", status=200):
        dados = corpo if isinstance(corpo, bytes) else json.dumps(corpo, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", tipo)
        self.send_header("Cache-Control", "no-store")
        self.send_header("Content-Length", str(len(dados)))
        self.end_headers()
        self.wfile.write(dados)

    def do_GET(self):
        host = (self.headers.get("Host") or "").split(":")[0]
        if host not in ("127.0.0.1", "localhost"):
            return self.responder({"erro": "só acesso local"}, status=403)
        url = urllib.parse.urlparse(self.path)
        q = urllib.parse.parse_qs(url.query)
        try:
            if url.path in ("/", "/index.html"):
                with open(p("cockpit", "index.html"), "rb") as f:
                    return self.responder(f.read(), "text/html; charset=utf-8")
            if url.path == "/api/ping":
                return self.responder({"cockpit": True, "raiz": os.path.basename(RAIZ), "caminho": os.path.realpath(RAIZ)})
            if url.path == "/api/estado":
                return self.responder(estado())
            if url.path == "/api/produto":
                import produto
                return self.responder(json.loads(json.dumps(produto.produto(), ensure_ascii=False, default=str)))
            if url.path == "/api/docs":
                return self.responder(docs())
            if url.path == "/api/doc":
                d = doc((q.get("p") or [""])[0])
                return self.responder(d) if d else self.responder({"erro": "arquivo não permitido"}, status=404)
            return self.responder({"erro": "não encontrado"}, status=404)
        except Exception as e:  # o painel nunca derruba o servidor
            return self.responder({"erro": str(e)}, status=500)


    def do_POST(self):
        host = (self.headers.get("Host") or "").split(":")[0]
        origem = self.headers.get("Origin")
        # só a própria página: host local, mesma origem e cabeçalho próprio (bloqueia formulário de outro site)
        if host not in ("127.0.0.1", "localhost") or self.headers.get("X-Cockpit") != "1" or \
                (origem and urllib.parse.urlparse(origem).hostname not in ("127.0.0.1", "localhost")):
            return self.responder({"erro": "só acesso local"}, status=403)
        try:
            corpo = json.loads(self.rfile.read(min(int(self.headers.get("Content-Length") or 0), 4096)) or b"{}")
            if urllib.parse.urlparse(self.path).path == "/api/modo":
                import modo
                destino = str(corpo.get("destino", "")).lower()
                if destino not in modo.VALIDOS:
                    return self.responder({"erro": "destino inválido"}, status=400)
                msg = modo.trocar(destino, "cockpit (clique humano)", str(corpo.get("motivo") or "troca pelo cockpit")[:120].replace("|", "/"))
                return self.responder({"ok": True, "msg": msg, "modo": estado_modo()})
            return self.responder({"erro": "não encontrado"}, status=404)
        except SystemExit as e:
            return self.responder({"erro": str(e)}, status=409)
        except Exception as e:
            return self.responder({"erro": str(e)}, status=500)


def quem_esta(porta):
    """None = porta livre; True = este projeto; False = outro projeto (ou outro programa)."""
    import socket
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        try:
            s.bind(("127.0.0.1", porta))
            return None  # ninguém escutando
        except OSError:
            pass
    try:
        with urllib.request.urlopen(f"http://127.0.0.1:{porta}/api/ping", timeout=1) as r:
            d = json.load(r)
        return d.get("cockpit") is True and d.get("caminho") == os.path.realpath(RAIZ)
    except Exception:
        return False


def no_ar(porta=None):
    return quem_esta(porta or porta_do_projeto()) is True


def porta_do_projeto():
    """Porta salva deste projeto; cada projeto tem a sua, para nunca mostrar dados de outro."""
    return int(config().get("porta") or PORTA_BASE)


def escolher_porta():
    salva = porta_do_projeto()
    for porta in [salva] + [x for x in range(PORTA_BASE, PORTA_BASE + 30) if x != salva]:
        if quem_esta(porta) in (None, True):
            return porta
    raise SystemExit("ERRO: nenhuma porta livre entre 8765 e 8794.")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--porta", type=int)
    ap.add_argument("--abrir", action="store_true")
    ap.add_argument("--checar", action="store_true")
    ap.add_argument("--tema", choices=["auto", *PALETAS], help="cores do agente; fica salvo em .cockpit.json")
    a = ap.parse_args()
    if a.tema:
        salvar_config(tema=a.tema)
        print(f"Tema salvo: {a.tema} (em uso: {tema()})")
    if a.checar:
        porta = a.porta or porta_do_projeto()
        if no_ar(porta):
            print(f"Cockpit já está no ar: http://127.0.0.1:{porta}/")
            return 0
        print("Cockpit fora do ar. Rode: python tools/cockpit.py")
        return 1
    porta = a.porta or escolher_porta()
    url = f"http://127.0.0.1:{porta}/"
    situacao = quem_esta(porta)
    if situacao is True:
        print(f"Cockpit já está no ar: {url}")
        return 0
    if situacao is False:
        raise SystemExit(f"ERRO: a porta {porta} está ocupada por outro projeto ou programa. Rode sem --porta.")
    salvar_config(porta=porta)
    srv = ThreadingHTTPServer(("127.0.0.1", porta), Pedido)
    print(f"Cockpit no ar: {url}  · projeto {os.path.basename(RAIZ)}  (Ctrl+C para parar)", flush=True)
    if a.abrir:
        threading.Timer(0.5, webbrowser.open, [url]).start()
    try:
        srv.serve_forever()
    except KeyboardInterrupt:
        pass
    return 0


if __name__ == "__main__":
    sys.exit(main())
