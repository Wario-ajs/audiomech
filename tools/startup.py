#!/usr/bin/env python3
"""Startup building: cria o projeto a partir do template (somente biblioteca padrão).

Uso (na raiz do template, depois que o diagnóstico foi APROVADO por um humano):
  python tools/startup.py pontuar 1,2,0,1,2          # nível recomendado pelas 5 respostas (0, 1 ou 2)
  python tools/startup.py aplicar --nivel MEDIO --nome saas-minha-ideia [--remover caminho1,caminho2] [--simular]
  python tools/startup.py concluir                    # remove o startup e renomeia a pasta para o nome do projeto
  python tools/startup.py checar                      # (CI do template) confere zips x niveis.json x STARTUP.md
  python tools/startup.py status                      # modo, nível, ciclo e cobertura
  python tools/startup.py ficha caminho/ficha.md      # lê a Ficha do Discovery: respostas, bloqueios e pendências
  (aplicar aceita --ficha caminho/ficha.md: guarda a Ficha em ARTEFATO/_logs/discovery/)

O agente só roda `aplicar` e `concluir` depois que a pessoa aprovar o diagnóstico.
Depois do startup o projeto começa o ciclo v0 (PLANEJAMENTO -> EXECUCAO -> review humano -> v1...),
descrito em PROCESSO.md. A cobertura SOURCE -> issues fica em tools/cobertura.py.
"""
import argparse
import datetime
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import zipfile

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NIVEIS = ["SIMPLES", "MEDIO", "COMPLEXO"]
NOME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
# arquivos que todo pacote de nível precisa ter (conferidos pelo `checar`)
NO_PACOTE = ["MODO.md", "AGENTS.md", "PROCESSO.md", "EQUIPAMENTO.md", "niveis.json", "tools/nivel.py", "tools/cobertura.py",
             "tools/contexto.py", ".claude/settings.json", ".claude/skills/retomar-sessao/SKILL.md",
             ".claude/skills/fechar-sessao/SKILL.md", ".claude/skills/manter-contexto/SKILL.md",
             ".claude/skills/equipar-projeto/SKILL.md",
             ".claude/skills/trabalhar-issue/SKILL.md", ".claude/commands/issue.md"]
# arquivos que existem só no template (saem do projeto ao aplicar)
SO_TEMPLATE = ["STARTUP.md", "STARTUP-FICHA.md", "ANTES-DE-COMECAR.md", "niveis", "README.md", "MODO.md", "AGENTS.md", "CLAUDE.md",
               ".claude/commands/startup.md", ".claude/skills/brainstorming", ".github/workflows/checar-template.yml"]
BACKUP = ".startup-backup"


def p(*partes):
    return os.path.join(RAIZ, *partes)


def carregar():
    with open(p("niveis", "niveis.json"), encoding="utf-8") as f:
        return json.load(f)


def front(texto, chave):
    m = re.search(r"^" + chave + r":\s*([A-Za-z0-9À-ú_\-]+)", texto, re.M)
    return m.group(1).strip() if m else None


def ler(caminho):
    with open(caminho, encoding="utf-8") as f:
        return f.read()


def gravar(caminho, texto):
    os.makedirs(os.path.dirname(caminho) or ".", exist_ok=True)
    with open(caminho, "w", encoding="utf-8") as f:
        f.write(texto)


def set_front(texto, chave, valor):
    padrao = r"^" + chave + r":[^\n#]*"
    if re.search(padrao, texto, re.M):
        return re.sub(padrao, f"{chave}: {valor}   ", texto, count=1, flags=re.M)
    return texto.replace("---\n", f"---\n{chave}: {valor}\n", 1)


# ------------------------------------------------------------------ pontuar
def recomendar(cfg, respostas):
    pt = cfg["pontuacao"]
    total = sum(respostas)
    nivel = next(n for n, (a, b) in pt["faixas"].items() if a <= total <= b)
    motivos = [f"soma {total} → faixa {nivel}"]
    idx = NIVEIS.index(nivel)
    for piso in pt.get("pisos", []):
        r = respostas[piso["pergunta"] - 1]
        if r >= piso["a_partir_de"] and NIVEIS.index(piso["minimo"]) > idx:
            idx = NIVEIS.index(piso["minimo"])
            motivos.append(f"piso: pergunta {piso['pergunta']} = {r} → mínimo {piso['minimo']} ({piso['motivo']})")
    if respostas.count(2) >= pt.get("tres_respostas_2", 3) and idx < 2:
        idx = 2
        motivos.append("três ou mais respostas 2 → COMPLEXO")
    return NIVEIS[idx], total, motivos


def cmd_pontuar(cfg, a):
    try:
        resp = [int(x) for x in a.respostas.split(",")]
    except ValueError:
        print("ERRO: use 5 números separados por vírgula, ex.: 1,2,0,1,2")
        return 1
    if len(resp) != len(cfg["pontuacao"]["perguntas"]) or any(r not in (0, 1, 2) for r in resp):
        print("ERRO: informe 5 respostas, cada uma 0, 1 ou 2")
        return 1
    nivel, total, motivos = recomendar(cfg, resp)
    for i, (q, r) in enumerate(zip(cfg["pontuacao"]["perguntas"], resp), 1):
        print(f"  {i}. {q['tema']}: {r} ({q['opcoes'][r]})")
    for m in motivos:
        print("  →", m)
    print(f"NIVEL_RECOMENDADO={nivel} PONTOS={total}")
    return 0


# ------------------------------------------------------------------ aplicar
def validar_nome(cfg, nome):
    if not NOME_RE.match(nome) or len(nome) > 40:
        return "use minúsculas, números e hífens (máx. 40 caracteres), sem acento"
    pref = nome.split("-")[0]
    if pref not in cfg["prefixos"] or "-" not in nome:
        return "comece com um prefixo válido: " + ", ".join(f"{k}-" for k in cfg["prefixos"])
    return None


def git(*args):
    return subprocess.run(["git", *args], cwd=RAIZ, capture_output=True, text=True, encoding="utf-8", errors="replace")


def limpar_mapa():
    cm = p("SOURCE", "contexto-master.md")
    if not os.path.exists(cm):
        return 0
    novas, cortadas = [], 0
    for ln in ler(cm).split("\n"):
        m = re.match(r"^\| `([^`]+)` \|", ln)
        if m:
            alvo = p("SOURCE", m.group(1))
            if "*" in alvo:
                alvo = os.path.dirname(alvo)
            if not os.path.exists(alvo):
                cortadas += 1
                continue
        novas.append(ln)
    gravar(cm, "\n".join(novas))
    return cortadas


def remover_vazios():
    base = p("SOURCE")
    for d, _, _ in os.walk(base, topdown=False):
        if d != base and not os.listdir(d):
            os.rmdir(d)


def cmd_aplicar(cfg, a):
    modo = front(ler(p("MODO.md")), "modo") or ""
    if modo.upper() != "STARTUP":
        print(f"ERRO: MODO.md está em '{modo}'. O startup só roda em modo STARTUP.")
        return 1
    nivel = a.nivel.upper()
    erro = validar_nome(cfg, a.nome)
    if erro:
        print("ERRO no nome:", erro)
        return 1
    pacote = p("niveis", nivel.lower() + ".zip")
    if not os.path.exists(pacote):
        print("ERRO: pacote não encontrado:", pacote)
        return 1
    opc = set(cfg["niveis"][nivel].get("opcionais", []))
    remover = [x.strip() for x in (a.remover or "").split(",") if x.strip()]
    remover = [x if x.startswith("SOURCE/") else "SOURCE/" + x for x in remover]
    invalidos = [x for x in remover if x not in opc]
    if invalidos:
        print("ERRO: só arquivos opcionais do nível podem ser removidos:", ", ".join(invalidos))
        print("Opcionais de", nivel, ":", ", ".join(sorted(opc)) or "(nenhum)")
        return 1
    diag = p(a.diagnostico)
    print(f"Projeto: {a.nome}  |  tipo: {cfg['repo']}  |  nível: {nivel}")
    print(f"Pacote: niveis/{nivel.lower()}.zip  |  opcionais removidos: {len(remover)}")
    print("Diagnóstico:", "encontrado" if os.path.exists(diag) else "AUSENTE (recomendado gravar antes)")
    if a.simular:
        print("(simulação) nada foi alterado")
        return 0

    # 1) ponto de restauração
    if os.path.isdir(p(".git")):
        if git("rev-parse", "HEAD").returncode == 0:
            git("tag", "-f", "template-original")
            print("Tag git 'template-original' criada.")
        else:
            print("AVISO: repositório git sem commits; faça um commit para ter ponto de restauração.")
    bkp = p(BACKUP)
    os.makedirs(bkp, exist_ok=True)

    # 2) tira os arquivos do template
    for item in SO_TEMPLATE:
        src = p(item)
        if os.path.exists(src):
            dst = os.path.join(bkp, item)
            os.makedirs(os.path.dirname(dst), exist_ok=True)
            shutil.move(src, dst)
    for d in (".claude/commands", ".claude/skills", ".claude", ".github/workflows", ".github"):
        if os.path.isdir(p(d)) and not os.listdir(p(d)):
            os.rmdir(p(d))

    # 3) extrai o pacote do nível
    with zipfile.ZipFile(os.path.join(bkp, "niveis", nivel.lower() + ".zip")) as z:
        for nome in z.namelist():
            if nome.endswith("/"):
                continue
            destino = p(nome)
            os.makedirs(os.path.dirname(destino), exist_ok=True)
            with z.open(nome) as fz, open(destino, "wb") as fd:
                shutil.copyfileobj(fz, fd)

    # 4) opcionais que o diagnóstico decidiu não manter
    for x in remover:
        if os.path.exists(p(x)):
            os.remove(p(x))
    remover_vazios()
    cortadas = limpar_mapa()

    # 5) MODO.md do projeto
    hoje = datetime.date.today().isoformat()
    t = ler(p("MODO.md"))
    for k, v in (("modo", "PLANEJAMENTO"), ("nivel", nivel), ("projeto", a.nome), ("ciclo", cfg.get("ciclo_inicial", "v0")),
                 ("alterado_em", hoje), ("alterado_por", "startup (diagnóstico aprovado)")):
        t = set_front(t, k, v)
    gravar(p("MODO.md"), t)

    # 6) diagnóstico, pendências e changelog
    logs = p("ARTEFATO", "_logs")
    os.makedirs(logs, exist_ok=True)
    if os.path.exists(diag):
        shutil.move(diag, os.path.join(logs, "diagnostico-startup.md"))
    pend = os.path.join(logs, "pendencias-startup.md")
    if not os.path.exists(pend):
        gravar(pend, "# Pendências do startup\n\n> Itens `a confirmar` deixados pelo startup. Resolva no modo PLANEJAMENTO e risque aqui.\n\n| # | Pendência | Arquivo do SOURCE | Bloqueia EXECUÇÃO? |\n|---|---|---|---|\n")
    cl = os.path.join(logs, "changelog-source.md")
    reg = (f"\n| {hoje} | startup | estrutura criada: nível {nivel}, projeto {a.nome}, "
           f"{len(remover)} opcional(is) removido(s) | tools/startup.py (diagnóstico aprovado) |\n")
    with open(cl, "a", encoding="utf-8") as f:
        f.write(reg)
    gi = p(".gitignore")
    linhas = ler(gi) if os.path.exists(gi) else ""
    if BACKUP not in linhas:
        with open(gi, "a", encoding="utf-8") as f:
            f.write(("\n" if linhas and not linhas.endswith("\n") else "") + BACKUP + "/\n")

    # 6b) Ficha do Discovery (histórico; a fonte de verdade passa a ser o SOURCE)
    if a.ficha:
        candidatos = [a.ficha, os.path.join(os.getcwd(), a.ficha), p(a.ficha), os.path.join(bkp, a.ficha)]
        pasta = next((c for c in candidatos if os.path.isfile(os.path.join(c, "ficha.md"))), None)
        if pasta:
            arquivo_morto = os.path.join(logs, "discovery", "arquivo")
            shutil.copytree(pasta, arquivo_morto, dirs_exist_ok=True)
            absoluta = os.path.abspath(pasta)
            # só apaga pasta chamada discovery* e dentro do projeto
            if absoluta.startswith(os.path.abspath(RAIZ) + os.sep) and os.path.basename(absoluta).lower().startswith("discovery"):
                shutil.rmtree(absoluta)
            print(f"Pasta de discovery arquivada em ARTEFATO/_logs/discovery/arquivo/")
            candidatos = [os.path.join(arquivo_morto, "ficha.md")]
        origem = next((c for c in candidatos if os.path.isfile(c)), None)
        if origem:
            dd = os.path.join(logs, "discovery")
            os.makedirs(dd, exist_ok=True)
            destino = os.path.join(dd, "ficha.md")
            if os.path.abspath(origem) != os.path.abspath(destino):
                dentro = os.path.abspath(origem).startswith(os.path.abspath(RAIZ) + os.sep)
                (shutil.move if dentro else shutil.copyfile)(origem, destino)
            res = analisar_ficha(cfg, ler(destino))
            gravar(os.path.join(dd, "ficha-resumo.md"), relatorio_ficha(cfg, res, os.path.basename(origem), markdown=True) + "\n")
            with open(pend, "a", encoding="utf-8") as f:
                for i, x in enumerate(res["pendencias"], 1):
                    f.write(f"| F{i} | {x} | mapa Ficha → SOURCE | a decidir |\n")
            with open(cl, "a", encoding="utf-8") as f:
                f.write(f"| {hoje} | startup | Ficha do Discovery guardada em ARTEFATO/_logs/discovery/ficha.md | tools/startup.py |\n")
            print(f"Ficha guardada em ARTEFATO/_logs/discovery/ (ficha.md + ficha-resumo.md); {len(res['pendencias'])} pendência(s) registradas")
        else:
            print("AVISO: Ficha não encontrada em", a.ficha, "- copie para ARTEFATO/_logs/discovery/ficha.md")

    # 6c) primeiro ciclo e lista de assets a partir da Ficha (quando o template define)
    for msg in iniciar_da_ficha(cfg, os.path.join(logs, "discovery", "ficha.md")):
        print(msg)

    # 7) matriz de cobertura inicial (lista de tarefas do ciclo v0; vazia até os IDs serem preenchidos)
    matriz = iniciar_matriz()

    print(f"OK: estrutura {nivel} aplicada; {cortadas} linha(s) do mapa do contexto-master removidas; modo=PLANEJAMENTO; ciclo={cfg.get('ciclo_inicial', 'v0')}.")
    print("Matriz de cobertura:", matriz)
    tipos_id = ", ".join(f"{k}-nn" for k in cfg.get("ids", {})) or "IDs"
    print(f"Próximos passos: 1) pré-preencher o SOURCE (STARTUP.md, seção 7), mantendo a coluna de IDs ({tipos_id})  "
          "2) python tools/startup.py concluir")
    return 0


def _campos_ficha(cfg, texto, campos):
    """Lê campos extras da Ficha com o mesmo parser do `ficha` (campos = {nome: [seção, trecho do campo]})."""
    falso = dict(cfg)
    falso["ficha"] = {"campos": [{"chave": k, "rotulo": k, "secao": s, "campo": c, "bloqueia": False} for k, (s, c) in campos.items()]}
    return {r["chave"]: r["valor"] for r in analisar_ficha(falso, texto)["respostas"]}


def iniciar_da_ficha(cfg, ficha_md):
    """Build 0 e lista inicial de assets. Sem Ficha, usa textos genéricos. Só escreve em ARTEFATO/ e na camada viva."""
    out = []
    texto = ler(ficha_md) if os.path.exists(ficha_md) else ""
    b0 = cfg.get("build0")
    if b0 and os.path.exists(p("tools", "ciclo.py")):
        v = _campos_ficha(cfg, texto, b0.get("campos", {})) if texto else {}
        def fmt(modelo, generico):
            if all(v.get(k) for k in re.findall(r"\{(\w+)\}", modelo)):
                return modelo.format(**{k: v[k][:140] for k in v})
            return generico
        objetivo = fmt(b0["objetivo"], b0["objetivo_generico"])
        r = subprocess.run([sys.executable, p("tools", "ciclo.py"), "abrir", "0", "--objetivo", objetivo],
                           cwd=RAIZ, capture_output=True, text=True, encoding="utf-8")
        if r.returncode == 0:
            for m in b0["metas"]:
                subprocess.run([sys.executable, p("tools", "ciclo.py"), "meta", fmt(m["desc"], m["generico"]),
                                "--refs", m.get("refs", ""), "--trilha", m.get("trilha", "codigo")],
                               cwd=RAIZ, capture_output=True, text=True, encoding="utf-8")
            out.append(f"Build 0 aberto: {objetivo[:90]} ({len(b0['metas'])} metas{' da Ficha' if texto else ', genéricas'})")
    dc = cfg.get("direcao_arte")
    if dc and os.path.exists(p("tools", "direcao.py")):
        v = _campos_ficha(cfg, texto, dc.get("campos", {})) if texto else {}
        sys.path.insert(0, p("tools"))
        import direcao
        direcao.iniciar(v)
        out.append("Direção de arte preparada em ARTEFATO/direcao/ (moodbook, referências, opções)"
                   + (" com os dados da Ficha" if texto else ""))
    la = cfg.get("lista_assets")
    if la and texto:
        v = _campos_ficha(cfg, texto, {"contagem": la["campo"]})
        itens = re.findall(r"(\d+)\s+([A-Za-zÀ-ú][A-Za-zÀ-ú /-]*?)(?=[,;.]|\se\s|$)", v.get("contagem", ""))
        if itens:
            arq = p(*la["arquivo"].split("/"))
            linhas = [x for x in ler(arq).split("\n") if x.strip() and "<" not in x] if os.path.exists(arq) else []
            cab = linhas[0] if linhas else "id,pedido,categoria,descricao,status,responsavel"
            novas = [f"L-{i:02d},,a definir,{n} × {t.strip()} (estimativa da Ficha §E),pendente," for i, (n, t) in enumerate(itens, 1)]
            gravar(arq, "\n".join([cab] + linhas[1:] + novas) + "\n")
            out.append(f"Lista de assets iniciada com {len(novas)} grupo(s) da Ficha §E ({la['arquivo']})")
    return out


def iniciar_matriz():
    """Gera ARTEFATO/_logs/matriz-cobertura.md com tools/cobertura.py do projeto (se existir)."""
    script = p("tools", "cobertura.py")
    if not os.path.exists(script):
        return "não criada (tools/cobertura.py ausente)"
    r = subprocess.run([sys.executable, script, "matriz"], cwd=RAIZ, capture_output=True, text=True, encoding="utf-8", errors="replace")
    return "criada" if r.returncode == 0 else "falhou: " + (r.stdout + r.stderr).strip()[-200:]


# ------------------------------------------------------------------ ficha (Discovery → startup)
VAZIO = re.compile(r"^(?:|-|—|<[^>]*>|\.\.\.|a definir|a confirmar)$", re.I)
DECISOES = ["go com condições", "go com condicoes", "no-go", "pivot", "pausar", "go"]


def _limpo(v):
    v = re.sub(r"\*\*|`|✅|❔|➖", "", v or "").strip()
    return "" if VAZIO.match(v) else v


def _status(v):
    if "❔" in v or v.strip() == "?":
        return "a confirmar"
    if "➖" in v:
        return "n/a"
    if "✅" in v:
        return "ok"
    return ""


def analisar_ficha(cfg, texto):
    """Lê a Ficha (markdown baixado do Google Docs) sem IA: seções, campos, pontuação e decisão.
    Aceita os dois formatos do Discovery: tabelas `| Campo | Resposta | Status | Fonte |` e listas `- Campo: valor`."""
    fc = cfg.get("ficha") or {}
    secoes, atual, pont = {}, "", {}
    status_ficha = versao = ""
    for ln in texto.replace("\r", "").split("\n"):
        s = ln.strip()
        m = re.match(r"^#{1,3}\s+([A-Z])\.\s+(.*)$", s)
        if m:
            atual = m.group(1)
            secoes.setdefault(atual, {"titulo": m.group(2).split("(")[0].strip(), "campos": []})
            continue
        m = re.match(r"^\*{0,2}status da ficha:?\*{0,2}:?\s*(.*)$", s, re.I)
        if m:
            status_ficha = _limpo(m.group(1))
        m = re.match(r"^\*{0,2}vers[aã]o:?\*{0,2}:?\s*([^·|]*)", s, re.I)
        if m and not versao:
            versao = _limpo(m.group(1))
        if s.startswith("|") and not re.match(r"^\|[\s:|-]+\|?$", s):
            cel = [x.strip() for x in s.strip("|").split("|")]
            mc = re.match(r"^\**C([1-5])\**$", cel[0]) if cel else None
            if mc:
                val = None
                for x in cel[2:]:
                    x = re.sub(r"\*", "", x).strip()
                    if re.fullmatch(r"[0-2]", x):
                        val = int(x)
                    elif val is None and re.match(r"^[ABC](\b|\s|=|$)", x):
                        val = "ABC".index(x[0])
                pont[int(mc.group(1))] = val
                continue
            if len(cel) < 2 or cel[0].lower() in ("campo", "#", "issue", "código", "codigo"):
                continue
            secoes.setdefault(atual or "_", {"titulo": "(sem seção)", "campos": []})
            secoes[atual or "_"]["campos"].append({"campo": re.sub(r"\*", "", cel[0]), "valor": _limpo(cel[1]),
                                            "status": _status(cel[2]) if len(cel) > 2 else "",
                                            "fonte": _limpo(cel[3]) if len(cel) > 3 else ""})
            continue
        m = re.match(r"^[-*]\s+(?!\[)([^:]{2,80}):\s*(.*)$", s)
        if m:
            secoes.setdefault(atual or "_", {"titulo": "(sem seção)", "campos": []})
            secoes[atual or "_"]["campos"].append({"campo": re.sub(r"\*", "", m.group(1)).strip(), "valor": _limpo(m.group(2)),
                                            "status": _status(m.group(2)), "fonte": ""})

    def achar(secao, dica):
        alvo = [secoes[secao]] if secao and secao in secoes else list(secoes.values())
        for sx in alvo:
            for c in sx["campos"]:
                if dica.lower() in c["campo"].lower():
                    return c
        return None

    respostas, bloqueios, pendencias = [], [], []
    for item in fc.get("campos", []):
        c = achar(item["secao"], item["campo"])
        val = c["valor"] if c else ""
        st = c["status"] if c else ""
        respostas.append({**item, "valor": val, "status": st or ("ok" if val else "vazio")})
        onde = f"§{item['secao']} " if item["secao"] else ""
        if not val:
            (bloqueios if item["bloqueia"] else pendencias).append(f"{item['rotulo']} ({onde}vazio)")
        elif st == "a confirmar":
            (bloqueios if item["bloqueia"] else pendencias).append(f"{item['rotulo']} ({onde}marcado ❔: '{val[:60]}')")
    nome = next((r["valor"] for r in respostas if r["chave"] == "NOME"), "")
    if nome:
        nm = re.sub(r"[`*]", "", nome).split()[0].strip().lower()
        erro = validar_nome(cfg, nm)
        if erro:
            bloqueios.append(f"Nome do repositório '{nm}' inválido: {erro}")
    nivel_ficha = None
    if fc.get("secao_pontuacao"):
        faltam = [f"C{i}" for i in range(1, 6) if pont.get(i) is None]
        if faltam:
            bloqueios.append("Pontuação incompleta na Ficha (" + ", ".join(faltam) + "): sem ela o nível não é calculado")
        else:
            nivel_ficha = recomendar(cfg, [pont[i] for i in range(1, 6)])[0]
    decisao = ""
    if fc.get("secao_decisao"):
        c = achar(fc["secao_decisao"], fc.get("campo_decisao", "decisão"))
        v = (c["valor"] if c else "").lower()
        if v.count("/") < 2:
            decisao = next((d for d in DECISOES if d in v), "")
        if not decisao:
            bloqueios.append("Decisão do Gate não registrada na Ficha (esperado Go ou Go com condições)")
        elif decisao in ("no-go", "pivot", "pausar"):
            bloqueios.append(f"Decisão do Gate é '{decisao}': o startup só roda depois de um Go")
        cond = achar(fc["secao_decisao"], "condiç")
        if cond and cond["valor"]:
            pendencias.append("Condições do Go: " + cond["valor"][:150])
    congelada = bool(re.search(r"congelad|1\.0", (status_ficha + " " + versao).lower())) and "/" not in status_ficha
    if fc.get("secao_decisao") and not congelada:
        bloqueios.append("Ficha não está congelada (Versão 1.0 / Congelada): siga só com liberação explícita do humano")
    abertos = {}
    for k, sx in secoes.items():
        n = sum(1 for c in sx["campos"] if c["status"] == "a confirmar" or (not c["valor"] and c["status"] != "n/a"))
        if n:
            abertos[k] = n
    return {"secoes": {k: v["titulo"] for k, v in secoes.items()}, "respostas": respostas, "pontuacao": pont,
            "nivel_ficha": nivel_ficha, "decisao": decisao, "congelada": congelada, "status": status_ficha or versao,
            "bloqueios": bloqueios, "pendencias": pendencias, "abertos": abertos}


def relatorio_ficha(cfg, r, nome, markdown=False):
    fc = cfg.get("ficha") or {}
    L = [f"# Resumo da Ficha — {nome}" if markdown else f"FICHA: {nome}",
         f"Tipo: {fc.get('nome', 'Ficha')} ({fc.get('origem', '-')}) · status: {r['status'] or '-'} · "
         f"congelada: {'sim' if r['congelada'] else 'não'} · decisão: {r['decisao'] or '-'}",
         "Seções lidas: " + (", ".join(f"{k} {v}" for k, v in r["secoes"].items()) or "nenhuma"), "",
         "RESPOSTAS DO STARTUP (Ficha → formulário):"]
    for x in r["respostas"]:
        onde = f" §{x['secao']}" if x["secao"] else ""
        L.append(f"- {x['chave']} {x['rotulo']}: {x['valor'][:160] or '—'}  [{x['status']}{onde}]")
    if r["pontuacao"]:
        resp = ",".join("?" if r["pontuacao"].get(i) is None else str(r["pontuacao"][i]) for i in range(1, 6))
        L.append(f"- C1..C5: {resp} → nível pela Ficha: {r['nivel_ficha'] or 'incompleto'}")
    L += ["", f"BLOQUEIOS ({len(r['bloqueios'])}) — perguntar ANTES de começar:"] + [f"- {x}" for x in r["bloqueios"] or ["nenhum"]]
    L += ["", f"PENDÊNCIAS ({len(r['pendencias'])}) — viram 'a confirmar':"] + [f"- {x}" for x in r["pendencias"] or ["nenhuma"]]
    if r["abertos"]:
        L += ["", "Campos ❔ ou vazios por seção (ficam para o PLANEJAMENTO): " + ", ".join(f"{k}={n}" for k, n in r["abertos"].items())]
    if fc.get("source"):
        L += ["", "MAPA Ficha → SOURCE (pré-preenchimento):"] + [f"- {a} → {b}" for a, b in fc["source"]]
    L += ["", "FICHA_OK=" + ("sim" if not r["bloqueios"] else "nao")]
    return "\n".join(L)


def ficha_da_pasta(caminho):
    """Aceita a pasta de discovery: devolve a ficha.md dentro dela (ou o próprio caminho, se for arquivo)."""
    return os.path.join(caminho, "ficha.md") if os.path.isdir(caminho) else caminho


def cmd_ficha(cfg, a):
    if os.path.isdir(a.arquivo):
        cards = os.path.join(a.arquivo, "cards")
        nomes = sorted(f for f in os.listdir(cards) if f.endswith(".md")) if os.path.isdir(cards) else []
        print(f"PASTA DE DISCOVERY: {len(nomes)} card(s) de referência" + (": " + ", ".join(nomes) if nomes else ""))
        a.arquivo = ficha_da_pasta(a.arquivo)
    if not os.path.exists(a.arquivo):
        print("ERRO: arquivo não encontrado:", a.arquivo)
        return 1
    r = analisar_ficha(cfg, ler(a.arquivo))
    if not any(r["respostas"][i]["valor"] for i in range(len(r["respostas"]))) and not r["pontuacao"]:
        print("ERRO: nenhum campo reconhecido. É a Ficha baixada em .md (Arquivo → Fazer download → Markdown)?")
        return 1
    print(relatorio_ficha(cfg, r, os.path.basename(a.arquivo)))
    return 0 if not r["bloqueios"] else 2


# ------------------------------------------------------------------ concluir
def cmd_concluir(cfg, a):
    t = ler(p("MODO.md"))
    if (front(t, "modo") or "").upper() == "STARTUP":
        print("ERRO: rode 'aplicar' primeiro.")
        return 1
    nome = front(t, "projeto")
    if not nome or nome == "A_DEFINIR":
        print("ERRO: MODO.md sem 'projeto:'.")
        return 1
    script = os.path.abspath(__file__)
    pai = os.path.dirname(RAIZ)
    novo = os.path.join(pai, nome)
    os.chdir(pai)
    try:
        os.remove(script)
        if os.path.isdir(os.path.dirname(script)) and not os.listdir(os.path.dirname(script)):
            os.rmdir(os.path.dirname(script))
    except OSError:
        print("AVISO: não foi possível apagar tools/startup.py; apague manualmente.")
    if os.path.basename(RAIZ) == nome:
        print(f"OK: a pasta já se chama '{nome}'.")
        return 0
    if os.path.exists(novo):
        print(f"ERRO: já existe uma pasta '{novo}'. Renomeie manualmente.")
        return 1
    try:
        os.rename(RAIZ, novo)
    except OSError as e:
        print(f"AVISO: não consegui renomear ({e}). Feche a sessão/editor e rode:")
        print(f'  mv "{RAIZ}" "{novo}"   (Windows: ren "{RAIZ}" {nome})')
        return 0
    print(f"OK: pasta renomeada para {novo}")
    print("Reabra a sessão do agente nessa pasta e continue no modo PLANEJAMENTO.")
    return 0


# ------------------------------------------------------------------ checar (CI do template)
def cmd_checar(cfg, a):
    erros = []
    startup = ler(p("STARTUP.md")) if os.path.exists(p("STARTUP.md")) else ""
    manifestados = set()
    for ln in startup.split("\n"):
        m = re.match(r"^\s*- `([^`]+/)`: (.*)$", ln)
        if m:
            manifestados |= {m.group(1) + x for x in re.findall(r"`([^`]+)`", m.group(2))}
        elif re.match(r"^\s*- `[^`]+`(, `[^`]+`)*$", ln):
            manifestados |= set(re.findall(r"`([^`]+)`", ln))
    for nivel in NIVEIS:
        z = p("niveis", nivel.lower() + ".zip")
        if not os.path.exists(z):
            erros.append(f"pacote ausente: niveis/{nivel.lower()}.zip")
            continue
        n = cfg["niveis"][nivel]
        with zipfile.ZipFile(z) as zz:
            nomes = set(zz.namelist())
            esperados = set(n["obrigatorios"]) | set(n.get("opcionais", []))
            source = {x for x in nomes if x.startswith("SOURCE/") and not x.endswith("/")}
            for f in sorted(esperados - source):
                erros.append(f"{nivel}: falta no zip {f}")
            for f in sorted(source - esperados):
                erros.append(f"{nivel}: sobra no zip {f}")
            for f in sorted(x for x in nomes if x.startswith("tools/") and x.endswith(".py")):
                try:
                    compile(zz.read(f), f, "exec")
                except (SyntaxError, ValueError) as e:
                    erros.append(f"{nivel}: {f} não compila ({e})")
            for f in NO_PACOTE:
                if f not in nomes:
                    erros.append(f"{nivel}: falta {f}")
            if "MODO.md" in nomes and not re.search(r"^ciclo:", zz.read("MODO.md").decode("utf-8"), re.M):
                erros.append(f"{nivel}: MODO.md sem o campo ciclo:")
            if "MODO.md" in nomes:
                nv = front(zz.read("MODO.md").decode("utf-8"), "nivel")
                if (nv or "").upper() != nivel:
                    erros.append(f"{nivel}: MODO.md do zip com nivel={nv}")
            if "niveis.json" in nomes:
                nj = json.loads(zz.read("niveis.json"))
                if nj["niveis"] != cfg["niveis"] or nj.get("ids") != cfg.get("ids"):
                    erros.append(f"{nivel}: niveis.json do zip diferente de niveis/niveis.json")
            skill = [x for x in source if x.endswith("/skills/trabalhar-issue.md")]
            if not skill:
                erros.append(f"{nivel}: falta a skill trabalhar-issue no SOURCE")
        for f in n["obrigatorios"]:
            if f.replace("SOURCE/", "", 1) not in manifestados:
                erros.append(f"STARTUP.md: manifesto sem {f}")
    for e in erros:
        print("ERRO:", e)
    print("OK" if not erros else f"{len(erros)} erro(s)")
    return 1 if erros else 0


def cmd_status(cfg, a):
    t = ler(p("MODO.md"))
    print("modo:", front(t, "modo"), "| nivel:", front(t, "nivel"), "| projeto:", front(t, "projeto"),
          "| ciclo:", front(t, "ciclo") or "-")
    script = p("tools", "cobertura.py")
    if os.path.exists(script) and os.path.exists(p("ARTEFATO", "_logs", "matriz-cobertura.md")):
        r = subprocess.run([sys.executable, script, "checar", "--ci"], cwd=RAIZ, capture_output=True, text=True, encoding="utf-8", errors="replace")
        print("cobertura:", (r.stdout.splitlines() or ["?"])[0])
    return 0


def main():
    cfg = carregar() if os.path.exists(p("niveis", "niveis.json")) else None
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("pontuar"); s.add_argument("respostas")
    s = sub.add_parser("aplicar")
    s.add_argument("--nivel", required=True, choices=NIVEIS + [n.lower() for n in NIVEIS])
    s.add_argument("--nome", required=True)
    s.add_argument("--remover", default="")
    s.add_argument("--diagnostico", default="diagnostico-startup.md")
    s.add_argument("--simular", action="store_true")
    s.add_argument("--ficha", default="", help="Ficha do Discovery (.md) para guardar no projeto")
    s = sub.add_parser("ficha"); s.add_argument("arquivo")
    sub.add_parser("concluir")
    sub.add_parser("checar")
    sub.add_parser("status")
    a = ap.parse_args()
    if a.cmd == "concluir":
        return cmd_concluir(cfg, a)
    if a.cmd == "status":
        return cmd_status(cfg, a)
    if cfg is None:
        print("ERRO: niveis/niveis.json não encontrado (o startup já foi aplicado?)")
        return 1
    return {"pontuar": cmd_pontuar, "aplicar": cmd_aplicar, "checar": cmd_checar, "ficha": cmd_ficha}[a.cmd](cfg, a)


if __name__ == "__main__":
    sys.exit(main())
