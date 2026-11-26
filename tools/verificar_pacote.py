#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# SPDX-License-Identifier: MIT
"""Confere a privacidade e a coerência do pacote montado em `pacote/`.

Grava `pacote/auditoria_privacidade_v3.json` e termina com código 1 se houver erro.

Padrões privados adicionais (nomes, e-mails, organizações que não podem aparecer)
podem ser listados, um por linha, em `tools/padroes_privados.txt` — arquivo
ignorado pelo Git, para que a própria lista não seja publicada — ou na variável
de ambiente PADROES_PRIVADOS, separados por "|".

Uso:  python3 tools/verificar_pacote.py
"""

import argparse
import html
import json
import os
import pathlib
import re
import subprocess
import sys
import tempfile
import zipfile

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import comum as C  # noqa: E402

erros, avisos = [], []


def erro(msg):
    erros.append(msg)


# --------------------------------------------------------------------------- #
#  Extração de texto                                                          #
# --------------------------------------------------------------------------- #
def texto_pdf(caminho):
    from pypdf import PdfReader
    leitor = PdfReader(caminho)
    meta = {k: str(v) for k, v in (leitor.metadata or {}).items()}
    return "\n".join(p.extract_text() or "" for p in leitor.pages), meta


def textos_zip(caminho):
    with zipfile.ZipFile(caminho) as z:
        for nome in z.namelist():
            if "__MACOSX" in nome or nome.endswith(".DS_Store") or "__pycache__" in nome:
                erro(f"{caminho.name}: entrada indesejada no ZIP ({nome})")
            yield nome, z.read(nome).decode("utf-8", "replace")


def coletar():
    """Devolve {rótulo: texto} de todos os arquivos do pacote (inclusive dentro dos ZIPs)."""
    textos = {}
    for arq in sorted(C.PACOTE.iterdir()):
        if arq.name == C.NOME_AUDITORIA or not arq.is_file():
            continue
        if arq.suffix == ".pdf":
            texto, meta = texto_pdf(arq)
            textos[arq.name] = texto
            textos[arq.name + " (metadados)"] = json.dumps(meta, ensure_ascii=False)
            for campo in ("/Author", "/Creator", "/Producer"):
                if meta.get(campo):
                    erro(f"{arq.name}: metadado {campo} preenchido ({meta[campo][:40]}...)")
        elif arq.suffix in (".zip", ".xlsx"):
            for nome, texto in textos_zip(arq):
                textos[f"{arq.name}:{nome}"] = html.unescape(texto) if arq.suffix == ".xlsx" else texto
        else:
            textos[arq.name] = arq.read_text(encoding="utf-8")
    return textos


# --------------------------------------------------------------------------- #
#  Privacidade                                                                #
# --------------------------------------------------------------------------- #
def padroes_privados():
    lista = []
    arq = C.RAIZ / "tools" / "padroes_privados.txt"
    if arq.exists():
        lista += [l.strip() for l in arq.read_text(encoding="utf-8").splitlines()
                  if l.strip() and not l.startswith("#")]
    lista += [p for p in os.environ.get("PADROES_PRIVADOS", "").split("|") if p.strip()]
    return lista


GENERICOS = {
    "email": re.compile(r"[\w.+-]+@[\w-]+\.[\w.-]+"),
    "caminho_usuario": re.compile(r"(?:/Users/|/home/|[A-Za-z]:\\Users\\)(?!NOME\b)([A-Za-z0-9._-]+)"),
    "credencial_api_hash": re.compile(r"\b[0-9a-f]{32}\b"),
    "telefone": re.compile(r"\+\d{10,13}"),
}
PERMITIDOS = {
    "email": re.compile(r"@(example\.(org|com)|users\.noreply\.github\.com)$"),
    "telefone": re.compile(r"^\+5511999990000$"),
    "caminho_usuario": re.compile(r"^(Shared|Public)$"),
}


def verificar_privacidade(textos):
    privados = padroes_privados()
    if not privados:
        avisos.append("nenhum padrão privado configurado (tools/padroes_privados.txt); "
                      "apenas os padrões genéricos foram conferidos")
    relatorio = {}
    for rotulo, texto in textos.items():
        cont = {}
        for cat, rx in GENERICOS.items():
            achados = [m.group(0) for m in rx.finditer(texto)]
            if cat == "caminho_usuario":
                achados = [m.group(1) for m in rx.finditer(texto)]
            achados = [a for a in achados if not (cat in PERMITIDOS and PERMITIDOS[cat].search(a))]
            cont[cat] = len(achados)
            if achados:
                erro(f"{rotulo}: possível {cat}: {achados[0][:6]}…")
        n = sum(len(re.findall(re.escape(p), texto, re.I)) for p in privados)
        cont["padrao_privado"] = n
        if n:
            erro(f"{rotulo}: {n} ocorrência(s) de padrão privado")
        relatorio[rotulo] = cont
    return relatorio


# --------------------------------------------------------------------------- #
#  Coerência                                                                  #
# --------------------------------------------------------------------------- #
def titulos(md):
    em_codigo, lista = False, []
    for linha in md.splitlines():
        if linha.startswith(("```", "~~~")):
            em_codigo = not em_codigo
        elif not em_codigo and re.match(r"^#{1,6} ", linha):
            lista.append(linha)
    return lista


def verificar_referencias_cruzadas(manual):
    tit = titulos(manual)
    secoes = {m.group(1) for t in tit if (m := re.match(r"^# Seção (\d+) —", t))}
    subsecoes = {m.group(1) for t in tit if (m := re.match(r"^## (\d+\.\d+)\. ", t))}
    anexos = {m.group(1) for t in tit if (m := re.match(r"^# Anexo ([A-Z]) —", t))}
    anexo_sub = {m.group(1) for t in tit if (m := re.match(r"^## ([A-Z]\.\d+)\. ", t))}
    for n in range(1, 18):
        if str(n) not in secoes:
            erro(f"manual: falta a Seção {n}")
    corpo = "\n".join(l for l in manual.splitlines() if not l.startswith("#"))
    for m in re.finditer(r"Seç(?:ão|ões) (\d+)(?:\.(\d+))?", corpo):
        if m.group(2):
            if f"{m.group(1)}.{m.group(2)}" not in subsecoes:
                erro(f"manual: referência a Seção {m.group(1)}.{m.group(2)}, que não existe")
        elif m.group(1) not in secoes:
            erro(f"manual: referência a Seção {m.group(1)}, que não existe")
    for m in re.finditer(r"Anexo ([A-Z])\b", corpo):
        if m.group(1) not in anexos:
            erro(f"manual: referência ao Anexo {m.group(1)}, que não existe")
    for m in re.finditer(r"seç(?:ão|ões) ([A-Z]\.\d+)", corpo):
        if m.group(1) not in anexo_sub:
            erro(f"manual: referência à seção {m.group(1)} do anexo, que não existe")
    # numeração das subseções segue a seção
    atual = None
    for t in tit:
        if m := re.match(r"^# Seção (\d+) —", t):
            atual = m.group(1)
        elif (m := re.match(r"^## (\d+)\.\d+\. ", t)) and m.group(1) != atual:
            erro(f"manual: subseção fora de ordem: {t}")


def verificar_coerencia(textos):
    manual = textos[f"{C.NOME_MANUAL}.md"]
    guia = textos[f"{C.NOME_GUIA}.md"]
    anexo = textos[f"{C.NOME_ANEXO_A}.md"]
    comecar = textos["COMO_COMECAR.md"]
    leia = textos[f"{C.NOME_KIT_ZIP}:{C.KIT.name}/LEIA-ME.md"]

    verificar_referencias_cruzadas(manual)

    # Guia do Telegram e Anexo A idênticos dentro do manual
    from construir_pacote import deslocar_titulos
    esperado = deslocar_titulos(guia, 1, True).strip()
    if re.sub(r"\s+", " ", esperado) not in re.sub(r"\s+", " ", manual):
        erro("o guia do Telegram dentro do manual difere do guia independente")
    if re.sub(r"\s+", " ", anexo.strip()) not in re.sub(r"\s+", " ", manual):
        erro("o Anexo A dentro do manual difere do arquivo separado")

    # Restos de rascunho
    for rotulo in (f"{C.NOME_MANUAL}.md", f"{C.NOME_GUIA}.md", "COMO_COMECAR.md"):
        for rx in (r"(?i)Próxima seção", r"(?i)Tela \d+\.\d", r"\bTODO\b|\bFIXME\b", r"(?i)sandbox:",
                   r"(?i)\(conferir\)"):
            if re.search(rx, textos[rotulo]):
                erro(f"{rotulo}: resto de rascunho ou referência antiga ({rx})")

    # Telegram File Downloader: sempre o mesmo repositório e a mesma versão
    for rotulo in (f"{C.NOME_MANUAL}.md", f"{C.NOME_GUIA}.md", "COMO_COMECAR.md"):
        t = textos[rotulo]
        for dono in re.findall(r"github\.com/([\w-]+)/telegram-file-downloader", t):
            if dono != "dougyfannie":
                erro(f"{rotulo}: repositório do Telegram File Downloader de outro dono ({dono})")
        for v in set(re.findall(r"\bv1\.\d+\.\d+\b", t)):
            if v != C.VERSAO_TFD:
                erro(f"{rotulo}: versão {v} do Telegram File Downloader (esperado {C.VERSAO_TFD})")
        if "Windows" not in t or "macOS" not in t or "Linux" not in t:
            erro(f"{rotulo}: não cobre Windows, macOS e Linux")

    # Status e acessos: planilha, manual e kit
    xlsx = "\n".join(v for k, v in textos.items() if k.startswith(C.NOME_PLANILHA))
    if '"' + ",".join(C.STATUS) + '"' not in xlsx.replace("&quot;", '"'):
        erro("planilha: a lista de status difere da do manual")
    if '"' + ",".join(C.ACESSOS_PLANILHA) + '"' not in xlsx.replace("&quot;", '"'):
        erro("planilha: a lista de Acesso Original difere dos valores do kit")
    if "autoFilter" not in xlsx:
        erro("planilha: filtros do cabeçalho ausentes")
    for s in C.STATUS:
        for rotulo, t in (("manual", manual), ("COMO_COMECAR", comecar), ("LEIA-ME", leia)):
            if s not in t:
                erro(f"{rotulo}: status '{s}' não mencionado")
    for a in C.ACESSOS_PLANILHA[1:]:
        if f"**{a}**" not in manual:
            erro(f"manual (2.2): valor de Acesso Original '{a}' não documentado")

    # Conteúdo do ZIP do kit documentado no manual, no Anexo A e no LEIA-ME
    with zipfile.ZipFile(C.PACOTE / C.NOME_KIT_ZIP) as z:
        nomes = [n.split("/", 1)[1] for n in z.namelist()]
        pastas = {n.split("/", 1)[0] for n in z.namelist()}
    if pastas != {C.KIT.name}:
        erro(f"kit: o ZIP deve ter uma única pasta {C.KIT.name}/ (tem {sorted(pastas)})")
    for n in nomes:
        base = re.sub(r"(_totais-simplificada)\.(md|txt)$", r"\1", n)
        for rotulo, t in (("manual", manual), ("Anexo A", anexo), ("LEIA-ME", leia)):
            if n not in t and base not in t:
                erro(f"{rotulo}: arquivo do kit não documentado ({n})")

    # Arquivos do pacote mencionados no manual e no COMO_COMECAR
    for arq in C.PACOTE.iterdir():
        base = arq.stem if arq.suffix in (".pdf", ".html", ".md") else arq.name
        if arq.name in (".DS_Store",):
            continue
        for rotulo, t in (("manual", manual), ("COMO_COMECAR", comecar)):
            if base not in t and not (rotulo == "COMO_COMECAR" and arq.name == "COMO_COMECAR.md"):
                erro(f"{rotulo}: arquivo do pacote não mencionado ({arq.name})")


def testar_kit():
    """Executa o kit do ZIP, como o leitor faria, e confere a saída."""
    with tempfile.TemporaryDirectory() as tmp:
        with zipfile.ZipFile(C.PACOTE / C.NOME_KIT_ZIP) as z:
            z.extractall(tmp)
        pasta = pathlib.Path(tmp) / C.KIT.name
        r = subprocess.run([sys.executable, "-I", "gerar_bibliografia.py", "exemplo-dados.json",
                            "-o", "exemplo.html", "--exportar-textos"],
                           cwd=pasta, capture_output=True, text=True)
        if r.returncode or not r.stdout.startswith("OK · 3 referências") or "Arquivos criados (4)" not in r.stdout:
            erro(f"kit: o teste do manual não produziu a saída esperada: {r.stdout or r.stderr}")
        if r.stderr.strip():
            erro(f"kit: o exemplo gera avisos: {r.stderr.strip()}")
        simples = (pasta / "exemplo_totais-simplificada.txt").read_text(encoding="utf-8")
        if simples != (pasta / "exemplo-bibliografia_totais-simplificada.txt").read_text(encoding="utf-8"):
            erro("kit: os exemplos do ZIP estão desatualizados em relação ao script")
        r = subprocess.run([sys.executable, "-I", "gerar_bibliografia.py", "--esquema", "-o", "molde.json"],
                           cwd=pasta, capture_output=True, text=True)
        molde = json.loads((pasta / "molde.json").read_text(encoding="utf-8"))
        if set(molde["referencias"][0]) != {"sk", "y", "lang", "cat", "acc", "md", "note", "vlang", "he"}:
            erro("kit: o molde do --esquema não tem os nove campos documentados")
        r = subprocess.run([sys.executable, "-I", "fundir_json.py", "exemplo-dados.json", "exemplo-dados.json",
                            "-o", "fusao.json"], cwd=pasta, capture_output=True, text=True)
        if r.returncode or len(json.loads((pasta / "fusao.json").read_text())["referencias"]) != 3:
            erro(f"kit: fundir_json.py não deduplicou o exemplo: {r.stdout or r.stderr}")
        antes = (pasta / "fusao.json").read_bytes()
        r = subprocess.run([sys.executable, "-I", "fundir_json.py", "exemplo-dados.json",
                            "-o", "fusao.json"], cwd=pasta, capture_output=True, text=True)
        if r.returncode == 0 or (pasta / "fusao.json").read_bytes() != antes:
            erro("kit: fundir_json.py substituiu um arquivo de saída existente sem --substituir")


def main():
    argparse.ArgumentParser(
        prog="verificar_pacote.py",
        description=__doc__.split("\n\n")[0],
        epilog=("Grava pacote/" + C.NOME_AUDITORIA + " e termina com código 1 se houver erro. "
                "Padrões privados: tools/padroes_privados.txt (fora do Git) "
                "ou a variável de ambiente PADROES_PRIVADOS, separados por \"|\"."),
    ).parse_args()
    if not C.PACOTE.exists():
        sys.exit("ERRO: pasta pacote/ inexistente; rode tools/construir_pacote.py")
    textos = coletar()
    relatorio = verificar_privacidade(textos)
    verificar_coerencia(textos)
    testar_kit()

    auditoria = {
        "edicao": C.EDICAO,
        "data": C.DATA_EDICAO.isoformat(),
        "padroes_no_texto": relatorio,
        "verificacoes_de_coerencia": [
            "referências cruzadas a seções e anexos existentes",
            "guia do Telegram e Anexo A idênticos dentro do manual e nos arquivos separados",
            "repositório dougyfannie/telegram-file-downloader e versão v1.3.0 em todos os documentos",
            "instruções para Windows, macOS e Linux",
            "status e valores de Acesso Original iguais na planilha, no manual e no kit",
            "arquivos do kit e do pacote documentados",
            "kit executado a partir do ZIP, como descrito no manual",
            "metadados de autoria e de software removidos dos PDFs",
        ],
        "erros": erros,
        "arquivos_de_sessao_incluidos": False,
        "observacao": "Verificação automática por padrões conhecidos; não equivale a auditoria forense.",
    }
    if not erros:
        (C.PACOTE / C.NOME_AUDITORIA).write_text(
            json.dumps(auditoria, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    for a in avisos:
        print(f"Aviso: {a}")
    if erros:
        print(f"FALHOU · {len(erros)} problema(s):")
        for e in erros:
            print(f"  - {e}")
        sys.exit(1)
    print(f"OK · verificação concluída ({len(relatorio)} itens examinados) -> pacote/{C.NOME_AUDITORIA}")


if __name__ == "__main__":
    main()
