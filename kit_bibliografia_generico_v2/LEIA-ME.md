# Kit Bibliográfico genérico — versão 2

Este kit organiza referências acadêmicas em uma página **HTML interativa**, com abas
por idioma, e exporta listas bibliográficas em **Markdown (.md)** ou **texto simples (.txt)**.
Pode ser usado em qualquer área de pesquisa e funciona no **Windows, macOS e Linux**.
Nenhuma instituição, marca ou pessoa está indicada como autora ou proprietária do material.

O kit tem duas metades:

- **Curadoria (IA):** uma IA com pesquisa na web segue o `PROMPT-MESTRE.md` e devolve as referências em JSON.
- **Formatação (script):** o `gerar_bibliografia.py` lê esse JSON e produz a página e as listas.

O script **não pesquisa, não confere e não baixa** publicações. Confira autor, título,
editora ou periódico, ano e identificadores (DOI, ISBN) em catálogos, editoras ou
repositórios antes de usar qualquer referência.

## 1. O que contém o kit

| Arquivo | Para que serve |
| --- | --- |
| `PROMPT-MESTRE.md` | Instrução para a IA; você troca `[TEMA]` e `[RECORTE]`. |
| `gerar_bibliografia.py` | Converte o JSON em HTML; com `--exportar-textos`, grava também MD e TXT. |
| `fundir_json.py` | Junta os JSONs de várias rodadas de IA sem repetir referências idênticas. |
| `exemplo-dados.json` | Três referências **fictícias**, apenas para teste. |
| `exemplo-bibliografia.html` | Página gerada a partir do exemplo. |
| `exemplo-bibliografia_totais.md` | Exportação completa do exemplo. |
| `exemplo-bibliografia_totais-simplificada.md` e `.txt` | Lista simples do exemplo (só as referências). |
| `LEIA-ME.md` | Este guia. |
| `LICENCA.txt` | Licença MIT dos scripts. Os textos do kit (este guia e o `PROMPT-MESTRE.md`) seguem a licença CC BY 4.0 do manual. |

## 2. Preparar o computador (uma vez)

Você precisa do **Python 3** e de um terminal.

| Sistema | Abrir o terminal | Conferir o Python | Se não houver Python |
| --- | --- | --- | --- |
| **Windows 10/11** | Menu Iniciar → digite *PowerShell* (ou *Terminal*) | `py -3 --version` | Instale pelo site oficial (python.org/downloads) marcando **Add python.exe to PATH**, ou rode `winget install Python.Python.3.12` |
| **macOS** | Aplicativos → Utilitários → **Terminal** | `python3 --version` | Instale pelo site oficial (python.org/downloads) ou, com Homebrew, `brew install python` |
| **Linux** | Menu de aplicativos → **Terminal** | `python3 --version` | Ubuntu/Debian: `sudo apt install python3` |

No Windows, o comando é **`py -3`**; no macOS e no Linux, é **`python3`**. Nos exemplos
abaixo, troque um pelo outro conforme o seu sistema.

Descompacte o ZIP numa pasta fixa (por exemplo, em **Documentos**) e entre nela pelo terminal:

- **Windows:** abra a pasta no Explorador de Arquivos, clique com o botão direito em
  área vazia e escolha **Abrir no Terminal** (no Windows 10: `Shift` + botão direito →
  **Abrir janela do PowerShell aqui**). Outra opção: digite `cd ` (com espaço),
  arraste a pasta para a janela do PowerShell e pressione Enter.
- **macOS:** digite `cd ` (com espaço), arraste a pasta do Finder para a janela do
  Terminal e pressione Enter.
- **Linux:** clique com o botão direito dentro da pasta e escolha **Abrir no terminal**,
  ou use `cd` seguido do caminho.

## 3. Primeiro teste

```bash
# macOS e Linux
python3 gerar_bibliografia.py exemplo-dados.json -o exemplo.html --exportar-textos
```

```powershell
# Windows (PowerShell)
py -3 gerar_bibliografia.py exemplo-dados.json -o exemplo.html --exportar-textos
```

A resposta esperada começa com `OK · 3 referências` e lista **quatro arquivos criados**:
`exemplo.html`, `exemplo_totais.md`, `exemplo_totais-simplificada.md` e
`exemplo_totais-simplificada.txt`. Abra o HTML no navegador (duplo clique).

## 4. Fluxo de trabalho

1. Abra `PROMPT-MESTRE.md` e substitua `[TEMA]` e, se quiser, `[RECORTE]`.
2. Cole o prompt numa IA com pesquisa na web ligada (Claude, ChatGPT, Gemini, Grok,
   Perplexity ou equivalente) e peça **somente o JSON**.
3. Confira os dados apresentados e peça correções à IA, se necessário.
4. Salve o JSON, em UTF-8, como `dados.json` dentro da pasta do kit
   (Windows: Bloco de Notas → **Salvar como** → Codificação **UTF-8**;
   macOS: TextEdit → **Formatar → Converter em Texto Simples** antes de salvar).
5. Gere a página e as listas:

   ```bash
   python3 gerar_bibliografia.py dados.json -o bibliografia.html --exportar-textos
   ```

6. Abra `bibliografia.html` no navegador. Em cada aba (Resultados totais ou um idioma),
   use os botões **Exportar Markdown completo**, **Exportar lista simples (.md)** e
   **Exportar lista simples (.txt)**.

Para começar um JSON do zero, crie um molde (o script não substitui um arquivo existente):

```bash
python3 gerar_bibliografia.py --esquema -o dados.json
```

Para revisar o levantamento com outras IAs e juntar os resultados:

```bash
python3 fundir_json.py dados_r2.json novos_r3.json -o dados.json --sem-nao-confirmados
```

Se `dados.json` já existir, o script não o substitui: escolha outro nome ou acrescente `--substituir`.

O procedimento completo das rodadas de revisão está no **Anexo A** do manual.

## 5. Arquivos produzidos

| Arquivo | Conteúdo |
| --- | --- |
| `bibliografia.html` | Página navegável, com abas por idioma e botões de exportação. |
| `bibliografia_totais.md` | Lista completa: numeração, categoria, acesso e notas. |
| `bibliografia_totais-simplificada.md` | Somente as referências, uma por parágrafo. |
| `bibliografia_totais-simplificada.txt` | A mesma lista simples, em texto puro. |

O `--exportar-textos` grava apenas a aba **Resultados totais**. As listas de um idioma
específico saem dos botões da aba correspondente no HTML.

**Completa** (ilustrativo):

```text
1. SOBRENOME, Nome. Título: subtítulo. Cidade: Editora, 2024.
   — Livro · Acesso fechado
   Comentário sobre o material.
```

**Simplificada**:

```text
SOBRENOME, Nome. Título: subtítulo. Cidade: Editora, 2024.
```

A lista simples **não contém** números, categoria, condição de acesso, notas, título geral
ou créditos. Preserva só o texto da referência, inclusive DOI ou URL que estiverem no campo `md`.

Para copiar a lista: abra o `.txt` no **Bloco de Notas** (Windows), no **TextEdit** (macOS)
ou no **Editor de Texto** (Linux) e use `Ctrl + A`, `Ctrl + C` (Windows e Linux) ou
`Command + A`, `Command + C` (macOS).

## 6. Relação com a planilha XLSX

O HTML e as listas são **bibliografias**, não a planilha de acompanhamento. Copie cada
referência conferida para uma linha da aba *Controle bibliográfico* do arquivo
`modelo-controle-bibliografico.xlsx` e acompanhe os status **Indefinido, Não encontrado,
Encontrado, Baixado e Indisponível**. **Não há importação automática** do JSON para a planilha.

## 7. Problemas comuns

| Sintoma | Solução |
| --- | --- |
| `py` ou `python3` não é reconhecido | Instale o Python (seção 2) e abra um terminal novo. No Windows, use `py -3`. |
| `arquivo 'dados.json' não encontrado` | Entre na pasta do kit com `cd` ou informe o caminho completo do JSON. |
| `JSONDecodeError` | Apague tudo o que estiver fora das chaves `{ }` e confira vírgulas e aspas. Se houver apenas cercas ```` ```json ````, o script as ignora e avisa. |
| Acentos ou hebraico quebrados | Salve o `dados.json` em UTF-8. |
| `Aviso: ... lang=...` | Use um dos códigos `pt`, `en`, `es`, `de`, `it`, `fr`, `he` ou `other`. |
| Aba de um idioma vazia | Nenhuma referência tem aquele `lang`; registre a lacuna em `notas`, se quiser. |

## 8. Limitações e boas práticas

- O script apenas organiza dados já coletados: não pesquisa, não valida e não baixa publicações.
- “Acesso fechado” é uma condição editorial; “Indisponível” é um status da planilha. Não confunda.
- Registre lacunas e incertezas em `note`; não complete metadados por suposição.
- Confira na fonte original toda indicação de acesso aberto.
- O HTML funciona sem internet; apenas as fontes tipográficas externas deixam de carregar e o navegador usa fontes substitutas.
