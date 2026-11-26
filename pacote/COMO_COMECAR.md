# Como começar — Manual de pesquisa e organização bibliográfica

Este pacote reúne o manual de pesquisa acadêmica, o Kit Bibliográfico (que gera bibliografias com ajuda de IA), uma planilha-modelo para acompanhar as buscas e um guia independente para baixar arquivos de grupos e canais do Telegram aos quais você tem acesso. Todas as instruções valem para **Windows**, **macOS** e **Linux**.

| Arquivo | Para que serve |
| --- | --- |
| `Manual_Pesquisa_Bibliografica_Edicao_Publica_v3.pdf` | O manual completo (também em `.html` e `.md`). |
| `kit_bibliografia_generico_v2.zip` | Kit Bibliográfico: prompt para IA e scripts Python. |
| `Anexo_A_Guia_Detalhado_Kit_Bibliografico.md` | Manual detalhado do kit (o mesmo texto do Anexo A). |
| `modelo-controle-bibliografico.xlsx` | Planilha de acompanhamento das buscas. |
| `Como_baixar_documentos_do_Telegram_passo_a_passo.pdf` | Guia do Telegram File Downloader v1.3.0 (também em `.html` e `.md`). |
| `auditoria_privacidade_v3.json` | Resultado da verificação automática de privacidade e coerência do pacote. |
| `LICENCA.md` | Licenças: CC BY 4.0 para os textos e MIT para os scripts. |

## 1. Leia o manual principal

Abra **`Manual_Pesquisa_Bibliografica_Edicao_Publica_v3.pdf`**. Comece pelas **Seções 1 e 2**, que explicam o kit bibliográfico e a planilha de controle. As demais seções apresentam onde e como pesquisar (Seções 3 a 14) e como organizar, tratar com OCR e preservar os arquivos (Seções 15 a 17).

Para ler no navegador, abra a versão `.html`; para editar ou adaptar o texto, use a versão `.md`, com o mesmo nome.

## 2. Descompacte e teste o kit bibliográfico

1. Descompacte **`kit_bibliografia_generico_v2.zip`** numa pasta fixa, por exemplo em **Documentos**.
   - **Windows:** botão direito no ZIP → **Extrair tudo**.
   - **macOS:** duplo clique no ZIP.
   - **Linux:** botão direito no ZIP → **Extrair aqui**.
2. Na pasta extraída, leia **`LEIA-ME.md`**. Para instruções detalhadas, consulte o **`Anexo_A_Guia_Detalhado_Kit_Bibliografico.md`**.
3. Verifique se o **Python 3** está instalado:

   | Sistema | Terminal | Conferir | Se faltar |
   | --- | --- | --- | --- |
   | Windows 10/11 | PowerShell | `py -3 --version` | instalador de python.org (marque **Add python.exe to PATH**) ou `winget install Python.Python.3.12` |
   | macOS | Terminal | `python3 --version` | instalador de python.org ou `brew install python` |
   | Linux | Terminal | `python3 --version` | `sudo apt install python3` (Ubuntu/Debian) |

4. Abra o terminal **dentro da pasta** que contém `gerar_bibliografia.py` e `exemplo-dados.json`. Atalho para os três sistemas: digite `cd ` (com espaço), arraste a pasta para a janela do terminal e pressione Enter. No Windows, também funciona o botão direito dentro da pasta → **Abrir no Terminal**.
5. Execute o teste:

   ```powershell
   # Windows
   py -3 gerar_bibliografia.py exemplo-dados.json -o exemplo.html --exportar-textos
   ```

   ```bash
   # macOS e Linux
   python3 gerar_bibliografia.py exemplo-dados.json -o exemplo.html --exportar-textos
   ```

6. A resposta começa com `OK · 3 referências` e lista quatro arquivos criados. Abra o `exemplo.html` no navegador e confira as exportações Markdown e TXT. Esse teste utiliza **referências fictícias**.

### Como produzir uma bibliografia própria

Abra o **`PROMPT-MESTRE.md`**, informe o tema e o recorte de pesquisa e use uma IA com pesquisa na web (Claude, ChatGPT, Gemini, Grok, Perplexity ou equivalente). A IA deverá devolver um arquivo de dados JSON no esquema do kit. **A IA pesquisa e propõe referências; o script apenas formata esses dados.** Confirme autor, título, editora, ano, DOI e demais informações em catálogos, editoras, periódicos ou repositórios.

Salve o resultado revisado, em UTF-8, como `dados.json` na pasta do kit e execute:

```bash
python3 gerar_bibliografia.py dados.json -o bibliografia.html --exportar-textos
```

No Windows, substitua `python3` por `py -3`. O comando gera a página HTML e as exportações de texto da aba Resultados totais; a própria página exporta as listas de cada idioma. Para revisar com mais de uma IA, juntar os JSONs com o `fundir_json.py` e resolver erros, siga o **Anexo A**.

## 3. Abra e preencha a planilha de acompanhamento

Abra **`modelo-controle-bibliografico.xlsx`** no Excel (Windows ou macOS), no LibreOffice Calc (Windows, macOS ou Linux) ou no Google Planilhas. Salve uma cópia com o nome da sua pesquisa antes de preencher. O arquivo contém três abas:

- **Controle bibliográfico:** aba principal, vazia, com filtros, listas suspensas e totais automáticos por status.
- **Exemplos fictícios:** registros ilustrativos para aprender a preencher os campos.
- **Instruções:** consulta rápida sobre colunas, status e filtros.

Insira **uma referência por linha** e preencha os campos relevantes: autor, título, ano, status, arquivo local, link da fonte, referência completa, tipo, língua, acesso original e observações.

Os status são **Indefinido**, **Não encontrado**, **Encontrado**, **Baixado** e **Indisponível**. Use **Encontrado** quando a publicação foi localizada, mas ainda não há arquivo efetivamente obtido; use **Baixado** depois de conferir o arquivo recebido. Em **Acesso Original**, escolha **Indefinido**, **Aberto**, **Parcial**, **Fechado** ou **Impresso** — os mesmos valores que o kit usa.

**Atenção:** a passagem das referências do kit para a planilha é **manual**; o gerador de bibliografias não importa os resultados para o XLSX.

## 4. Pesquise e confira os documentos

Siga as Seções 3 a 14 do manual para pesquisar em repositórios acadêmicos, bases de periódicos, bibliotecas digitais, mecanismos de busca e comunidades. A Seção 4 mostra como adaptar a consulta `"SOBRENOME" AND "PALAVRAS DO TÍTULO"` a cada plataforma. Confira os dados bibliográficos e o conteúdo dos arquivos, registre os links de consulta e atualize o status na planilha. Respeite as condições de acesso, empréstimo e redistribuição de cada documento.

## 5. Baixe documentos pelo Telegram File Downloader (opcional)

Para procurar documentos em grupos e canais do Telegram aos quais a sua conta tem acesso, leia a **Seção 9** do manual ou o guia independente **`Como_baixar_documentos_do_Telegram_passo_a_passo.pdf`**. O aplicativo é externo e não vem neste pacote; a versão documentada é a **v1.3.0**:

- Repositório: https://github.com/dougyfannie/telegram-file-downloader
- Versão de referência: https://github.com/dougyfannie/telegram-file-downloader/tree/v1.3.0

Instalação básica (o guia explica cada passo, as ferramentas opcionais de OCR e os problemas comuns):

```powershell
# Windows (PowerShell)
git clone --branch v1.3.0 --depth 1 https://github.com/dougyfannie/telegram-file-downloader.git
cd telegram-file-downloader
py -3 -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install "Telethon>=1.30" tqdm ocrmypdf
python principal.py
```

```bash
# macOS e Linux
git clone --branch v1.3.0 --depth 1 https://github.com/dougyfannie/telegram-file-downloader.git
cd telegram-file-downloader
python3 -m venv .venv
source .venv/bin/activate
python -m pip install "Telethon>=1.30" tqdm
python principal.py
```

O programa pede o API ID e o API Hash (criados em `https://my.telegram.org/apps`), o telefone e o código de acesso. Não compartilhe o API Hash, o código, o `config.json` preenchido nem o arquivo `.session` da sua sessão do Telegram.

**Importante:** no campo de **busca** da v1.3.0, pressionar Enter sem digitar um termo seleciona **todos** os arquivos catalogados e inicia o download de todos eles. Já nos campos de configuração (como a lista de grupos e canais), Enter reutiliza o valor salvo.

## 6. Prepare a entrega e proteja seus dados

Antes de compartilhar o seu trabalho, confira os arquivos e os metadados (Anexo B do manual). Distribua somente materiais autorizados; para documentos de acesso restrito, compartilhe preferencialmente as referências e os links de consulta. Nunca inclua senhas, API IDs e hashes, tokens, sessões autenticadas, caminhos pessoais ou arquivos de configuração da sua máquina.

**Os exemplos fornecidos no kit e na planilha são fictícios.** Este pacote público não deve ser confundido com uma pasta pessoal de trabalho preenchida.

## Resumo rápido

**Na primeira utilização:** leia as Seções 1 e 2 → extraia e teste o kit → abra a planilha → crie a sua bibliografia com IA → confira as referências → pesquise e registre os resultados.

**Nas pesquisas seguintes:** reutilize o kit para um novo tema → gere os arquivos bibliográficos → crie uma cópia limpa da planilha → acompanhe buscas, downloads, OCR e conferência dos documentos.
