# -*- coding: utf-8 -*-
# SPDX-License-Identifier: MIT
"""Constantes e utilitários compartilhados pelas ferramentas de montagem do pacote.

Os valores de acesso e de idioma vêm do próprio `gerar_bibliografia.py`, para que
kit, planilha e manual usem sempre a mesma lista.
"""

import datetime
import importlib.util
import pathlib
import re
import zipfile

RAIZ = pathlib.Path(__file__).resolve().parent.parent
FONTE = RAIZ / "fonte"
KIT = RAIZ / "kit_bibliografia_generico_v2"
PACOTE = RAIZ / "pacote"
DIST = RAIZ / "dist"

EDICAO = "v3"
DATA_EDICAO = datetime.date(2026, 11, 26)
VERSAO_TFD = "v1.3.0"
REPO_TFD = "https://github.com/dougyfannie/telegram-file-downloader"

NOME_MANUAL = f"Manual_Pesquisa_Bibliografica_Edicao_Publica_{EDICAO}"
NOME_GUIA = "Como_baixar_documentos_do_Telegram_passo_a_passo"
NOME_ANEXO_A = "Anexo_A_Guia_Detalhado_Kit_Bibliografico"
NOME_KIT_ZIP = "kit_bibliografia_generico_v2.zip"
NOME_PLANILHA = "modelo-controle-bibliografico.xlsx"
NOME_AUDITORIA = f"auditoria_privacidade_{EDICAO}.json"
NOME_PACOTE_ZIP = f"manual_pesquisa_bibliografica_publico_{EDICAO}.zip"

STATUS = ["Indefinido", "Não encontrado", "Encontrado", "Baixado", "Indisponível"]


def carregar_kit():
    spec = importlib.util.spec_from_file_location("gerar_bibliografia", KIT / "gerar_bibliografia.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


_kit = carregar_kit()
LINGUAS = list(_kit.LINGUAS)
ACESSOS_KIT = list(_kit.ACESSOS)  # aberto, parcial, fechado, impresso
ACESSOS_PLANILHA = ["Indefinido"] + [a.capitalize() for a in ACESSOS_KIT]


def zip_deterministico(caminho, data):
    """Regrava um ZIP (ou XLSX) com datas fixas, para que a montagem seja reproduzível."""
    caminho = pathlib.Path(caminho)
    with zipfile.ZipFile(caminho) as z:
        itens = [(i.filename, z.read(i.filename)) for i in z.infolist()]
    carimbo = data.strftime("%Y-%m-%dT%H:%M:%SZ")
    with zipfile.ZipFile(caminho, "w", zipfile.ZIP_DEFLATED) as z:
        for nome, dados in itens:
            if nome == "docProps/core.xml":
                texto = dados.decode("utf-8")
                texto = re.sub(r"(<dcterms:(?:created|modified)[^>]*>)[^<]*(<)", rf"\g<1>{carimbo}\g<2>", texto)
                dados = texto.encode("utf-8")
            info = zipfile.ZipInfo(nome, date_time=data.timetuple()[:6])
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o644 << 16
            z.writestr(info, dados)


def criar_zip(destino, raiz, arquivos, data):
    """Cria um ZIP determinístico com `arquivos` (caminhos relativos a `raiz`)."""
    destino = pathlib.Path(destino)
    destino.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(destino, "w", zipfile.ZIP_DEFLATED) as z:
        for rel in sorted(arquivos):
            info = zipfile.ZipInfo(str(rel).replace("\\", "/"), date_time=data.timetuple()[:6])
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o644 << 16
            z.writestr(info, (pathlib.Path(raiz) / rel).read_bytes())
