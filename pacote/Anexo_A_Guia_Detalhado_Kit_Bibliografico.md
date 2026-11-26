# Anexo A — Manual detalhado do Kit Bibliográfico (versão 2)

## A.1. Visão geral

O kit transforma um levantamento bibliográfico feito por IA em uma página HTML com abas por idioma, que exporta listas em Markdown e TXT. Ele tem duas metades, e saber qual é qual evita a maioria dos erros:

- **Curadoria** (feita pela IA, varia a cada execução): uma IA com pesquisa na web segue o `PROMPT-MESTRE.md` e devolve as referências como JSON.
- **Formatação** (feita pelo script, sempre igual): o `gerar_bibliografia.py` lê esse JSON e produz a página e os arquivos de texto.

O script não pesquisa, não valida e não baixa nada. Ele só organiza o que a IA entregou. Toda referência precisa ser conferida em catálogo, editora ou repositório antes de ser citada.

## A.2. Conteúdo do ZIP

O arquivo `kit_bibliografia_generico_v2.zip` contém uma única pasta, `kit_bibliografia_generico_v2`. Todos os comandos deste anexo são executados de dentro dela.

| Arquivo | Função | Usado por |
| --- | --- | --- |
| `PROMPT-MESTRE.md` | Instrução para a IA; você troca `[TEMA]` e `[RECORTE]` | Você, colando na IA |
| `gerar_bibliografia.py` | Converte o JSON em HTML; com `--exportar-textos` grava também MD e TXT | Python, no computador ou na IA |
| `fundir_json.py` | Junta os JSONs das rodadas de revisão sem repetir referências idênticas | Python |
| `exemplo-dados.json` | Três referências fictícias, só para teste | Python |
| `LEIA-ME.md` | Guia curto de uso | Você |
| `LICENCA.txt` | Licença MIT dos scripts; os textos do kit seguem a CC BY 4.0 do manual | Você |
| `exemplo-bibliografia.html` | Exemplo da página gerada | Navegador |
| `exemplo-bibliografia_totais.md` | Exemplo da exportação completa | Editor de texto |
| `exemplo-bibliografia_totais-simplificada.md` e `.txt` | Exemplo da lista simples, só as referências | Editor de texto |

O JSON é o contrato entre as duas metades: a IA o escreve no formato do `PROMPT-MESTRE.md`, e o script o lê sem interpretar nada além dos campos previstos.

**Fluxo resumido:** configurar o tema → obter o JSON → verificar as fontes → gerar o HTML e as listas → conferir as exportações → acompanhar a busca na planilha.

A conferência fecha o ciclo: um erro achado nela volta para o JSON, e o script é rodado de novo.

## A.3. Pré-requisitos e preparação única

Você precisa de três coisas:

- Uma IA com pesquisa na web ativada (Claude, ChatGPT, Gemini, Grok, Perplexity ou equivalente). Sem pesquisa, a IA inventa referências.
- Para gerar a página: Python 3 no computador, ou uma IA com execução de código.
- Um navegador. As fontes tipográficas vêm do Google Fonts; sem internet, o navegador usa fontes substitutas e a página funciona igual.

| Sistema | Terminal | Comando do Python | Conferência |
| --- | --- | --- | --- |
| Windows 10/11 | PowerShell ou Terminal | `py -3` | `py -3 --version` |
| macOS | Terminal | `python3` | `python3 --version` |
| Linux | Terminal | `python3` | `python3 --version` |

Se o Python não estiver instalado: no **Windows**, use o instalador de python.org (marque **Add python.exe to PATH**) ou `winget install Python.Python.3.12`; no **macOS**, o instalador de python.org ou `brew install python`; no **Linux** (Ubuntu/Debian), `sudo apt install python3`.

Faça uma vez só:

1. Descompacte o ZIP numa pasta fixa. Exemplos: `C:\Users\NOME\Documents\kit_bibliografia_generico_v2` (Windows), `/Users/NOME/Documents/kit_bibliografia_generico_v2` (macOS) ou `/home/NOME/Documentos/kit_bibliografia_generico_v2` (Linux). `NOME` é o seu usuário no computador.
2. Abra o terminal e entre na pasta: `cd CAMINHO_DA_PASTA/kit_bibliografia_generico_v2`. Atalho: digite `cd `, arraste a pasta para a janela do terminal e pressione Enter.
3. Rode o teste: `python3 gerar_bibliografia.py exemplo-dados.json -o exemplo.html --exportar-textos` (no Windows, `py -3` no lugar de `python3`).
4. A resposta esperada começa com `OK · 3 referências` e lista quatro arquivos criados. Se apareceu isso, o kit está pronto.

## A.4. Passo a passo no Claude.ai

No Claude.ai, o caminho mais curto é um Projeto que guarda o prompt, mais o ZIP anexado ao chat quando chega a hora de gerar a página.

### Preparar o Projeto (uma vez)

1. Crie um Projeto, por exemplo "Levantamentos bibliográficos".
2. Cole o texto do `PROMPT-MESTRE.md` (da linha `---` em diante) nas instruções do Projeto. Deixe `[TEMA]` e `[RECORTE]` como estão: você os informa a cada chat.
3. Nas configurações da conta, confirme que a execução de código e criação de arquivos está ligada. Ela é necessária para o Claude rodar o script.

### Cada nova pesquisa

1. Abra um chat novo dentro do Projeto e ligue a pesquisa na web.
2. Escreva o tema e o recorte, por exemplo: `TEMA: história da escrita. RECORTE: estudos revisados por pares de 2015 a 2026, incluindo teses. Siga as instruções do Projeto e devolva somente o JSON.`
3. Leia o JSON e peça correções no mesmo chat (referência duplicada, ano errado, idioma mal classificado).
4. Anexe o `kit_bibliografia_generico_v2.zip` e envie o comando abaixo.
5. Baixe os arquivos devolvidos, abra o HTML no navegador e confira as abas.

```text
Descompacte o ZIP anexado. Salve o JSON da sua última resposta, sem cercas de código, como dados.json dentro da pasta kit_bibliografia_generico_v2. Dentro dessa pasta, execute:
python3 gerar_bibliografia.py dados.json -o bibliografia.html --exportar-textos
Me devolva para download: dados.json, bibliografia.html, bibliografia_totais.md, bibliografia_totais-simplificada.md e bibliografia_totais-simplificada.txt.
```

O ambiente de execução da IA é Linux, por isso o comando usa `python3` mesmo que você esteja no Windows. Sem execução de código, copie o JSON, salve-o como `dados.json` na pasta do kit e siga a seção seguinte.

## A.5. No computador e em outras IAs

### No computador

1. Salve o JSON devolvido pela IA como `dados.json`, em UTF-8, dentro da pasta do kit. No **Windows**, use o Bloco de Notas → **Salvar como** → Codificação **UTF-8**. No **macOS**, use o TextEdit em **Formatar → Converter em Texto Simples** antes de salvar. No **Linux**, qualquer editor de texto salva em UTF-8 por padrão.
2. Entre na pasta: `cd CAMINHO_DA_PASTA/kit_bibliografia_generico_v2`.
3. Rode: `python3 gerar_bibliografia.py dados.json -o bibliografia.html --exportar-textos` (Windows: `py -3 gerar_bibliografia.py ...`).
4. Abra `bibliografia.html` no navegador.

O comando grava quatro arquivos na pasta: `bibliografia.html`, `bibliografia_totais.md` (completo, com numeração, categoria, acesso e notas), `bibliografia_totais-simplificada.md` e `bibliografia_totais-simplificada.txt` (só as referências, uma por parágrafo). Sem `--exportar-textos`, sai apenas o HTML.

O `--exportar-textos` só exporta a aba Resultados totais. As exportações de cada idioma saem dos botões de cada aba no HTML: Markdown completo, lista simples `.md` e lista simples `.txt`.

Ao gerar, o script também avisa (sem interromper) quando uma referência tem `lang` ou `acc` fora dos valores previstos, `md` vazio ou a marca `NÃO CONFIRMADO` em `note`.

### Em outras IAs

- **ChatGPT, Gemini e Grok**: cole o `PROMPT-MESTRE.md` com o tema, ligue a navegação e peça só o JSON. Para gerar a página, anexe o ZIP e use o mesmo comando da seção do Claude.ai, desde que a execução de código esteja disponível na sua conta.
- **Perplexity e IAs sem execução de código**: use-as só para o JSON e gere a página no computador.
- Em qualquer uma, se a IA não conseguiu navegar, ela deve dizer isso. Não aceite uma lista apresentada como verificada sem consulta a fontes.

## A.6. Ressubmeter os resultados a novas IAs

Uma IA sozinha deixa lacunas e erros. Passar o JSON por outras IAs, cada uma com uma tarefa diferente, amplia a cobertura e pega erros. O JSON circula entre elas sem mudar de formato, porque todas seguem o mesmo esquema.

### As rodadas

1. **Levantamento base** (IA A, ex.: Claude): `PROMPT-MESTRE.md` com o tema. Salve como `dados_r1.json`.
2. **Verificação** (IA B, ex.: ChatGPT com navegação): envie `dados_r1.json` com o prompt de verificação abaixo. Salve como `dados_r2.json`.
3. **Ampliação** (IA C, ex.: Gemini, Grok ou Perplexity): envie `dados_r2.json` com o prompt de ampliação. Salve só os itens novos como `novos_r3.json`.
4. **Verificação dos novos**: passe `novos_r3.json` pela rodada 2 numa IA diferente da que os encontrou.
5. **Fusão**: junte `dados_r2.json` e os novos conferidos em `dados.json` com o `fundir_json.py` (abaixo) e revise as duplicatas que sobrarem.
6. **Geração**: rode o `gerar_bibliografia.py` sobre o `dados.json` final.

Quando o JSON for longo, anexe o arquivo em vez de colar o texto. Guarde todas as versões na pasta do kit para comparar e voltar atrás.

### Prompt de verificação (rodada 2)

```text
Anexo um JSON de levantamento bibliográfico sobre [TEMA], no esquema do PROMPT-MESTRE. Com pesquisa na web, confira cada referência em catálogo, editora, periódico ou repositório.
Corrija autor, título, editora, ano, páginas, DOI e o campo acc quando a fonte mostrar outro dado. Não acrescente itens e não reescreva referências corretas.
Em note, registre "Conferido em: <fonte>" ou "NÃO CONFIRMADO: <motivo>". Não apague itens não confirmados; apenas marque-os.
Mantenha todos os campos do esquema. Devolva somente o JSON completo, sem cercas de código.
```

### Prompt de ampliação (rodada 3)

```text
Anexo um JSON já conferido sobre [TEMA] ([RECORTE]), no esquema do PROMPT-MESTRE. Com pesquisa na web, procure o que falta:
- idiomas com poucos ou nenhum item (campo lang);
- tipos ausentes: teses, dissertações, edições críticas, artigos dos últimos cinco anos;
- obras citadas com frequência pelos itens já listados.
Não repita nenhuma referência do arquivo. Não invente dados; registre incertezas em note.
Devolva somente um JSON com os itens novos, no mesmo esquema, copiando o bloco meta do original.
```

### Fusão no computador

Na pasta do kit:

```bash
# macOS e Linux
python3 fundir_json.py dados_r2.json novos_r3.json -o dados.json --sem-nao-confirmados
```

```powershell
# Windows
py -3 fundir_json.py dados_r2.json novos_r3.json -o dados.json --sem-nao-confirmados
```

O script mantém o bloco `meta` do primeiro arquivo, acrescenta as referências dos demais e descarta as que tenham o mesmo texto em `md` (ignorando itálicos, espaços extras e maiúsculas). Com `--sem-nao-confirmados`, deixa de fora os itens marcados `NÃO CONFIRMADO`; sem essa opção, apenas os conta. Ele não altera os arquivos de entrada e não substitui um `dados.json` que já exista: escolha outro nome ou acrescente `--substituir`.

A mesma obra com grafia diferente continua duplicada: revise na aba Resultados totais, onde a ordenação por autor e ano põe as duplicatas lado a lado. Também dá para pedir a fusão a uma IA, com a instrução de distinguir original, tradução e reedição.

### Regras para as rodadas

- Use IAs diferentes em cada rodada. A mesma IA tende a repetir os próprios erros.
- Concordância entre IAs não prova nada: duas podem copiar o mesmo erro. A palavra final é da fonte.
- Itens marcados `NÃO CONFIRMADO` ficam fora do `dados.json` final até você confirmá-los.
- Pare quando uma rodada de ampliação trouxer pouco ou só itens marginais.

## A.7. Referência do esquema JSON

O JSON tem dois blocos: `meta` (cabeçalho da página) e `referencias` (uma entrada por obra). Para obter um molde vazio, rode `python3 gerar_bibliografia.py --esquema -o dados.json` (Windows: `py -3 ...`). O script não substitui um arquivo que já exista, a menos que você acrescente `--substituir`.

**Windows:** evite `--esquema > dados.json` no PowerShell 5, porque o redirecionamento com `>` grava o arquivo em UTF-16 e o JSON deixa de ser lido. Use sempre `-o`.

### Campos de cada referência

| Campo | O que vai | Valores |
| --- | --- | --- |
| `sk` | Chave de ordenação, normalmente o sobrenome | Texto |
| `y` | Ano; desempata obras do mesmo autor | Número |
| `lang` | Língua do texto erudito; define a aba | `pt`, `en`, `es`, `de`, `it`, `fr`, `he`, `other` |
| `cat` | Tipo de publicação | Livro, Artigo, Capítulo, Tese, Dissertação etc. |
| `acc` | Condição de acesso, só com evidência | `aberto`, `parcial`, `fechado`, `impresso` |
| `md` | Referência ABNT completa; `*asteriscos*` marcam itálico | Texto |
| `note` | Observação; não entra na lista simples | Texto ou vazio |
| `vlang` | Idioma ou versão específica, se houver | Texto ou `null` |
| `he` | `true` só se `md` tiver marcação HTML para texto da direita para a esquerda (o HTML de `md` é então mantido) | `true` ou `false` |

### Campos de `meta`

`tema`, `data` (vazio usa a data do dia), `eyebrow`, `h1_pre`, `h1_em`, `escopo_html`, `criterios_html`, `rodape_html`, `lang_notes`, `notas` e `notas_md`. Os três últimos são opcionais: `lang_notes` troca a frase explicativa de uma aba, `notas` põe uma caixa de aviso numa aba (chave = código do idioma ou `all`) e `notas_md` acrescenta o mesmo aviso na exportação Markdown. Campos de crédito (`autor`, `instituicao`) são opcionais e só aparecem se você os incluir.

### Como a página organiza

- Abas: Resultados totais, Português, Inglês, Espanhol, Alemão, Italiano, Francês, Hebraico, Outras línguas.
- Ordem: alfabética por `sk`, depois por `y`; no mesmo autor e ano, pela categoria (Edição crítica, Comentário, Livro/Monografia, Manual, Coletânea, Capítulo, Tradução, Artigo, Tese, Dissertação e, por fim, as demais).
- Exportação completa: numeração, categoria, acesso, versão e nota.
- Lista simples: só o texto de `md`, sem itálico, uma referência por parágrafo, com o DOI ou a URL que estiverem nele.

## A.8. Problemas comuns e limites

| Sintoma | Causa provável | Solução |
| --- | --- | --- |
| `JSONDecodeError` ao rodar o script | Texto ou erro de sintaxe dentro do JSON | Apague tudo fora das chaves `{ }` e confira vírgulas e aspas. Cercas ```` ```json ```` isoladas são ignoradas pelo script, com aviso |
| `py` ou `python3` não é reconhecido | Python não instalado ou fora do PATH | Instale o Python (A.3) e abra um terminal novo. No Windows, use `py -3` |
| `arquivo 'dados.json' não encontrado` | O comando foi rodado fora da pasta do kit | Entre na pasta com `cd` ou informe o caminho completo do JSON |
| Acentos ou hebraico quebrados | Arquivo salvo fora de UTF-8 | Salve o `dados.json` em UTF-8 |
| Aba de um idioma vazia | Nenhum item com aquele `lang` | Confira o `lang`; se faltar material, registre a lacuna em `notas` |
| Referências que parecem boas demais | A IA não navegou | Exija pesquisa ativada; não aceite lista "verificada" sem fontes |

### Limites do kit

- O script não pesquisa, não valida e não baixa publicações.
- "Acesso fechado" descreve a condição editorial; não quer dizer que a obra esteja indisponível para você.
- Acesso aberto informado pela IA deve ser conferido na fonte original.
- A fusão só reconhece repetições com o mesmo texto de referência; variações de grafia exigem revisão manual.

## A.9. Checklist por nova pesquisa

- [ ] Pesquisa na web ligada na IA
- [ ] `[TEMA]` e `[RECORTE]` preenchidos, com os critérios que valem para esta pesquisa
- [ ] JSON da rodada 1 salvo como `dados_r1.json`
- [ ] Rodada de verificação feita em outra IA (`dados_r2.json`)
- [ ] Rodada de ampliação feita, e os itens novos conferidos
- [ ] Fusão em `dados.json`, sem itens `NÃO CONFIRMADO`
- [ ] Script rodado com `--exportar-textos`, sem avisos pendentes
- [ ] HTML aberto; abas e contagens conferidas; duplicatas revisadas
- [ ] Amostra de referências conferida na fonte antes de citar
- [ ] Exportações por idioma baixadas pelos botões das abas, se necessário

**Relação com a planilha:** após gerar e conferir as referências, copie os registros da lista simples, um a um, para a aba *Controle bibliográfico*, conforme a Seção 2 do manual. Não existe integração automática entre o JSON do kit e a planilha.
