# Manual de pesquisa e organização bibliográfica

Manual prático, em português do Brasil, para localizar, registrar, obter de forma autorizada, organizar e preservar publicações acadêmicas: livros, capítulos, artigos, teses e dissertações. Acompanha um **Kit Bibliográfico** (prompt para IA e scripts Python que geram a bibliografia), uma **planilha-modelo** de controle e um **guia do Telegram File Downloader**. Todas as instruções valem para **Windows, macOS e Linux**.

## Para quem vai usar

Baixe o pacote pronto, com todos os arquivos, na página da versão mais recente:

- **[Releases → Edição pública v3](https://github.com/dougyfannie/manual-pesquisa-bibliografica/releases/latest)** — arquivo `manual_pesquisa_bibliografica_publico_v3.zip` (o mesmo ZIP está em [`dist/`](dist/manual_pesquisa_bibliografica_publico_v3.zip))

ou abra os arquivos diretamente na pasta [`pacote/`](pacote/):

### Qual opção de download escolher?

- **Releases ou pasta [`dist/`](dist/):** entrega o **pacote pronto** (`manual_pesquisa_bibliografica_publico_v3.zip`), contendo apenas os arquivos finais para leitura e uso (manual em PDF/HTML/Markdown, guia do Telegram, Kit Bibliográfico em ZIP, planilha e roteiro inicial). O arquivo em `dist/` é exatamente o mesmo ZIP publicado na página de **Releases** — esta é a opção recomendada para quem vai apenas usar o material.
- **Pasta [`pacote/`](pacote/):** contém os **mesmos arquivos do pacote já descompactados** no repositório. Útil para visualizar o conteúdo direto no navegador ou baixar apenas um arquivo específico (por exemplo, só o PDF ou só a planilha) sem baixar o ZIP inteiro.
- **Botão `Code` → `Download ZIP`:** baixa uma cópia completa de **todo o repositório** no estado atual do branch `main` — além de `pacote/` e `dist/`, inclui os arquivos-fonte (`fonte/`, `kit_bibliografia_generico_v2/`) e os scripts de montagem (`tools/`). Só é necessário para quem quer inspecionar as fontes, adaptar o material ou reconstruir o pacote localmente.

| Arquivo | Para que serve |
| --- | --- |
| [`COMO_COMECAR.md`](pacote/COMO_COMECAR.md) | Roteiro da primeira utilização — comece por aqui. |
| [`Manual_Pesquisa_Bibliografica_Edicao_Publica_v3.pdf`](pacote/Manual_Pesquisa_Bibliografica_Edicao_Publica_v3.pdf) | O manual completo (também em [`.html`](pacote/Manual_Pesquisa_Bibliografica_Edicao_Publica_v3.html) e [`.md`](pacote/Manual_Pesquisa_Bibliografica_Edicao_Publica_v3.md)). |
| [`kit_bibliografia_generico_v2.zip`](pacote/kit_bibliografia_generico_v2.zip) | Kit Bibliográfico v2: `PROMPT-MESTRE.md`, `gerar_bibliografia.py`, `fundir_json.py` e exemplos fictícios. |
| [`Anexo_A_Guia_Detalhado_Kit_Bibliografico.md`](pacote/Anexo_A_Guia_Detalhado_Kit_Bibliografico.md) | Manual detalhado do kit (Anexo A). |
| [`modelo-controle-bibliografico.xlsx`](pacote/modelo-controle-bibliografico.xlsx) | Planilha de acompanhamento com os status Indefinido, Não encontrado, Encontrado, Baixado e Indisponível. |
| [`Como_baixar_documentos_do_Telegram_passo_a_passo.pdf`](pacote/Como_baixar_documentos_do_Telegram_passo_a_passo.pdf) | Guia independente do Telegram File Downloader v1.3.0 (também em `.html` e `.md`). |
| [`auditoria_privacidade_v3.json`](pacote/auditoria_privacidade_v3.json) | Resultado da verificação automática de privacidade e coerência. |
| [`LICENCA.md`](pacote/LICENCA.md) | Licenças do material. |

### Aplicativo externo: Telegram File Downloader

O guia do Telegram (Seção 9.3 do manual) documenta o aplicativo **[dougyfannie/telegram-file-downloader](https://github.com/dougyfannie/telegram-file-downloader)**, na versão **[v1.3.0](https://github.com/dougyfannie/telegram-file-downloader/tree/v1.3.0)**. Ele é mantido em repositório próprio e **não** é distribuído neste pacote; o manual mostra como instalá-lo e usá-lo nos três sistemas.

### Uso responsável

Encontrar uma publicação em um site, grupo ou catálogo não significa ter permissão para reproduzi-la ou redistribuí-la. O manual prioriza acesso aberto, repositórios oficiais e bibliotecas e não orienta a remoção de DRM nem o contorno de assinaturas ou limites de empréstimo. Todos os exemplos do kit e da planilha são fictícios.

## Para quem vai manter

As fontes ficam no repositório; a pasta `pacote/` e o ZIP em `dist/` são **gerados** e não devem ser editados à mão.

```text
COMO_COMECAR.md                 roteiro de início (copiado para o pacote)
fonte/
  manual.md                     texto do manual; inclui os dois arquivos abaixo
  guia_telegram.md              Seção 9.3 e guia independente do Telegram
  anexo_a_kit.md                Anexo A e arquivo separado do kit
  estilo.css                    aparência do HTML e do PDF
kit_bibliografia_generico_v2/   fontes do kit (o ZIP é montado a partir daqui)
tools/
  comum.py                      nomes, versões e listas únicas (status, acessos)
  gerar_planilha.py             gera o XLSX a partir dessas listas
  construir_pacote.py           monta pacote/ e dist/
  verificar_pacote.py           confere privacidade e coerência e grava a auditoria
pacote/                         saída: arquivos distribuídos
dist/                           saída: o pacote inteiro em um ZIP
```

O guia do Telegram e o Anexo A existem uma única vez em `fonte/` e entram no manual por inclusão, para que o texto do manual e o dos arquivos separados nunca divirjam. Os status e os valores de acesso da planilha vêm do próprio `gerar_bibliografia.py`.

### Gerar o pacote

Requisitos: Python 3.9+, [pandoc](https://pandoc.org/) 3, os pacotes Python `openpyxl` e `pypdf`, e Google Chrome ou Chromium para os PDFs.

```bash
python3 -m pip install openpyxl pypdf
python3 tools/construir_pacote.py          # ou --sem-pdf, se não houver Chrome
```

No Windows, use `py -3` no lugar de `python3`; se o Chrome estiver em outro local, informe-o na variável `CHROME`.

A montagem regenera os exemplos do kit com o script atual, cria a planilha, limpa os metadados dos PDFs (autor, software, datas) e roda `tools/verificar_pacote.py`. O verificador executa o kit a partir do ZIP, como o leitor faria, confere as referências cruzadas entre seções, as versões e os links do Telegram File Downloader, a cobertura de Windows, macOS e Linux, e procura e-mails, caminhos de usuário, credenciais e telefones. Se algo falhar, o ZIP final não é gerado.

Para incluir na verificação nomes ou endereços que não podem aparecer no pacote, liste-os, um por linha, em `tools/padroes_privados.txt`. Esse arquivo é ignorado pelo Git, para que a própria lista não seja publicada.

O histórico de mudanças está em [`CHANGELOG.md`](CHANGELOG.md).

## Licença

Textos e documentos: [CC BY 4.0](LICENSES/CC-BY-4.0.txt). Código (kit e `tools/`): [MIT](LICENSES/MIT.txt). Detalhes e forma de crédito em [`LICENSE.md`](LICENSE.md).
