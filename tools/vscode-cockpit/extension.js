// Cockpit do setup: painel e barra de status no VS Code. Sem dependências; lê o servidor local tools/cockpit.py.
const vscode = require("vscode");
const http = require("http");
const path = require("path");
const fs = require("fs");
const { spawn } = require("child_process");

let servidor = null;   // processo iniciado por esta extensão (só ele é parado por ela)
let painel = null;
let item = null;
let timer = null;

const cfg = () => vscode.workspace.getConfiguration("cockpitSetup");
// Porta: a fixada nas configurações; senão a que o cockpit.py salvou para ESTE projeto (.cockpit.json); senão 8765.
const portaFixa = () => { const i = cfg().inspect("porta") || {}; return i.workspaceFolderValue ?? i.workspaceValue ?? i.globalValue; };
function porta() {
  if (portaFixa()) return portaFixa();
  const raiz = raizDoProjeto();
  try { return JSON.parse(fs.readFileSync(path.join(raiz, ".cockpit.json"), "utf8")).porta || 8765; } catch { return 8765; }
}

function raizDoProjeto() {
  for (const pasta of vscode.workspace.workspaceFolders || []) {
    if (fs.existsSync(path.join(pasta.uri.fsPath, "tools", "cockpit.py"))) return pasta.uri.fsPath;
  }
  return null;
}

function pedir(caminho) {
  return new Promise((ok, falha) => {
    const req = http.get({ host: "127.0.0.1", port: porta(), path: caminho, timeout: 2000 }, (res) => {
      let corpo = "";
      res.setEncoding("utf8");
      res.on("data", (c) => (corpo += c));
      res.on("end", () => { try { ok(JSON.parse(corpo)); } catch (e) { falha(e); } });
    });
    req.on("timeout", () => req.destroy(new Error("tempo esgotado")));
    req.on("error", falha);
  });
}

async function noAr() {
  // só conta se o servidor na porta é deste projeto (outro projeto mostraria dados errados)
  try {
    const d = await pedir("/api/ping");
    const raiz = raizDoProjeto();
    return d.cockpit === true && (!raiz || !d.caminho || path.resolve(d.caminho).toLowerCase() === fs.realpathSync(raiz).toLowerCase());
  } catch { return false; }
}

async function garantirServidor() {
  if (await noAr()) return true;
  const raiz = raizDoProjeto();
  if (!raiz) { vscode.window.showWarningMessage("Cockpit: nenhuma pasta aberta tem tools/cockpit.py."); return false; }
  servidor = spawn(cfg().get("python", "python"), [path.join(raiz, "tools", "cockpit.py"), ...(portaFixa() ? ["--porta", String(portaFixa())] : [])],
    { cwd: raiz, windowsHide: true, stdio: "ignore" });
  servidor.on("error", (e) => vscode.window.showErrorMessage(`Cockpit: não consegui iniciar o Python (${e.message}). Ajuste "cockpitSetup.python".`));
  servidor.on("exit", () => { servidor = null; });
  for (let i = 0; i < 20; i++) {
    await new Promise((r) => setTimeout(r, 250));
    if (await noAr()) return true;
  }
  vscode.window.showErrorMessage("Cockpit: o servidor não respondeu. Rode no terminal: python tools/cockpit.py");
  return false;
}

function html(url) {
  return `<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8">
<meta http-equiv="Content-Security-Policy" content="default-src 'none'; frame-src ${url}; style-src 'unsafe-inline';">
<style>html,body,iframe{margin:0;padding:0;border:0;width:100%;height:100%;overflow:hidden;background:#0b0e0b}</style></head>
<body><iframe src="${url}" title="Cockpit"></iframe></body></html>`;
}

async function abrir() {
  if (!(await garantirServidor())) return;
  if (painel) { painel.reveal(); return; }
  const p = porta();
  painel = vscode.window.createWebviewPanel("cockpitSetup", "Cockpit", vscode.ViewColumn.Active, {
    enableScripts: true,
    retainContextWhenHidden: true,
    portMapping: [{ webviewPort: p, extensionHostPort: p }],
  });
  painel.webview.html = html(`http://localhost:${p}/`);
  painel.onDidDispose(() => { painel = null; });
}

function fmt(n) { return n >= 1e6 ? (n / 1e6).toFixed(1) + "M" : n >= 1e3 ? Math.round(n / 1e3) + "k" : String(n || 0); }

async function atualizarBarra() {
  if (!item) return;
  try {
    const e = await pedir("/api/estado");
    const tarefa = e.tarefas[0];
    const fatia = e.backlog.fatias.find((f) => f.feitos < f.total);
    const tok = Object.values(e.custo.total.tokens).reduce((a, b) => a + b, 0);
    const trab = e.ao_vivo.sessoes.some((s) => s.trabalhando);
    item.text = `$(${trab ? "pulse" : "dashboard"}) ${tarefa ? tarefa.id : "sem tarefa"}` +
      (fatia ? ` · fatia ${fatia.fatia} ${fatia.feitos}/${fatia.total}` : "") + ` · ${fmt(tok)} tok`;
    item.tooltip = `${e.modo.projeto} · ${e.modo.modo}\n${tarefa ? tarefa.tarefa : "nenhuma tarefa em andamento"}\nClique para abrir o cockpit`;
  } catch {
    item.text = "$(dashboard) cockpit";
    item.tooltip = "Servidor do cockpit fora do ar. Clique para iniciar e abrir.";
  }
}

function parar() {
  if (servidor) { servidor.kill(); servidor = null; vscode.window.showInformationMessage("Cockpit: servidor parado."); }
  else vscode.window.showInformationMessage("Cockpit: nenhum servidor iniciado por esta janela.");
}

function activate(context) {
  item = vscode.window.createStatusBarItem(vscode.StatusBarAlignment.Left, 50);
  item.command = "cockpitSetup.abrir";
  item.text = "$(dashboard) cockpit";
  item.show();
  context.subscriptions.push(
    item,
    vscode.commands.registerCommand("cockpitSetup.abrir", abrir),
    vscode.commands.registerCommand("cockpitSetup.parar", parar),
  );
  atualizarBarra();
  timer = setInterval(atualizarBarra, Math.max(3, cfg().get("intervaloSegundos", 10)) * 1000);
}

function deactivate() {
  if (timer) clearInterval(timer);
  if (servidor) servidor.kill();
}

module.exports = { activate, deactivate };
