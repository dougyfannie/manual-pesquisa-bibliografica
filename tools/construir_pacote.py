#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# SPDX-License-Identifier: MIT
"""Monta o pacote público a partir das fontes do repositório.

Fontes (editar aqui):
  fonte/manual.md, fonte/guia_telegram.md, fonte/anexo_a_kit.md, fonte/estilo.css,
  COMO_COMECAR.md, kit_bibliografia_generico_v2/ e tools/gerar_planilha.py

Saídas (não editar à mão):
  pacote/  — arquivos distribuídos (MD, HTML, PDF, ZIP do kit, XLSX, auditoria)
  dist/manual_pesquisa_bibliografica_publico_v3.zip — o pacote inteiro em um ZIP

Requisitos: Python 3.9+, pandoc 3, openpyxl, pypdf e Google Chrome/Chromium
(para os PDFs). Uso:  python3 tools/construir_pacote.py [--sem-pdf]
"""

import argparse
import datetime
import json
import os
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import comum as C  # noqa: E402

INCLUIR = re.compile(r"^<!-- incluir: (?P<arq>\S+)(?P<opts>[^>]*)-->\s*$", re.M)
CERCA = re.compile(r"^(```|~~~)")


def deslocar_titulos(texto, nivel, sem_titulo):
    """Aumenta o nível dos títulos Markdown fora dos blocos de código."""
    saida, em_codigo, primeiro = [], False, True
    for linha in texto.splitlines():
        if CERCA.match(linha):
            em_codigo = not em_codigo
        elif not em_codigo and re.match(r"^#{1,6} ", linha):
            if sem_titulo and primeiro and linha.startswith("# "):
                primeiro = False
                continue
            linha = "#" * nivel + linha
        saida.append(linha)
    return "\n".join(saida).strip("\n") + "\n"


def resolver_inclusoes(texto):
    def troca(m):
        conteudo = (C.FONTE / m["arq"]).read_text(encoding="utf-8")
        opts = m["opts"].split()
        nivel = next((int(o.split("=")[1]) for o in opts if o.startswith("nivel=")), 0)
        return deslocar_titulos(conteudo, nivel, "sem-titulo" in opts)
    return INCLUIR.sub(troca, texto)


def separar_cabecalho(texto):
    m = re.match(r"^---\n(.*?)\n---\n", texto, re.S)
    meta = dict(re.findall(r'^(\w+): "?(.*?)"?$', m.group(1), re.M)) if m else {}
    return meta, texto[m.end():] if m else texto


def markdown_publico(texto):
    """Troca o cabeçalho YAML por título e subtítulo legíveis em qualquer editor."""
    meta, corpo = separar_cabecalho(texto)
    corpo = re.sub(r" \{\.unnumbered \.unlisted\}", "", corpo)
    if not meta:
        return corpo
    return f"# {meta['title']}\n\n**{meta['subtitle']}**\n\n" + corpo.lstrip("\n")


def pandoc_html(md, destino, titulo_rodape, toc, titulo):
    with tempfile.NamedTemporaryFile("w", suffix=".md", delete=False, encoding="utf-8") as tmp:
        tmp.write(md)
    cmd = ["pandoc", tmp.name, "-f", "markdown", "-t", "html5", "-s", "--embed-resources",
           "-c", str(C.FONTE / "estilo.css"), "--wrap=none", "-M", f"pagetitle={titulo}", "-o", str(destino)]
    if toc:
        cmd += ["--toc", "--toc-depth=1", "-M", "toc-title=Sumário"]
    subprocess.run(cmd, check=True)
    os.unlink(tmp.name)
    html = destino.read_text(encoding="utf-8")
    html = html.replace("MANUAL DE PESQUISA BIBLIOGRÁFICA", titulo_rodape)
    if toc:  # sumário depois da apresentação, antes da Seção 1
        nav = re.search(r'<nav id="TOC".*?</nav>\n', html, re.S)
        if nav:
            html = html.replace(nav.group(0), "")
            alvo = re.search(r'<h1 id="seção-1', html)
            html = html[:alvo.start()] + nav.group(0) + html[alvo.start():]
    html = re.sub(r"<table>", '<div class="tabela"><table>', html).replace("</table>", "</table></div>")
    destino.write_text(html, encoding="utf-8")


def localizar_chrome():
    candidatos = [
        os.environ.get("CHROME"),
        "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
        "/Applications/Chromium.app/Contents/MacOS/Chromium",
        shutil.which("google-chrome"), shutil.which("chromium"), shutil.which("chromium-browser"),
        r"C:\Program Files\Google\Chrome\Application\chrome.exe",
        r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
    ]
    return next((c for c in candidatos if c and pathlib.Path(c).exists()), None)


def html_para_pdf(chrome, html, pdf, titulo):
    with tempfile.TemporaryDirectory() as perfil:
        subprocess.run([chrome, "--headless", "--disable-gpu", "--no-pdf-header-footer",
                        f"--user-data-dir={perfil}", f"--print-to-pdf={pdf}", html.resolve().as_uri()],
                       check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    limpar_metadados_pdf(pdf, titulo)


def limpar_metadados_pdf(pdf, titulo):
    """Remove Creator/Producer (identificam navegador e sistema) e fixa as datas."""
    from pypdf import PdfReader, PdfWriter
    leitor = PdfReader(pdf)
    escritor = PdfWriter(clone_from=leitor)
    data = "D:" + C.DATA_EDICAO.strftime("%Y%m%d") + "120000Z"
    escritor.metadata = None
    escritor.add_metadata({"/Title": titulo, "/CreationDate": data, "/ModDate": data})
    with open(pdf, "wb") as f:
        escritor.write(f)


def montar_kit(data):
    """Regenera os exemplos do kit com o script atual e cria o ZIP."""
    exemplo = json.loads((C.KIT / "exemplo-dados.json").read_text(encoding="utf-8"))
    exemplo["meta"]["data"] = data.strftime("%d/%m/%Y")
    with tempfile.TemporaryDirectory() as tmp:
        entrada = pathlib.Path(tmp) / "exemplo-dados.json"
        entrada.write_text(json.dumps(exemplo, ensure_ascii=False), encoding="utf-8")
        subprocess.run([sys.executable, "-I", "gerar_bibliografia.py", str(entrada),
                        "-o", "exemplo-bibliografia.html", "--exportar-textos"],
                       cwd=C.KIT, check=True, stdout=subprocess.DEVNULL)
    arquivos = ["LEIA-ME.md", "LICENCA.txt", "PROMPT-MESTRE.md", "gerar_bibliografia.py", "fundir_json.py",
                "exemplo-dados.json", "exemplo-bibliografia.html", "exemplo-bibliografia_totais.md",
                "exemplo-bibliografia_totais-simplificada.md", "exemplo-bibliografia_totais-simplificada.txt"]
    C.criar_zip(C.PACOTE / C.NOME_KIT_ZIP, C.RAIZ, [f"{C.KIT.name}/{a}" for a in arquivos], data)


def main():
    ap = argparse.ArgumentParser(description="Monta o pacote público do manual.")
    ap.add_argument("--sem-pdf", action="store_true", help="não gera os PDFs (sem Chrome)")
    args = ap.parse_args()

    data = datetime.datetime.combine(C.DATA_EDICAO, datetime.time(12, 0))
    if C.PACOTE.exists():
        shutil.rmtree(C.PACOTE)
    C.PACOTE.mkdir()

    manual_fonte = resolver_inclusoes((C.FONTE / "manual.md").read_text(encoding="utf-8"))
    guia_fonte = (C.FONTE / "guia_telegram.md").read_text(encoding="utf-8")
    documentos = [
        (C.NOME_MANUAL, manual_fonte, "MANUAL DE PESQUISA BIBLIOGRÁFICA", True,
         "Manual prático de pesquisa e organização bibliográfica — edição pública v3"),
        (C.NOME_GUIA, guia_fonte, "COMO BAIXAR DOCUMENTOS DO TELEGRAM", False,
         "Como baixar documentos do Telegram passo a passo"),
    ]
    chrome = None if args.sem_pdf else localizar_chrome()
    if not args.sem_pdf and not chrome:
        sys.exit("ERRO: Chrome/Chromium não encontrado. Defina CHROME=/caminho ou use --sem-pdf.")

    for nome, md, rodape, toc, titulo in documentos:
        (C.PACOTE / f"{nome}.md").write_text(markdown_publico(md), encoding="utf-8")
        html = C.PACOTE / f"{nome}.html"
        pandoc_html(md, html, rodape, toc, titulo)
        if chrome:
            html_para_pdf(chrome, html, C.PACOTE / f"{nome}.pdf", titulo)
        print(f"OK · {nome} (.md, .html{', .pdf' if chrome else ''})")

    shutil.copyfile(C.FONTE / "anexo_a_kit.md", C.PACOTE / f"{C.NOME_ANEXO_A}.md")
    shutil.copyfile(C.RAIZ / "COMO_COMECAR.md", C.PACOTE / "COMO_COMECAR.md")
    shutil.copyfile(C.RAIZ / "LICENSE.md", C.PACOTE / "LICENCA.md")
    montar_kit(data)
    print(f"OK · {C.NOME_KIT_ZIP}")
    subprocess.run([sys.executable, str(C.RAIZ / "tools" / "gerar_planilha.py"),
                    str(C.PACOTE / C.NOME_PLANILHA)], check=True)

    r = subprocess.run([sys.executable, str(C.RAIZ / "tools" / "verificar_pacote.py")])
    if r.returncode:
        sys.exit("ERRO: a verificação do pacote falhou; o ZIP final não foi gerado.")

    pasta = C.NOME_PACOTE_ZIP.removesuffix(".zip")
    arquivos = sorted(p.name for p in C.PACOTE.iterdir() if p.is_file() and p.name != ".DS_Store")
    with tempfile.TemporaryDirectory() as tmp:
        destino = pathlib.Path(tmp) / pasta
        shutil.copytree(C.PACOTE, destino, ignore=shutil.ignore_patterns(".DS_Store"))
        C.criar_zip(C.DIST / C.NOME_PACOTE_ZIP, tmp, [f"{pasta}/{a}" for a in arquivos], data)
    print(f"OK · dist/{C.NOME_PACOTE_ZIP} ({len(arquivos)} arquivos)")


if __name__ == "__main__":
    main()
