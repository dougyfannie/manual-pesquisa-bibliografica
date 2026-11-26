#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# SPDX-License-Identifier: MIT
"""Gera a planilha-modelo `modelo-controle-bibliografico.xlsx` (Seção 2 do manual).

Status, valores de acesso e colunas vêm de constantes únicas, as mesmas que o
verificador do pacote confere no manual e no kit.

Uso:  python3 tools/gerar_planilha.py pacote/modelo-controle-bibliografico.xlsx
"""

import datetime
import pathlib
import sys

from openpyxl import Workbook
from openpyxl.formatting.rule import FormulaRule
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.worksheet.datavalidation import DataValidation

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from comum import ACESSOS_PLANILHA, DATA_EDICAO, STATUS, zip_deterministico  # noqa: E402

LINHAS = 500  # linhas preparadas (2 a 501)
ULTIMA = LINHAS + 1

COLUNAS = [
    ("Autor (sobrenome)", 25), ("Título (obra)", 52), ("Ano", 11), ("Status", 21),
    ("Arquivo Local", 55), ("Link Remoto / Busca", 38), ("Referência Completa (ABNT)", 70),
    ("Tipo", 20), ("Língua", 23), ("Acesso Original", 19), ("Observações", 54),
]

CORES_STATUS = {
    "Indefinido": "EDEDED", "Não encontrado": "F8CBAD", "Encontrado": "FFE699",
    "Baixado": "C6EFCE", "Indisponível": "D9D2E9",
}

EXEMPLOS = [
    ("AUTOR A", "Obra demonstrativa de pesquisa", 2021, "Indefinido", None, None,
     "AUTOR A. Obra demonstrativa de pesquisa. Cidade Exemplo: Editora Fictícia, 2021.",
     "Livro", "Português", "Indefinido", "EXEMPLO FICTÍCIO: busca ainda não iniciada."),
    ("AUTOR B", "Artigo demonstrativo sobre o tema", 2022, "Não encontrado", None,
     "Busca: Google Acadêmico e JSTOR, 26/11/2026",
     "AUTOR B. Artigo demonstrativo sobre o tema. Revista Fictícia, v. 1, n. 2, p. 1-10, 2022.",
     "Artigo", "Inglês", "Fechado", "EXEMPLO FICTÍCIO: nenhuma versão localizada; tentar Unpaywall."),
    ("AUTOR C", "Tese demonstrativa", 2023, "Encontrado", None,
     "https://repositorio.example.org/handle/0000/0001",
     "AUTOR C. Tese demonstrativa. Tese (Doutorado) – Universidade Fictícia, Cidade Exemplo, 2023.",
     "Tese", "Português", "Aberto", "EXEMPLO FICTÍCIO: texto localizado, download ainda não feito."),
    ("AUTOR D", "Livro demonstrativo já obtido", 2020, "Baixado",
     "01_Livros/AutorD_2020_Livro-demonstrativo.pdf", "https://acervo.example.org/details/0002",
     "AUTOR D. Livro demonstrativo já obtido. Cidade Exemplo: Editora Fictícia, 2020.",
     "Livro", "Espanhol", "Aberto", "EXEMPLO FICTÍCIO: PDF conferido; OCR pesquisável."),
    ("AUTOR E", "Dissertação demonstrativa", 2019, "Indisponível", None,
     "https://catalogo.example.org/registro/0003",
     "AUTOR E. Dissertação demonstrativa. Dissertação (Mestrado) – Universidade Fictícia, 2019.",
     "Dissertação", "Francês", "Impresso", "EXEMPLO FICTÍCIO: apenas exemplar impresso, sem acesso possível."),
    ("AUTOR F", "Livro demonstrativo por assinatura", 2024, "Encontrado", None,
     "https://leitura.example.org/livro/0004",
     "AUTOR F. Livro demonstrativo por assinatura. Cidade Exemplo: Editora Fictícia, 2024.",
     "Livro", "Inglês", "Fechado", "EXEMPLO FICTÍCIO: consulta por assinatura; arquivo independente não baixado."),
]

INSTRUCOES = [
    ("1. CADASTRO", "Na aba 'Controle bibliográfico', registre uma publicação por linha. Preencha pelo menos Autor, Título e Ano, quando conhecidos."),
    ("2. REFERÊNCIA", "Copie para a coluna G a referência revisada (padrão ABNT), por exemplo da lista simples gerada pelo Kit Bibliográfico. A transferência é manual: o kit não importa dados para a planilha."),
    ("3. STATUS", "Na coluna D, escolha um dos cinco status da lista: " + ", ".join(STATUS) + ". Não digite variantes."),
    ("4. FONTES", "Na coluna F, cole a URL da página, do catálogo, o DOI ou a Stable URL. Na coluna J, escolha a condição editorial: " + ", ".join(ACESSOS_PLANILHA) + ". Assinatura ou acesso institucional vão em Observações."),
    ("5. ARQUIVO LOCAL", "Quando o download autorizado estiver concluído e conferido, preencha a coluna E com o nome real do arquivo (de preferência com a pasta, ex.: 02_Artigos/Silva_2021_Titulo.pdf) e mude o status para 'Baixado'."),
    ("6. FILTROS", f"Use as setas do cabeçalho para filtrar por status, idioma, tipo, ano ou autor. A aba principal tem {LINHAS} linhas preparadas (2 a {ULTIMA}) com listas suspensas."),
    ("7. RESUMO", "As células M1:N9 da aba principal mostram totais automáticos por status, considerando as linhas com título preenchido. 'Total de pendências' soma tudo o que não está 'Baixado'."),
    ("8. EXEMPLOS", "A aba 'Exemplos fictícios' demonstra o preenchimento de cada status, sem registros reais nem vínculo com qualquer pesquisador."),
    ("9. SEGURANÇA", "Revise as referências fornecidas por IAs antes de registrar ou baixar arquivos. Prefira acesso aberto, institucional ou autorizado."),
    ("10. COMPARTILHAMENTO", "Antes de compartilhar, salve uma cópia e confira se ela não contém dados pessoais, caminhos do seu computador ou links privados."),
]

CABECALHO = Font(bold=True, color="FFFFFF")
FUNDO_CABECALHO = PatternFill("solid", fgColor="1F4E78")
QUEBRA = Alignment(wrap_text=True, vertical="top")


def preparar_aba(ws, ultima_linha):
    for i, (titulo, largura) in enumerate(COLUNAS, 1):
        c = ws.cell(row=1, column=i, value=titulo)
        c.font, c.fill = CABECALHO, FUNDO_CABECALHO
        c.alignment = Alignment(vertical="center", wrap_text=True)
        ws.column_dimensions[c.column_letter].width = largura
    ws.freeze_panes = "A2"
    ws.auto_filter.ref = f"A1:K{ultima_linha}"
    for status, cor in CORES_STATUS.items():
        ws.conditional_formatting.add(
            f"D2:D{ultima_linha}",
            FormulaRule(formula=[f'$D2="{status}"'], fill=PatternFill("solid", fgColor=cor)))


def validacoes(ws, ultima_linha):
    dv_status = DataValidation(type="list", formula1='"' + ",".join(STATUS) + '"', allow_blank=True,
                               showErrorMessage=True, errorTitle="Status",
                               error="Escolha um dos cinco status da lista.")
    dv_acesso = DataValidation(type="list", formula1='"' + ",".join(ACESSOS_PLANILHA) + '"', allow_blank=True,
                               showErrorMessage=True, errorTitle="Acesso Original",
                               error="Escolha um valor da lista; detalhes vão em Observações.")
    ws.add_data_validation(dv_status)
    ws.add_data_validation(dv_acesso)
    dv_status.add(f"D2:D{ultima_linha}")
    dv_acesso.add(f"J2:J{ultima_linha}")


def main(destino):
    wb = Workbook()
    ws = wb.active
    ws.title = "Controle bibliográfico"
    preparar_aba(ws, ULTIMA)
    validacoes(ws, ULTIMA)

    ws.column_dimensions["M"].width = 30
    ws.column_dimensions["N"].width = 17
    resumo = [("CONTROLE GERAL", "TOTAL"), ("Referências cadastradas", f"=COUNTA(B2:B{ULTIMA})")]
    resumo += [(s, f'=COUNTIFS(B2:B{ULTIMA},"<>",D2:D{ULTIMA},"{s}")') for s in STATUS]
    resumo += [("Sem status", f'=COUNTIFS(B2:B{ULTIMA},"<>",D2:D{ULTIMA},"")')]
    linha_baixado = 3 + STATUS.index("Baixado")
    resumo += [("Total de pendências", f"=N2-N{linha_baixado}")]
    for i, (rotulo, valor) in enumerate(resumo, 1):
        ws.cell(row=i, column=13, value=rotulo)
        ws.cell(row=i, column=14, value=valor)
    for col in (13, 14):
        ws.cell(row=1, column=col).font = CABECALHO
        ws.cell(row=1, column=col).fill = FUNDO_CABECALHO
    ws.cell(row=len(resumo), column=13).font = Font(bold=True)

    ex = wb.create_sheet("Exemplos fictícios")
    preparar_aba(ex, len(EXEMPLOS) + 1)
    for r, linha in enumerate(EXEMPLOS, 2):
        for c, valor in enumerate(linha, 1):
            ex.cell(row=r, column=c, value=valor).alignment = QUEBRA

    ins = wb.create_sheet("Instruções")
    ins.column_dimensions["A"].width = 24
    ins.column_dimensions["B"].width = 110
    t = ins.cell(row=1, column=1, value="CONTROLE BIBLIOGRÁFICO — GUIA RÁPIDO")
    t.font, t.fill = CABECALHO, FUNDO_CABECALHO
    ins.cell(row=1, column=2).fill = FUNDO_CABECALHO
    ins.freeze_panes = "A2"
    for r, (rotulo, texto) in enumerate(INSTRUCOES, 2):
        ins.cell(row=r, column=1, value=rotulo).font = Font(bold=True)
        ins.cell(row=r, column=2, value=texto).alignment = QUEBRA

    data = datetime.datetime.combine(DATA_EDICAO, datetime.time(12, 0))
    p = wb.properties
    p.creator, p.lastModifiedBy = "", ""
    p.title = "Modelo de controle bibliográfico"
    p.created = p.modified = data

    destino = pathlib.Path(destino)
    destino.parent.mkdir(parents=True, exist_ok=True)
    wb.save(destino)
    zip_deterministico(destino, data)  # remove datas variáveis do XLSX
    print(f"OK · planilha gerada em {destino}")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "pacote/modelo-controle-bibliografico.xlsx")
