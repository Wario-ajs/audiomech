#!/usr/bin/env python3
"""Empacota e instala a extensão do cockpit no VS Code. Somente biblioteca padrão (não precisa de Node nem vsce).

  python tools/extensao.py pacote [destino.vsix]     # gera o .vsix
  python tools/extensao.py instalar                   # gera e instala com o comando `code`
  python tools/extensao.py remover
Opção para testar sem mexer no VS Code do dia a dia: --pasta-extensoes <pasta>
"""
import argparse
import json
import os
import shutil
import subprocess
import sys
import tempfile
import zipfile
from xml.sax.saxutils import escape

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FONTE = os.path.join(RAIZ, "tools", "vscode-cockpit")

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

TIPOS = """<?xml version="1.0" encoding="utf-8"?>
<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types"><Default Extension=".json" ContentType="application/json"/><Default Extension=".js" ContentType="application/javascript"/><Default Extension=".md" ContentType="text/markdown"/><Default Extension=".vsixmanifest" ContentType="text/xml"/></Types>
"""


def manifesto(pk):
    return f"""<?xml version="1.0" encoding="utf-8"?>
<PackageManifest Version="2.0.0" xmlns="http://schemas.microsoft.com/developer/vsx-schema/2011" xmlns:d="http://schemas.microsoft.com/developer/vsx-schema-design/2011">
  <Metadata>
    <Identity Language="en-US" Id="{escape(pk['name'])}" Version="{escape(pk['version'])}" Publisher="{escape(pk['publisher'])}"/>
    <DisplayName>{escape(pk['displayName'])}</DisplayName>
    <Description xml:space="preserve">{escape(pk['description'])}</Description>
    <Categories>Visualization</Categories>
    <Properties>
      <Property Id="Microsoft.VisualStudio.Code.Engine" Value="{escape(pk['engines']['vscode'])}"/>
      <Property Id="Microsoft.VisualStudio.Code.ExtensionKind" Value="workspace"/>
    </Properties>
  </Metadata>
  <Installation><InstallationTarget Id="Microsoft.VisualStudio.Code"/></Installation>
  <Dependencies/>
  <Assets>
    <Asset Type="Microsoft.VisualStudio.Code.Manifest" Path="extension/package.json" Addressable="true"/>
    <Asset Type="Microsoft.VisualStudio.Services.Content.Details" Path="extension/README.md" Addressable="true"/>
  </Assets>
</PackageManifest>
"""


def pacote(destino):
    with open(os.path.join(FONTE, "package.json"), encoding="utf-8") as f:
        pk = json.load(f)
    with zipfile.ZipFile(destino, "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr("[Content_Types].xml", TIPOS)
        z.writestr("extension.vsixmanifest", manifesto(pk))
        for nome in ("package.json", "extension.js", "README.md"):
            z.write(os.path.join(FONTE, nome), "extension/" + nome)
    return pk


def code(*args):
    exe = shutil.which("code") or shutil.which("code.cmd")
    if not exe:
        sys.exit("ERRO: comando `code` não encontrado. No VS Code: Ctrl+Shift+P → 'Shell Command: Install code command in PATH'.")
    r = subprocess.run([exe, *args], capture_output=True, text=True, encoding="utf-8", errors="replace")
    print((r.stdout + r.stderr).strip())
    return r.returncode


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("acao", choices=["pacote", "instalar", "remover"])
    ap.add_argument("destino", nargs="?")
    ap.add_argument("--pasta-extensoes")
    a = ap.parse_args()
    extra = ["--extensions-dir", a.pasta_extensoes] if a.pasta_extensoes else []
    if a.acao == "pacote":
        destino = a.destino or os.path.join(tempfile.gettempdir(), "cockpit-setup.vsix")
        pk = pacote(destino)
        print(f"OK: {destino} ({pk['publisher']}.{pk['name']} {pk['version']})")
        return 0
    if a.acao == "remover":
        return code(*extra, "--uninstall-extension", "ai-po-setup.cockpit-setup")
    with tempfile.TemporaryDirectory() as tmp:
        destino = os.path.join(tmp, "cockpit-setup.vsix")
        pacote(destino)
        rc = code(*extra, "--install-extension", destino, "--force")
    if rc == 0:
        print("Recarregue a janela do VS Code (Ctrl+Shift+P → 'Developer: Reload Window') e clique em 'cockpit' na barra de status.")
    return rc


if __name__ == "__main__":
    sys.exit(main())
