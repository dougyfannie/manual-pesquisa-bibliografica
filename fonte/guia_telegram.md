# Como baixar documentos do Telegram passo a passo

**Para quem é este guia.** Este procedimento é destinado a quem já usa o Telegram, mas tem pouca experiência com o terminal: **PowerShell** no Windows e **Terminal** no macOS e no Linux. Ele descreve a versão **v1.3.0** do **Telegram File Downloader**, um aplicativo externo e gratuito, publicado em `https://github.com/dougyfannie/telegram-file-downloader/tree/v1.3.0`. O programa examina os **nomes dos arquivos** publicados em grupos e canais aos quais a sua conta tem acesso e baixa os que correspondem à busca. Baixe somente conteúdos cuja obtenção e utilização sejam permitidas.

**Convenção dos comandos.** Cada bloco indica o sistema a que se destina. Copie e execute **uma linha por vez**, pressionando Enter ao fim de cada uma. No Windows, o Python é chamado com `py -3`; no macOS e no Linux, com `python3`. Depois de ativar o ambiente virtual (etapa 1.4), basta `python` nos três sistemas.

## 1. Preparar o computador

### 1.1. Abrir o terminal

- **Windows 10/11:** menu Iniciar → digite *PowerShell* (ou *Terminal*) → abra o aplicativo.
- **macOS:** Aplicativos → Utilitários → **Terminal**.
- **Linux:** menu de aplicativos → **Terminal**.

### 1.2. Instalar Git e Python 3.8 ou superior

Confira se já estão instalados:

```powershell
# Windows
git --version
py -3 --version
```

```bash
# macOS e Linux
git --version
python3 --version
```

Se um comando não for reconhecido, instale a ferramenta e **abra um terminal novo**:

| Sistema | Git | Python |
| --- | --- | --- |
| **Windows** | `winget install --id Git.Git -e` ou instalador de git-scm.com | `winget install Python.Python.3.12` ou instalador de python.org (marque **Add python.exe to PATH**) |
| **macOS** | `xcode-select --install` (o sistema também oferece a instalação ao digitar `git` pela primeira vez) | instalador de python.org ou, com Homebrew, `brew install python` |
| **Linux (Ubuntu/Debian)** | `sudo apt install git` | `sudo apt install python3 python3-venv python3-pip` |

**Sem Git?** Também é possível baixar o código como ZIP em `https://github.com/dougyfannie/telegram-file-downloader/archive/refs/tags/v1.3.0.zip`, descompactá-lo e entrar na pasta `telegram-file-downloader-1.3.0` em vez de clonar.

### 1.3. Instalar as ferramentas de OCR e de texto (opcional)

A busca e o download funcionam sem esta etapa. As opções de **OCR** (tornar pesquisável um PDF digitalizado) e de **extração de texto** usam três programas do sistema: `ocrmypdf` (cria o PDF com OCR), `tesseract` (motor de reconhecimento) e `pdftotext` (extrai o texto; faz parte do Poppler). Se não for usar essas opções, pule para a etapa 1.4 e responda **N** a elas no programa.

```bash
# macOS (com Homebrew)
brew install ocrmypdf poppler tesseract tesseract-lang
```

```bash
# Linux (Ubuntu/Debian)
sudo apt update
sudo apt install ocrmypdf poppler-utils tesseract-ocr tesseract-ocr-por
```

**Windows** — instale cada item e, depois, confira os três comandos num PowerShell novo:

1. **Tesseract:** `winget install UB-Mannheim.TesseractOCR`, ou o instalador indicado em `https://github.com/UB-Mannheim/tesseract/wiki`. Durante a instalação, em *Additional language data*, marque **Portuguese** e os demais idiomas de que precisar.
2. **Ghostscript** (exigido pelo OCRmyPDF): `winget install ArtifexSoftware.GhostScript`, ou o instalador de `https://ghostscript.com/releases/gsdnld.html`.
3. **Poppler** (fornece o `pdftotext`): baixe o ZIP mais recente em `https://github.com/oschwartz10612/poppler-windows/releases`, descompacte-o numa pasta fixa (por exemplo, `C:\Programas\poppler`) e anote o caminho da subpasta `Library\bin`.
4. **Incluir no PATH:** menu Iniciar → digite *variáveis de ambiente* → **Editar as variáveis de ambiente para sua conta** → selecione **Path** → **Editar** → **Novo**. Acrescente `C:\Program Files\Tesseract-OCR` e a pasta `Library\bin` do Poppler. Confirme com **OK** e abra um PowerShell novo.
5. **OCRmyPDF:** é instalado dentro do ambiente virtual, na etapa 1.4.

Para conferir (em qualquer sistema): `tesseract --version`, `pdftotext -v` e, depois da etapa 1.4 no Windows, `ocrmypdf --version`. Se preferir, no Windows também é possível usar o **WSL** (Ubuntu dentro do Windows) e seguir as instruções do Linux.

### 1.4. Baixar o programa e instalar as dependências

O ambiente virtual (`.venv`) guarda as bibliotecas do programa dentro da própria pasta, sem interferir no restante do computador. Ele também evita o erro `externally-managed-environment`, comum no macOS e no Linux.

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

- O `--branch v1.3.0` fixa a versão cujo funcionamento foi conferido neste guia. A mensagem do Git sobre *detached HEAD* é normal e pode ser ignorada.
- Depois da ativação, o início da linha do terminal passa a mostrar `(.venv)`.
- **Windows:** se o PowerShell recusar o `Activate.ps1` por causa da política de execução, rode `Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass` (vale só para aquela janela) e repita a ativação. Outra opção é usar o *Prompt de Comando* com `.venv\Scripts\activate.bat`.

**Por que não usar só `pip install -r requirements.txt`?** O `requirements.txt` da v1.3.0 também lista os pacotes Python `ocrmypdf`, `pdftotext` e `regex`. O código dessa versão importa apenas **Telethon** e **tqdm**; o OCR e a extração de texto chamam os programas do sistema instalados na etapa 1.3. O pacote `pdftotext` precisa ser compilado e costuma falhar sem as bibliotecas de desenvolvimento do Poppler (no Windows, quase sempre). Por isso, os comandos acima instalam somente o necessário (no Windows, também o `ocrmypdf`, que fornece o comando de OCR). Se quiser tentar o arquivo completo no macOS ou no Linux, instale antes `brew install pkg-config poppler` ou `sudo apt install build-essential pkg-config libpoppler-cpp-dev python3-dev`.

## 2. Criar as credenciais de acesso à API do Telegram

1. No navegador, acesse `https://my.telegram.org/apps` e entre com o **número de telefone da sua própria conta**, incluindo o código do país.
2. Informe o código de confirmação que o Telegram envia ao aplicativo.
3. Na área de criação de aplicativo, preencha os campos obrigatórios (por exemplo, um título e um nome curto descritivos) e crie o aplicativo.
4. Copie o **API ID** (número) e o **API Hash** (sequência de letras e números). Eles são diferentes do seu nome de usuário do Telegram.

Ao executar `python principal.py`, o programa mostra a versão, confere as ferramentas da etapa 1.3 (se faltar alguma, pede um Enter para continuar) e pede outro Enter para começar a configuração. Em seguida, solicita os dados abaixo.

**Exemplo inteiramente fictício, apenas para reconhecer os campos:**

```text
Digite o API ID: 123456
Digite o API HASH: hash_ficticio_nao_utilizavel
Digite seu telefone (com DDI): +5511999990000
```

Na primeira conexão, as perguntas de autenticação vêm da biblioteca Telethon e aparecem **em inglês**:

```text
Please enter the code you received: 12345
Please enter your password:
```

A primeira pede o código que o Telegram envia ao aplicativo da sua conta. A segunda só aparece se a conta tiver **verificação em duas etapas**: digite a senha (ela não aparece na tela enquanto você digita) e pressione Enter. Forneça esses dados **somente no terminal que você iniciou**.

**Privacidade.** O programa grava API ID, API Hash, telefone e preferências em `config.json`, e a sessão autenticada em `session_name.session`, ambos na pasta do programa. Quem tiver esses arquivos pode acessar a sua conta. Não os coloque em capturas de tela, anexos, nuvem compartilhada ou repositórios, e não faça *commit* deles. Para desconectar o programa, encerre a sessão em Telegram → Configurações → Dispositivos e apague o arquivo `.session`.

## 3. Informar grupos e canais — um ou vários na mesma lista

A versão 1.3.0 aceita **IDs numéricos, títulos exatos e usernames com ou sem `@`**, inclusive misturados e separados por vírgula. Digite, por exemplo, esta lista **fictícia** no campo `Grupos ou canais separados por vírgula (ID, nome ou @username)`:

```text
1234567890, -1002345678901, Biblioteca de Estudos, @acervo_publico, "Grupo de Pesquisa, turma 2"
```

- Os números podem ser o **ID exibido** pelo Telegram ou o **ID completo**, com o prefixo negativo (`-100...`) quando aplicável.
- Os títulos precisam ser idênticos aos nomes das conversas na sua conta; o programa os procura entre os seus diálogos. Confirme que você participa dessas comunidades.
- O `@username` serve para grupos e canais com identificação pública.
- **Coloque entre aspas duplas todo título que contenha vírgula**, como no último item do exemplo.
- A lista é texto digitado no campo do aplicativo, não um arquivo para importar.

**Na próxima execução:** cada campo mostra o valor anterior entre colchetes, inclusive API ID, telefone, lista de fontes e pastas. **Pressione Enter para reutilizá-lo** ou **digite um valor novo para substituí-lo**. Tudo fica registrado no `config.json`.

**Se aparecer “Nome ambíguo” ou “ID ambíguo”:** duas conversas têm o mesmo nome, ou um ID reduzido corresponde a mais de uma conversa. Use o **ID completo** indicado no aviso ou um **`@username`**. Referências diferentes que apontam para a mesma comunidade são agrupadas, para não pesquisar a mesma fonte duas vezes.

## 4. Definir as pastas e as opções de PDF

O programa pede a pasta de downloads, a pasta para PDFs com OCR e a pasta para arquivos TXT. Se você aceitar os valores sugeridos (pressionando Enter), a estrutura fica assim, dentro da pasta do programa:

```text
telegram-file-downloader/
  downloads/
  downloads/ocrpdf/
  downloads/textospdf/
  file_cache/
  config.json                 (privado — não compartilhar)
  session_name.session        (privado — não compartilhar)
```

No Windows, o caminho sugerido aparece com barras invertidas, por exemplo `C:\Users\NOME\telegram-file-downloader\downloads`.

Em seguida, o programa pergunta o número de **downloads simultâneos** (para começar, mantenha **1**) e se deve **aplicar OCR** e **extrair texto** dos PDFs, com resposta **S/N** e padrão **S**. Se as ferramentas da etapa 1.3 não estiverem instaladas, responda **N** às duas.

**Quando a lista contém mais de uma referência de fonte**, os arquivos são separados por **ID completo da comunidade**, incluindo o sinal negativo quando aplicável. Exemplo fictício:

```text
downloads/-1002345678901/estudos.pdf
downloads/-1003456789012/estudos.pdf
downloads/ocrpdf/-1002345678901/estudos_ocr.pdf
downloads/textospdf/-1002345678901/estudos.txt
```

Assim, arquivos com o **mesmo nome** vindos de **fontes diferentes** são preservados. Se a lista contém uma única referência, os documentos ficam diretamente na pasta de downloads. O aplicativo não sobrescreve um arquivo que já exista no destino: avisa que ele já existe e o pula.

## 5. Fazer uma busca e baixar o resultado

Depois da autenticação, o aplicativo resolve cada fonte, lista os arquivos dela e salva esse levantamento em `file_cache/` (um arquivo por fonte). Na primeira vez, a leitura de um grupo grande pode levar vários minutos; nas seguintes, o cache é reutilizado. No campo `➤ Termos`, digite uma palavra que esteja no **nome do arquivo**. Exemplo fictício:

```text
➤ Termos: arqueologia
```

O programa compara a palavra, sem diferenciar maiúsculas e minúsculas, com os **nomes de arquivos catalogados** — não com o texto interno dos PDFs nem com as mensagens. Nomes como `Introducao_arqueologia.pdf` e `arqueologia_antiga.epub` seriam encontrados.

Para exigir duas palavras no nome do mesmo arquivo, digite-as separadas por espaço:

```text
➤ Termos: arqueologia antiga
```

**Sintaxe verificada no código da v1.3.0:** **todas as palavras digitadas precisam aparecer no nome, em qualquer ordem**. `AND` e `OR` são tratados como palavras comuns, e aspas não formam expressão exata — embora a tela do programa mostre exemplos como `isaiah AND scroll` e `"dead sea"`. Digite apenas as palavras, sem operadores e sem aspas. Acentos contam: `historia` não encontra `história`; experimente as duas grafias.

**Atenção ao Enter sem texto na busca:** a tela mostra `[Enter] = Repetir última busca`, mas **isso não está implementado na v1.3.0**. Com o campo vazio, o filtro aceita **todos os arquivos catalogados** e o programa começa a baixar todos eles. Digite sempre um termo específico. Para encerrar, digite `sair` (em qualquer campo, `sair` fecha o programa; `Ctrl + C` também interrompe).

Ao confirmar uma busca, o aplicativo mostra quantos arquivos encontrou e **começa a baixá-los imediatamente**, sem confirmação individual. O terminal exibe o nome de cada arquivo e uma barra de progresso. No macOS e no Linux, digitar `p` e Enter durante um download pula o arquivo seguinte; no Windows, esse atalho não funciona.

Para localizar o resultado, abra a pasta indicada em **Diretório de destino dos downloads** (Windows: Explorador de Arquivos; macOS: Finder; Linux: gerenciador de arquivos). Se a lista tiver várias referências, abra a subpasta com o ID da fonte. Para PDFs, quando as opções estiverem ativadas e concluídas, procure `*_ocr.pdf` na pasta de OCR e `*.txt` na pasta de textos, também agrupados por ID. O original permanece na pasta de downloads. Confira se o arquivo abre, se está completo e se corresponde à referência desejada; depois registre a origem e o status na planilha bibliográfica.

## 6. Resolver problemas frequentes

| Situação | Verificação e procedimento |
| --- | --- |
| **`git`, `py` ou `python3` não é reconhecido** | Instale a ferramenta (etapa 1.2) e abra um terminal novo. No Windows, o Python é `py -3`. |
| **`Activate.ps1` bloqueado (Windows)** | `Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass` e repita a ativação, ou use `.venv\Scripts\activate.bat` no Prompt de Comando. |
| **`externally-managed-environment`** | Você está fora do ambiente virtual. Ative-o (etapa 1.4) e repita o `pip`. |
| **Erro ao instalar `pdftotext` pelo pip** | Use o comando de instalação da etapa 1.4, que não inclui esse pacote. |
| **`ModuleNotFoundError: telethon`** | O ambiente virtual não está ativo nesta janela. Entre na pasta do programa e ative-o de novo. |
| **Grupo ou canal inacessível** | Confira se a conta participa dele, se o username ou ID está correto e se o grupo é visível para aquela sessão. Tente o ID completo ou o `@username`. O programa avisa e continua com as demais fontes. Não há contorno para falta de autorização. |
| **Título ambíguo** | Use o ID completo informado no aviso ou o `@username` da comunidade. |
| **Busca sem resultados** | Experimente um termo mais curto, com e sem acentos, presente no **nome do arquivo**. Não use `AND`, `OR` nem aspas. |
| **Arquivo recém-publicado não aparece** | Encerre com `sair`. Na pasta `file_cache/`, apague **somente** o arquivo `<ID_COMPLETO_DA_FONTE>.json` daquela fonte e reinicie: ela será lida de novo; as demais continuam no cache. |
| **Não sei qual JSON apagar** | Na inicialização, cada fonte aparece com o nome e o ID completo entre parênteses, por exemplo `📂 @acervo_publico (-1002345678901)`. O cache dessa fonte é `file_cache/-1002345678901.json`. Confirme o ID antes de apagar. |
| **PDF com OCR não foi criado** | Confira `ocrmypdf --version` e `tesseract --version` (no Windows, também o Ghostscript). Se o PDF já contém texto, o comando de OCR do programa falha; o original continua em downloads. Para refazer o OCR depois, veja a Seção 16 do manual. |
| **TXT não foi criado** | Confira `pdftotext -v` (Poppler). Com OCR ativado, o TXT é extraído do PDF com OCR; se o OCR falhar, o TXT também não é criado. |
| **Apareceu “já existe. Pulando download”** | O nome já existe na pasta de destino da fonte. Confira o arquivo antes de removê-lo. |

## 7. Resumo para consulta rápida

**Primeira execução:** instalar Git e Python → (opcional) instalar as ferramentas de OCR e texto → clonar a v1.3.0 → criar e ativar o `.venv` → instalar Telethon e tqdm → `python principal.py` → informar API ID, API Hash e telefone → digitar o código (e a senha de duas etapas, se houver) → informar fontes e pastas → escolher OCR/TXT → buscar com um termo explícito → conferir os arquivos.

**Execuções seguintes:**

```powershell
# Windows
cd CAMINHO\telegram-file-downloader
.venv\Scripts\Activate.ps1
python principal.py
```

```bash
# macOS e Linux
cd CAMINHO/telegram-file-downloader
source .venv/bin/activate
python principal.py
```

Pressione Enter para reutilizar as configurações salvas, pesquise sempre com um termo e confira os downloads. Para atualizar os arquivos de uma fonte, apague **apenas** o JSON daquele ID em `file_cache/` antes de iniciar.

**Fontes técnicas verificadas:** `README.md`, `requirements.txt`, `principal.py`, `modulos/telegram/baixador_telegram.py`, `modulos/telegram/fontes.py`, `modulos/core/config.py`, `modulos/core/dependency_checker.py`, `modulos/utils/input_utils.py`, `modulos/utils/pdf_utils.py` e `tests/test_fontes_busca.py`, todos na tag `v1.3.0` do repositório `https://github.com/dougyfannie/telegram-file-downloader`. O comportamento do Enter na busca, a falta de operadores e as dependências efetivamente usadas foram determinados pelo código, não apenas pelos textos da interface ou do README.
