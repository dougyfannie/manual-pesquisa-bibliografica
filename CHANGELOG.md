# Registro de mudanças

## Correções do kit e das ferramentas (26/11/2026)

- `fundir_json.py`: não substitui mais um arquivo de saída que já exista; para isso, acrescente `--substituir` (o mesmo comportamento do `--esquema` do `gerar_bibliografia.py`). Antes, um `dados.json` corrigido à mão podia ser apagado sem aviso.
- `tools/verificar_pacote.py`: `--help` mostra a ajuda; antes, a opção era ignorada e a verificação rodava, regravando a auditoria.
- O verificador passou a testar que a fusão não substitui uma saída existente.

## Licenças (26/11/2026)

- Textos e documentos sob CC BY 4.0; código do kit e de `tools/` sob MIT (`LICENSE.md` e `LICENSES/`).
- `LICENCA.md` no pacote e `LICENCA.txt` no ZIP do kit; identificadores SPDX nos scripts.

## Edição pública v3 — revisão de consolidação (26/11/2026)

Primeira publicação no repositório. Esta revisão parte do pacote `manual_pesquisa_bibliografica_publico_v3` e corrige lacunas e inconsistências entre o manual, o kit, a planilha e o guia do Telegram.

### Manual

- Instruções para **Windows, macOS e Linux** em todas as etapas com terminal: instalação do Python e do Git, kit, Telegram File Downloader, OCR, organização de arquivos, hashes e backups.
- Numeração uniforme (`Seção N` e `N.M.`), Anexo A (kit) e Anexo B (checklist), mapa do manual e tabela com o conteúdo do pacote.
- Removidos restos de rascunho: “Próximas telas do tutorial”, notas “Próxima seção” e observações editoriais internas.
- Sci-Hub tratado em um só lugar (11.5), com DOI ou Stable URL do JSTOR; Internet Archive Scholar e Wayback Machine incluídos no diretório de fontes; Grok incluído entre as IAs.
- Nova Seção 4.2: como adaptar a consulta `"SOBRENOME" AND "PALAVRAS DO TÍTULO"` a cada plataforma, inclusive ao Telegram File Downloader.
- Seção 6 relaciona cada modalidade de acesso aos valores da planilha.
- Seção 8: modalidades de empréstimo do Internet Archive (1 hora, 14 dias, leitores LCP).
- Seção 9.2: lista de IDs pronta para o aplicativo; campos ausentes sinalizados de forma uniforme.
- Seção 15: comandos de terminal para criar as pastas, trazer os arquivos de Downloads, renomear e mover (Windows, macOS e Linux) e envio para Google Drive, OneDrive ou Dropbox com cópia do link.
- Seção 16: instalação do OCRmyPDF e dos idiomas do Tesseract nos três sistemas e diagnóstico com `pdffonts`.
- Correção dos exemplos com barras invertidas duplicadas nos caminhos do Windows.

### Guia do Telegram File Downloader (v1.3.0)

- Instalação com ambiente virtual nos três sistemas e clonagem direta da tag `v1.3.0`.
- Corrigida a instalação das dependências: o `requirements.txt` da v1.3.0 inclui o pacote `pdftotext`, que exige compilação e costuma falhar (sempre no Windows), embora o código só importe Telethon e tqdm.
- Ferramentas de OCR no Windows (Tesseract, Ghostscript, Poppler e PATH).
- Mensagens de autenticação em inglês (Telethon), o que fica salvo em `config.json` e como encerrar a sessão.
- Busca: acentos contam, `p` para pular só no macOS e no Linux, `sair` encerra em qualquer campo.

### Kit Bibliográfico v2

- `gerar_bibliografia.py`: respeita o campo `he`; `--esquema` grava o molde com os nove campos em `-o dados.json`, sem substituir arquivos, o que evita o UTF-16 do PowerShell; ordem de categorias igual no HTML e nas exportações, incluindo Livro, Tese e Dissertação; lê JSON com BOM; ignora cercas de código com aviso; mensagens de erro em português; avisos para `lang` e `acc` fora do previsto, `md` vazio e `NÃO CONFIRMADO`; data igual no HTML e no Markdown; lista os quatro arquivos criados.
- Novo `fundir_json.py`, que substitui o comando de uma linha da fusão de rodadas.
- Exemplos corrigidos segundo a ABNT (destaque no periódico e no livro, não no título do artigo e do capítulo).
- `LEIA-ME.md` e Anexo A atualizados (removidas a menção ao sufixo “\_1” e a divergência entre “v2” e “v2.1”).

### Planilha

- Gerada por script a partir das mesmas listas do kit; filtros do cabeçalho ativados (as instruções já os mencionavam).
- **Acesso Original** com os mesmos valores do kit: Indefinido, Aberto, Parcial, Fechado e Impresso.
- 500 linhas preparadas (as instruções diziam 200); exemplos com nomes de arquivo no padrão da Seção 15 e links fictícios em `example.org`; um exemplo de obra por assinatura.
- Removida a menção ao “modelo analisado”.

### Pacote

- `COMO_COMECAR.md` agora cita apenas arquivos que estão no pacote (antes indicava versões `.md` e `.html` ausentes).
- Metadados de autoria e de software removidos dos PDFs e da planilha; ZIPs com datas fixas.
- Auditoria de privacidade e coerência gerada automaticamente a cada montagem.
