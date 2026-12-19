#!/usr/bin/env python3
"""Overlay do cockpit: janela pequena, sempre visível, com tokens, tarefa atual e progresso. Somente biblioteca padrão (tkinter).

  python tools/overlay.py                    # canto inferior direito
  python tools/overlay.py --canto se         # se, sd, ie, id (superior/inferior, esquerda/direita)
  python tools/overlay.py --opacidade 0.85
  python tools/overlay.py --texto            # sem janela: imprime o resumo uma vez (teste)

Arraste para mover. Duplo clique abre o cockpit completo. Botão direito: menu. Não gasta tokens:
lê os mesmos arquivos do cockpit, sem chamar o modelo.
"""
import argparse
import os
import subprocess
import sys
import webbrowser

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cockpit  # noqa: E402

INTERVALO_MS = 5000
CORES = cockpit.PALETAS[cockpit.tema()]  # mesma paleta do cockpit (agente que executa o projeto)
FONTE = ("Cascadia Mono", 10)


def fmt(n):
    return f"{n / 1e6:.2f}M" if n >= 1e6 else f"{n / 1e3:.1f}k" if n >= 1e3 else str(n)


def barra(v, t, w=12):
    f = round(w * v / t) if t else 0
    return "█" * f + "░" * (w - f) + (f" {round(100 * v / t)}%" if t else " -")


def resumo():
    """Só o que a overlay mostra, a partir das funções do cockpit."""
    evs = cockpit.eventos()
    bl = cockpit.backlog()
    cu = cockpit.custos(evs)
    vivo = cockpit.ao_vivo(evs)
    total = sum(cu["total"]["tokens"].values())
    sessao = sum(cu["sessoes"][0]["tokens"].values()) + cu["sessoes"][0]["subagentes"] if cu["sessoes"] else 0
    tarefas = [i for i in bl["itens"] if i.get("status") in ("fazendo", "revisao")]
    fatia = next((f for f in bl["fatias"] if f["feitos"] < f["total"]), bl["fatias"][-1] if bl["fatias"] else None)
    trab = any(s["trabalhando"] for s in vivo["sessoes"])
    return {
        "projeto": cockpit.estado_modo()["projeto"],
        "estado": ("● trabalhando" if trab else "○ aguardando") if vivo["sessoes"] else "○ sem sessão ativa",
        "trabalhando": trab,
        "tokens": f"tokens  {fmt(total)} total · {fmt(sessao)} última sessão",
        "tarefa": (f"{tarefas[0]['id']} {tarefas[0]['tarefa']}" if tarefas else "nenhuma tarefa em andamento")[:46],
        "fatia": f"fatia {fatia['fatia']}  {barra(fatia['feitos'], fatia['total'])}" if fatia else "backlog vazio",
        "agentes": f"subagentes {sum(s['subagentes'] for s in vivo['sessoes'])} · skills {len({k for s in vivo['sessoes'] for k in s['skills']})}",
    }


def abrir_cockpit():
    porta = cockpit.porta_do_projeto()
    if not cockpit.no_ar(porta):
        porta = cockpit.escolher_porta()
        subprocess.Popen([sys.executable, os.path.join(cockpit.RAIZ, "tools", "cockpit.py"), "--porta", str(porta)],
                         cwd=cockpit.RAIZ, creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0))
    webbrowser.open(f"http://127.0.0.1:{porta}/")


def janela(canto, opacidade):
    import tkinter as tk
    raiz = tk.Tk()
    raiz.title("cockpit")
    raiz.overrideredirect(True)
    raiz.attributes("-topmost", True)
    try:
        raiz.attributes("-alpha", opacidade)
    except tk.TclError:
        pass
    raiz.configure(bg=CORES["ln"])
    from tkinter import font as tkfont
    disponiveis = set(tkfont.families(raiz))
    familia = next((f for f in ("Cascadia Mono", "Consolas", "Lucida Console", "Courier New") if f in disponiveis), "TkFixedFont")
    fonte = (familia, FONTE[1])
    quadro = tk.Frame(raiz, bg=CORES["bg"], padx=10, pady=6)
    quadro.pack(padx=1, pady=1)
    rotulos = {}
    for chave, cor in (("cab", "am"), ("tokens", "tx"), ("tarefa", "ok"), ("fatia", "tx"), ("agentes", "dim")):
        rotulos[chave] = tk.Label(quadro, text="", fg=CORES[cor], bg=CORES["bg"], font=fonte, anchor="w", justify="left")
        rotulos[chave].pack(fill="x")

    def posicionar():
        raiz.update_idletasks()
        w, h = raiz.winfo_width(), raiz.winfo_height()
        sw, sh = raiz.winfo_screenwidth(), raiz.winfo_screenheight()
        x = 16 if canto[1] == "e" else sw - w - 16
        y = 16 if canto[0] == "s" else sh - h - 56
        raiz.geometry(f"+{x}+{y}")

    def atualizar():
        pintar()
        raiz.after(INTERVALO_MS, atualizar)

    def pintar():
        try:
            r = resumo()
            rotulos["cab"].config(text=f"▓▒░ {r['projeto']}  {r['estado']}", fg=CORES["ok"] if r["trabalhando"] else CORES["am"])
            for k in ("tokens", "tarefa", "fatia", "agentes"):
                rotulos[k].config(text=r[k])
        except Exception as e:  # a overlay nunca fecha por erro de leitura
            rotulos["cab"].config(text=f"▓▒░ erro ao ler: {str(e)[:40]}", fg=CORES["am"])

    arraste = {}

    def inicio(e):
        arraste.update(x=e.x_root - raiz.winfo_x(), y=e.y_root - raiz.winfo_y())

    def mover(e):
        raiz.geometry(f"+{e.x_root - arraste['x']}+{e.y_root - arraste['y']}")

    menu = tk.Menu(raiz, tearoff=0, bg=CORES["bg"], fg=CORES["tx"], activebackground=CORES["ok"], activeforeground=CORES["sobre"])
    menu.add_command(label="Abrir cockpit", command=abrir_cockpit)
    menu.add_command(label="Atualizar agora", command=pintar)
    menu.add_separator()
    menu.add_command(label="Fechar overlay", command=raiz.destroy)
    for w in [raiz, quadro, *rotulos.values()]:
        w.bind("<Button-1>", inicio)
        w.bind("<B1-Motion>", mover)
        w.bind("<Double-Button-1>", lambda _e: abrir_cockpit())
        w.bind("<Button-3>", lambda e: menu.tk_popup(e.x_root, e.y_root))
    raiz.bind("<Escape>", lambda _e: raiz.destroy())
    atualizar()
    posicionar()
    raiz.mainloop()


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--canto", choices=["se", "sd", "ie", "id"], default="id")
    ap.add_argument("--opacidade", type=float, default=0.9)
    ap.add_argument("--texto", action="store_true")
    a = ap.parse_args()
    if a.texto:
        r = resumo()
        print(f"{r['projeto']}  {r['estado']}\n{r['tokens']}\n{r['tarefa']}\n{r['fatia']}\n{r['agentes']}")
        return 0
    janela(a.canto, min(max(a.opacidade, 0.3), 1.0))
    return 0


if __name__ == "__main__":
    sys.exit(main())
