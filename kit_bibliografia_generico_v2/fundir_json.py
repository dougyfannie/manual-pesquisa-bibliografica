#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# SPDX-License-Identifier: MIT
"""Junta dois ou mais JSONs do Kit Bibliográfico em um só (rodadas de revisão).

Mantém o bloco "meta" do primeiro arquivo, acrescenta as referências dos demais
e descarta repetições cujo campo "md" seja igual depois de ignorar itálicos,
espaços extras e maiúsculas/minúsculas. A mesma obra escrita de formas
diferentes continua duplicada: revise-a na aba Resultados totais do HTML.
Não altera os arquivos de entrada e não substitui um arquivo de saída que já
exista, a menos que se acrescente --substituir.

Uso (no Windows, troque "python3" por "py -3"):
    python3 fundir_json.py dados_r2.json novos_r3.json -o dados.json
    python3 fundir_json.py dados_r2.json novos_r3.json -o dados.json --sem-nao-confirmados
    python3 fundir_json.py dados_r2.json novos_r3.json -o dados.json --substituir
"""

import argparse, json, pathlib, re, sys


def chave(md):
    s = re.sub(r"<[^>]*>|\*", "", str(md or ""))
    return re.sub(r"\s+", " ", s).strip().casefold()


def ler(caminho):
    arq = pathlib.Path(caminho)
    if not arq.is_file():
        sys.exit(f"ERRO: arquivo '{caminho}' não encontrado.")
    try:
        dados = json.loads(arq.read_text(encoding="utf-8-sig"))
    except (UnicodeDecodeError, json.JSONDecodeError) as e:
        sys.exit(f"ERRO: '{caminho}' não é um JSON válido em UTF-8 ({e}). "
                 "Apague o que estiver fora das chaves { } e salve em UTF-8.")
    if not isinstance(dados.get("referencias"), list):
        sys.exit(f'ERRO: \'{caminho}\' não tem a lista "referencias".')
    return dados


def nao_confirmado(ref):
    return "NÃO CONFIRMADO" in str(ref.get("note") or "").upper()


def main():
    ap = argparse.ArgumentParser(description="Junta JSONs do Kit Bibliográfico sem repetir referências.")
    ap.add_argument("entradas", nargs="+", help="arquivos JSON, na ordem de prioridade")
    ap.add_argument("-o", "--saida", required=True, help="arquivo JSON resultante (ex.: dados.json)")
    ap.add_argument("--sem-nao-confirmados", action="store_true",
                    help='deixa de fora as referências com "NÃO CONFIRMADO" em note')
    ap.add_argument("--substituir", action="store_true",
                    help="permite substituir o arquivo de saída, se ele já existir")
    args = ap.parse_args()

    saida = pathlib.Path(args.saida)
    if any(saida.resolve() == pathlib.Path(e).resolve() for e in args.entradas):
        sys.exit("ERRO: o arquivo de saída não pode ser um dos arquivos de entrada.")
    if saida.exists() and not args.substituir:
        sys.exit(f"ERRO: '{saida}' já existe e não foi alterado. "
                 "Escolha outro nome ou acrescente --substituir.")

    base = ler(args.entradas[0])
    resultado = {"meta": base.get("meta", {}), "referencias": []}
    vistas, repetidas, excluidas = set(), 0, 0
    for caminho in args.entradas:
        for ref in ler(caminho)["referencias"]:
            if args.sem_nao_confirmados and nao_confirmado(ref):
                excluidas += 1
                continue
            k = chave(ref.get("md"))
            if k and k in vistas:
                repetidas += 1
                continue
            vistas.add(k)
            resultado["referencias"].append(ref)

    saida.write_text(json.dumps(resultado, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    pendentes = sum(nao_confirmado(r) for r in resultado["referencias"])
    print(f"OK · {len(resultado['referencias'])} referências em {saida}")
    print(f"  repetições descartadas: {repetidas}")
    if args.sem_nao_confirmados:
        print(f"  NÃO CONFIRMADO deixadas de fora: {excluidas}")
    elif pendentes:
        print(f"  Atenção: {pendentes} referência(s) ainda marcada(s) como NÃO CONFIRMADO.")


if __name__ == "__main__":
    main()
