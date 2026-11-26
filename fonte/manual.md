---
title: "Manual prático de pesquisa e organização bibliográfica"
subtitle: "Edição pública v3 · novembro de 2026"
lang: pt-BR
---

Pesquisa, localização, consulta, registro, tratamento técnico e preservação de publicações acadêmicas.

**Apresentação.** Este manual orienta pesquisadores, docentes e estudantes na organização de uma bibliografia, na busca em fontes acadêmicas e na conferência de arquivos digitais. O roteiro é aplicável a diferentes disciplinas. Os exemplos são didáticos e não exigem acesso a contas ou documentos privados. Todas as instruções com terminal trazem comandos para **Windows**, **macOS** e **Linux**.

**Uso responsável.** A identificação de uma publicação em um site, grupo ou catálogo não significa que exista permissão para reproduzi-la ou redistribuí-la. Observe contratos de assinatura, limites de empréstimo e licenças. Prefira acesso aberto, repositórios oficiais, bibliotecas e solicitações aos autores. Este manual não orienta a remoção de DRM nem o contorno de assinaturas ou de limites de empréstimo.

**Licença.** Os textos deste pacote (manual, guias e planilha-modelo) estão sob a licença Creative Commons Atribuição 4.0 Internacional (CC BY 4.0), e os scripts do kit, sob a licença MIT. Detalhes em `LICENCA.md`.

**Nota sobre privacidade.** Esta edição não reproduz capturas de sessões autenticadas, planilhas de pesquisa preenchidas, contas pessoais nem credenciais. Os esquemas e exemplos são independentes dos dispositivos utilizados na preparação do manual.

## Conteúdo do pacote {.unnumbered .unlisted}

| Arquivo | Para que serve |
|---|---|
| `COMO_COMECAR.md` | Roteiro curto para a primeira utilização. |
| `Manual_Pesquisa_Bibliografica_Edicao_Publica_v3` (`.pdf`, `.html`, `.md`) | Este manual: PDF para leitura e impressão, HTML para o navegador, Markdown para editar. |
| `kit_bibliografia_generico_v2.zip` | Kit Bibliográfico: prompt para IA e scripts Python que geram a bibliografia (Seção 1 e Anexo A). |
| `Anexo_A_Guia_Detalhado_Kit_Bibliografico.md` | O Anexo A em arquivo separado. |
| `modelo-controle-bibliografico.xlsx` | Planilha-modelo de acompanhamento das buscas (Seção 2). |
| `Como_baixar_documentos_do_Telegram_passo_a_passo` (`.pdf`, `.html`, `.md`) | A Seção 9.3 em arquivo separado: guia do Telegram File Downloader v1.3.0. |
| `auditoria_privacidade_v3.json` | Relatório da verificação automática de privacidade e coerência do pacote. |
| `LICENCA.md` | Licenças: CC BY 4.0 para os textos e MIT para os scripts. |

O **Telegram File Downloader** é um aplicativo externo, distribuído pelo seu próprio repositório (`https://github.com/dougyfannie/telegram-file-downloader`); ele não vem dentro deste pacote.

## Mapa do manual {.unnumbered .unlisted}

- **Parte I — Levantamento e controle bibliográfico:** Seção 1 (kit bibliográfico com IA) e Seção 2 (planilha de controle).
- **Parte II — Onde e como pesquisar:** Seções 3 a 7 (diretório de fontes, consultas, catálogos, modalidades de acesso e prioridades) e Seções 8 a 14 (Internet Archive, Telegram, Discord, bibliotecas digitais e plataformas, repositórios institucionais, revistas e Google).
- **Parte III — Tratamento e preservação:** Seção 15 (organização dos arquivos), Seção 16 (OCR e conversão) e Seção 17 (catalogação, backup e compartilhamento).
- **Anexos:** Anexo A (manual detalhado do kit) e Anexo B (checklist de publicação e privacidade).

**Fluxo resumido:** gerar a bibliografia (Seção 1) → registrá-la na planilha (Seção 2) → pesquisar cada obra nas fontes (Seções 3 a 14) → organizar, tratar e preservar os arquivos (Seções 15 a 17).

# Seção 1 — Gerar a bibliografia com o kit reutilizável

O **Kit Bibliográfico** incluído neste pacote (`kit_bibliografia_generico_v2.zip`) transforma registros fornecidos por uma IA em uma página HTML com abas por idioma, além de arquivos Markdown e TXT. Ele **não pesquisa, não confere e não baixa publicações**: a investigação bibliográfica é responsabilidade da IA que dispõe de pesquisa na web e, sobretudo, da conferência do pesquisador em fontes documentais. A etapa de formatação é executada por `gerar_bibliografia.py`.

## 1.1. Conhecer o conteúdo do kit

| Arquivo | Utilização |
|---|---|
| `PROMPT-MESTRE.md` | Instruções para uma IA produzir referências bibliográficas estruturadas em JSON, com `[TEMA]` e `[RECORTE]`. |
| `gerar_bibliografia.py` | Script Python 3 que converte o JSON em HTML e, opcionalmente, em listas MD/TXT. |
| `fundir_json.py` | Script Python 3 que junta os JSONs de várias rodadas de IA sem repetir referências idênticas. |
| `exemplo-dados.json` | Três registros fictícios para o primeiro teste. |
| `LEIA-ME.md` | Guia resumido com exemplos de comandos. |
| `LICENCA.txt` | Licença MIT dos scripts do kit. |
| `exemplo-bibliografia.html` | Página HTML demonstrativa. |
| `exemplo-bibliografia_totais.md` | Exemplo de lista completa. |
| `exemplo-bibliografia_totais-simplificada.md` e `.txt` | Exemplos de lista simples. |

## 1.2. Preparação e primeiro teste

1. Descompacte o ZIP numa pasta fixa, por exemplo em **Documentos**, e abra a pasta `kit_bibliografia_generico_v2`.
2. Confira se o **Python 3** está instalado e, se necessário, instale-o:

| Sistema | Abrir o terminal | Conferir | Instalar, se faltar |
|---|---|---|---|
| **Windows 10/11** | Menu Iniciar → *PowerShell* (ou *Terminal*) | `py -3 --version` | Instalador de python.org (marque **Add python.exe to PATH**) ou `winget install Python.Python.3.12` |
| **macOS** | Aplicativos → Utilitários → **Terminal** | `python3 --version` | Instalador de python.org ou `brew install python` |
| **Linux** | Menu de aplicativos → **Terminal** | `python3 --version` | Ubuntu/Debian: `sudo apt install python3` |

3. Abra o terminal **dentro da pasta do kit**:
   - **Windows:** no Explorador de Arquivos, clique com o botão direito dentro da pasta e escolha **Abrir no Terminal** (no Windows 10: `Shift` + botão direito → **Abrir janela do PowerShell aqui**).
   - **macOS:** digite `cd ` (com espaço) no Terminal, arraste a pasta do Finder para a janela e pressione Enter.
   - **Linux:** clique com o botão direito dentro da pasta e escolha **Abrir no terminal**.
4. Execute o teste:

```powershell
# Windows
py -3 gerar_bibliografia.py exemplo-dados.json -o exemplo.html --exportar-textos
```

```bash
# macOS e Linux
python3 gerar_bibliografia.py exemplo-dados.json -o exemplo.html --exportar-textos
```

A execução correta informa `OK · 3 referências` e lista os quatro arquivos criados: um HTML, um Markdown completo, um Markdown simples e um TXT simples. Abra `exemplo.html` no navegador.

## 1.3. Solicitar um levantamento bibliográfico à IA

1. Abra `PROMPT-MESTRE.md`, substitua `[TEMA]` e `[RECORTE]` e cole o texto em uma IA com pesquisa na web ligada (Claude, ChatGPT, Gemini, Grok, Perplexity ou equivalente).
2. Solicite **somente JSON válido**, seguindo os campos definidos no prompt, sem comentários ou blocos de Markdown em torno do JSON.
3. Confira cada registro em editora, catálogo, periódico ou repositório. Corrija nomes, edição, ano, DOI, páginas, idiomas e duplicações antes de usar a lista.
4. Salve o resultado em UTF-8 com o nome `dados.json` dentro da pasta do kit (Windows: Bloco de Notas → **Salvar como** → Codificação **UTF-8**; macOS: TextEdit → **Formatar → Converter em Texto Simples** antes de salvar; Linux: qualquer editor de texto).

Exemplo de solicitação genérica: `TEMA: história da escrita. RECORTE: estudos acadêmicos de 2015 a 2026; incluir artigos e livros, indicando DOI quando houver. Devolva somente o JSON no esquema do PROMPT-MESTRE.`

## 1.4. Gerar e exportar os resultados

Na pasta do kit, execute (no Windows, `py -3` no lugar de `python3`):

```bash
python3 gerar_bibliografia.py dados.json -o bibliografia.html --exportar-textos
```

O comando produz estes quatro arquivos:

| Arquivo de saída | Conteúdo |
|---|---|
| `bibliografia.html` | Página navegável, com abas por idioma e botões de exportação. |
| `bibliografia_totais.md` | Lista completa com numeração, categoria, condições de acesso e notas. |
| `bibliografia_totais-simplificada.md` | Somente as referências bibliográficas, uma por parágrafo. |
| `bibliografia_totais-simplificada.txt` | A mesma lista simples em texto puro. |

O argumento `--exportar-textos` salva arquivos correspondentes à aba *Resultados totais*. Para exportar **um idioma específico**, abra o HTML e utilize os botões da aba correspondente. A exportação simples mantém as informações bibliográficas existentes no campo `md` (inclusive DOI e URL), sem números, observações, categoria ou condição de acesso.

O script avisa, sem interromper a geração, quando encontra códigos de idioma ou de acesso fora do previsto, referências vazias ou marcadas `NÃO CONFIRMADO`. Corrija o JSON e rode o comando de novo.

## 1.5. Usar o kit diretamente em Claude, ChatGPT ou outra IA

É possível manter o conteúdo do `PROMPT-MESTRE.md` nas instruções de um projeto de IA, informando tema e recorte a cada pesquisa. Quando o JSON estiver revisado, anexe o ZIP e peça à IA **com ambiente de execução de código** que descompacte o arquivo, grave o JSON como `dados.json` e execute o mesmo comando Python da seção anterior. Solicite o retorno dos quatro arquivos de saída e do JSON para arquivamento. Se a ferramenta não executar código, faça a geração no computador.

O projeto pode ser feito no Claude, ChatGPT, Gemini, Grok ou serviço equivalente, desde que disponha dos recursos necessários; a disponibilidade depende da conta e da configuração. O passo a passo completo está no **Anexo A**, seção A.4.

## 1.6. Revisões em várias IAs e deduplicação

Opcionalmente, faça três rodadas: **levantamento**, **verificação independente** e **ampliação de lacunas**. Mantenha `dados_r1.json`, `dados_r2.json` e `novos_r3.json` para comparar resultados. Na fusão, use o `fundir_json.py`, que elimina referências textualmente idênticas:

```bash
python3 fundir_json.py dados_r2.json novos_r3.json -o dados.json --sem-nao-confirmados
```

Se `dados.json` já existir, o script não o substitui: escolha outro nome ou acrescente `--substituir`. Revise manualmente títulos com grafias distintas, traduções, reimpressões e edições. Concordância entre duas IAs não substitui a conferência documental. Os prompts de cada rodada estão no **Anexo A**, seção A.6.

## 1.7. Esquema de dados e solução de problemas

Cada referência JSON usa os campos `sk` (ordenação), `y` (ano), `lang` (idioma), `cat` (categoria), `acc` (acesso), `md` (referência), `note` (observação), `vlang` (variante) e `he` (marcação de texto da direita para a esquerda). O bloco `meta` reúne o cabeçalho e as notas gerais. O script cria um molde (sem substituir um arquivo existente):

```bash
python3 gerar_bibliografia.py --esquema -o dados.json
```

No Windows, use sempre `-o` em vez de `> dados.json`: no PowerShell 5, o redirecionamento grava o arquivo em UTF-16 e o JSON deixa de ser lido.

Se ocorrer `JSONDecodeError`, remova texto fora do JSON e confira vírgulas e aspas. Se faltar o script, descompacte novamente o ZIP completo. Se a página apresentar caracteres errados, confira a codificação UTF-8. Se uma aba estiver vazia, confirme os códigos de idioma nos registros. Para orientação adicional, consulte o **Anexo A — Manual detalhado do Kit Bibliográfico**, incluído também em arquivo separado no pacote.

# Seção 2 — Utilizar a planilha-modelo de controle bibliográfico

O arquivo **`modelo-controle-bibliografico.xlsx`**, incluído no pacote, é uma planilha de acompanhamento da pesquisa. Ele é independente do gerador HTML: **não existe importação automática do JSON ou do HTML na planilha**. A transferência das referências é manual.

## 2.1. Abrir o arquivo e compreender suas abas

Abra a planilha no **Microsoft Excel** (Windows ou macOS), no **LibreOffice Calc** (Windows, macOS e Linux) ou no **Google Planilhas** (navegador). No **Numbers** (macOS), o arquivo abre, mas as listas suspensas e a formatação condicional podem não ser preservadas. As abas são:

- **Controle bibliográfico**: modelo principal, com cabeçalho, filtros ativados, listas suspensas e 500 linhas prontas para preencher. As células M1:N9 mostram totais automáticos por status.
- **Exemplos fictícios**: demonstra os cinco status de acompanhamento sem utilizar dados pessoais ou publicações reais.
- **Instruções**: guia rápido incorporado à planilha.

Salve imediatamente uma cópia com nome descritivo, por exemplo `Controle_Bibliografico_Historia_da_Escrita.xlsx`, mantendo o modelo original intacto.

## 2.2. Preencher as onze colunas

| Coluna | Campo | O que registrar |
|---|---|---|
| A | Autor (sobrenome) | Sobrenome ou entrada principal da publicação. |
| B | Título (obra) | Título e subtítulo; diferencie edições quando necessário. |
| C | Ano | Ano de publicação. |
| D | Status | Um dos cinco valores da lista suspensa (Seção 2.4). |
| E | Arquivo Local | Nome exato do arquivo recebido e conferido, quando houver; de preferência com o caminho relativo (Seção 15). |
| F | Link Remoto / Busca | URL da editora, catálogo, repositório ou consulta realizada; DOI ou Stable URL. |
| G | Referência Completa (ABNT) | Referência bibliográfica verificada, proveniente do kit ou da fonte. |
| H | Tipo | Livro, artigo, capítulo, tese, dissertação etc. |
| I | Língua | Idioma da publicação. |
| J | Acesso Original | Condição editorial, pela lista suspensa: **Indefinido**, **Aberto**, **Parcial**, **Fechado** ou **Impresso** (os mesmos valores do campo `acc` do kit). |
| K | Observações | DOI, Stable URL, assinatura ou acesso institucional exigido, lacunas, versões, OCR e pendências. |

## 2.3. Passar a bibliografia do kit para a planilha

1. Abra `bibliografia_totais-simplificada.txt` (ou `.md`), gerado no kit.
2. Insira **uma obra por linha** na aba *Controle bibliográfico*.
3. Copie a referência completa e revisada para a **coluna G**; preencha A, B, C e H a partir da mesma referência.
4. Informe o idioma em I. Na coluna J, use o valor de `acc` do kit como ponto de partida, mas mantenha **Indefinido** até verificá-lo na fonte original. Condições como assinatura ou acesso institucional vão em **Observações**.
5. Inicie a coluna D como **Indefinido**; se a pesquisa já começou, escolha o status real correspondente.
6. Ao pesquisar, complete F com a fonte e E com o nome local quando um arquivo for obtido de forma autorizada.

**Importante:** não cole a lista simples inteira numa única célula e não presuma que o gerador preenche as demais colunas. A planilha não converte automaticamente referências textuais em registros estruturados.

## 2.4. Entender os cinco status

| Status | Quando utilizar |
|---|---|
| **Indefinido** | Referência cadastrada, busca ainda não iniciada. |
| **Não encontrado** | Pesquisa realizada, sem localização satisfatória nas fontes verificadas. |
| **Encontrado** | Registro, referência ou texto consultável identificado, mas sem arquivo local autorizado e conferido. |
| **Baixado** | Arquivo local obtido legalmente e verificado quanto à integridade e à identidade bibliográfica. |
| **Indisponível** | Material identificado, mas não acessível nas condições efetivas, por exemplo por restrição de acesso ou retirada. |

Uma obra encontrada no Perlego ou em empréstimo temporário não se torna automaticamente **Baixado**. Da mesma forma, **Acesso Original** (coluna J) descreve condições editoriais, enquanto **Status** (coluna D) descreve o andamento da pesquisa. No resumo M1:N9, **Total de pendências** soma tudo o que não está **Baixado**, inclusive as linhas sem status.

## 2.5. Pesquisar, filtrar e retomar a pesquisa

Os filtros já vêm ativados no cabeçalho: clique na seta de uma coluna para ver, por exemplo, apenas `Indefinido`, apenas `Não encontrado`, um idioma ou um tipo de material. Para exibir novamente todas as obras, limpe os filtros (Excel: **Dados → Limpar**; LibreOffice: **Dados → Mais filtros → Redefinir filtro**; Google Planilhas: menu do filtro → **Selecionar tudo**). Linhas ocultas por filtragem não foram excluídas. Não altere os nomes dos cinco status, para não comprometer as listas suspensas e os totais.

## 2.6. Concluir e compartilhar

Ao concluir cada linha, confirme os dados da referência, abra e verifique o arquivo quando houver, registre a URL de origem e anote restrições de licença ou de distribuição. Mantenha no compartilhamento público apenas uma **cópia do modelo em branco ou com exemplos fictícios**; a planilha preenchida pelo pesquisador pode incluir registros pessoais ou contextos de pesquisa privada.

# Seção 3 — Onde pesquisar: diretório de fontes acadêmicas

Esta seção reúne fontes para localizar **livros, capítulos, artigos, teses, dissertações, periódicos e documentos históricos**. Nem toda plataforma oferece o texto integral: algumas **indexam referências**, outras **hospedam arquivos**, outras exigem **assinatura ou vínculo institucional**. As Seções 8 a 14 detalham o uso das principais.

## 3.1. Como escolher onde pesquisar

1. Abra a planilha de controle bibliográfico e selecione uma referência com status **Indefinido** ou **Não encontrado**.
2. Copie o **sobrenome** do autor e **duas ou três palavras distintivas** do título.
3. Monte a consulta conforme a **Seção 4**: o padrão geral é `"SOBRENOME" AND "PALAVRAS DO TÍTULO"`, com `AND "ANO"` opcional, ajustado à sintaxe de cada plataforma.
4. Examine os resultados, conferindo **autor, título, ano, edição, DOI/ISBN** e, quando possível, a fonte editorial.
5. Registre a página encontrada na coluna **Link Remoto / Busca** da planilha; depois de obter e conferir um arquivo autorizado, preencha **Arquivo Local** e altere o status para **Baixado**.
6. Se não encontrar o texto integral, siga a **Seção 3.9**.

## 3.2. Buscadores acadêmicos globais e catálogos

| Plataforma | Uso principal |
|---|---|
| [Google Acadêmico](https://scholar.google.com/) | Busca abrangente por artigos, capítulos, livros e citações. |
| [Semantic Scholar](https://www.semanticscholar.org/) | Busca e descoberta de publicações científicas. |
| [BASE](https://www.base-search.net/) | Pesquisa em recursos acadêmicos e repositórios. |
| [CORE](https://core.ac.uk/) | Descoberta de textos depositados em acesso aberto. |
| [OpenAlex](https://openalex.org/) | Catálogo aberto de obras, autores, instituições e citações. |
| [Dimensions](https://www.dimensions.ai/) | Descoberta de publicações e relações entre resultados de pesquisa. |
| [WorldCat](https://search.worldcat.org/) | Localização de exemplares físicos e digitais em bibliotecas. |
| [Science.gov](https://www.science.gov/) | Pesquisa em fontes científicas de órgãos federais dos EUA. |
| [Crossref Metadata Search](https://search.crossref.org/) | Identificação e conferência de DOI e metadados (Seção 13). |

## 3.3. Bases e editoras com conteúdo aberto e/ou por assinatura

| Plataforma | Enfoque |
|---|---|
| [JSTOR](https://www.jstor.org/) | Humanidades, ciências sociais, periódicos e livros (Seção 11.1). |
| [Perlego](https://www.perlego.com/) | Biblioteca digital por assinatura, semelhante a um serviço de streaming de livros (Seção 11.2). |
| [Scopus](https://www.scopus.com/) | Indexação, resumos e citações. |
| [Web of Science](https://www.webofscience.com/) | Indexação, citações e análise bibliométrica. |
| [ScienceDirect](https://www.sciencedirect.com/) | Revistas e livros da Elsevier. |
| [Springer Nature Link](https://link.springer.com/) | Revistas, livros e capítulos acadêmicos. |
| [Wiley Online Library](https://onlinelibrary.wiley.com/) | Conteúdo acadêmico multidisciplinar. |
| [IEEE Xplore](https://ieeexplore.ieee.org/) | Engenharia, computação e tecnologia. |
| [ACM Digital Library](https://dl.acm.org/) | Computação, conferências e periódicos. |
| [EBSCOhost](https://www.ebsco.com/products/research-databases) | Busca em bases contratadas por bibliotecas. |
| [ProQuest](https://www.proquest.com/) | Periódicos, jornais, teses e dissertações. |
| [Project MUSE](https://muse.jhu.edu/) | Humanidades e ciências sociais. |

**Acesso institucional:** o Portal de Periódicos da CAPES reúne recursos disponíveis a instituições participantes. O acesso remoto a conteúdos contratados pode exigir autenticação institucional via CAFe; o acesso ao portal não garante que todas as publicações estejam liberadas para qualquer visitante (Seção 12.3).

## 3.4. Brasil e América Latina

| Plataforma | Uso principal |
|---|---|
| [Portal de Periódicos CAPES](https://www.periodicos.capes.gov.br/) | Pesquisa e acesso a bases, periódicos e livros, segundo as condições de cada instituição. |
| [SciELO](https://scielo.org/) | Periódicos científicos de diversos países. |
| [BDTD](https://bdtd.ibict.br/) | Teses e dissertações de instituições brasileiras. |
| [Oasisbr](https://oasisbr.ibict.br/) | Produção científica em repositórios e fontes abertas. |
| [Redalyc](https://www.redalyc.org/) | Periódicos de acesso aberto, sobretudo ibero-americanos. |
| [LA Referencia](https://www.lareferencia.info/) | Rede latino-americana de repositórios. |
| [BVS](https://bvsalud.org/) | Literatura científica e técnica em saúde. |
| [Portal Domínio Público](http://www.dominiopublico.gov.br/) | Obras em domínio público ou disponibilizadas com autorização. |

## 3.5. Acesso aberto, preprints e diretórios

| Plataforma | Uso principal |
|---|---|
| [arXiv](https://arxiv.org/) | Preprints principalmente de física, matemática e áreas afins. |
| [bioRxiv](https://www.biorxiv.org/) / [medRxiv](https://www.medrxiv.org/) | Preprints em biologia e saúde; podem não ter revisão por pares. |
| [SSRN](https://www.ssrn.com/) | Trabalhos em ciências sociais, direito e outras áreas. |
| [DOAJ](https://doaj.org/) | Diretório de periódicos em acesso aberto. |
| [DOAB](https://www.doabooks.org/) | Diretório de livros acadêmicos de acesso aberto. |
| [PubMed Central](https://pmc.ncbi.nlm.nih.gov/) | Texto integral de literatura biomédica. |
| [ERIC](https://eric.ed.gov/) | Literatura de pesquisa em educação. |
| [Zenodo](https://zenodo.org/) | Publicações, conjuntos de dados e outros produtos de pesquisa. |
| [HAL](https://hal.science/) | Repositório multidisciplinar, especialmente europeu. |
| [Unpaywall](https://unpaywall.org/) | Indica, a partir do DOI, cópias de acesso aberto em fontes autorizadas. |

## 3.6. Bibliotecas digitais e acervos históricos

| Plataforma | Uso principal |
|---|---|
| [Internet Archive](https://archive.org/) | Textos, livros digitalizados e outros materiais, com modalidades variáveis de consulta e empréstimo (Seção 8). |
| [Internet Archive Scholar](https://scholar.archive.org/) | Busca no texto integral de artigos e documentos acadêmicos preservados pelo Internet Archive. |
| [Wayback Machine](https://web.archive.org/) | Versões preservadas de páginas e sites; útil para recuperar páginas de revistas ou repositórios que saíram do ar. |
| [HathiTrust](https://www.hathitrust.org/) | Livros digitalizados, com condições de visualização variáveis. |
| [Project Gutenberg](https://www.gutenberg.org/) | Livros eletrônicos, com ênfase em domínio público. |
| [Europeana](https://www.europeana.eu/) | Patrimônio cultural digital europeu. |
| [Gallica](https://gallica.bnf.fr/) | Acervos da Biblioteca Nacional da França. |
| [World Digital Library — acervo histórico](https://www.loc.gov/collections/world-digital-library/) | Coleção hoje hospedada na Library of Congress; o projeto deixou de operar como site independente em 2021. |

O Wayback Machine não se confunde com a busca de livros e documentos do acervo principal do Internet Archive: na página inicial de `archive.org`, são campos de pesquisa diferentes.

## 3.7. Especializadas em Ciências Humanas

### Religião, Teologia e textos religiosos

[Atla Religion Database](https://www.atla.com/), [Index Theologicus (IxTheo)](https://ixtheo.de/), Religious and Theological Abstracts, [Globethics](https://www.globethics.net/), [Sacred Texts](https://sacred-texts.com/), [Sefaria](https://www.sefaria.org/), [Quran.com](https://quran.com/), [Altafsir](https://www.altafsir.com/), [CBETA](https://www.cbeta.org/) e Access to Insight. Repositórios institucionais e revistas das faculdades e universidades também devem ser pesquisados.

### Literatura, crítica literária e estudos culturais

MLA International Bibliography, Literature Online (LION), Project MUSE, [Persée](https://www.persee.fr/), [Biblioteca Brasiliana Guita e José Mindlin](https://digital.bbm.usp.br/), [Biblioteca Virtual Miguel de Cervantes](https://www.cervantesvirtual.com/), [Biblioteca Nacional Digital](https://bndigital.bn.gov.br/) e Portal Domínio Público.

### Filologia, linguística e estudos clássicos

L'Année Philologique, [Perseus Digital Library](https://www.perseus.tufts.edu/), [Thesaurus Linguae Graecae](https://stephanus.tlg.uci.edu/), PHI Latin Texts, LLBA, [Glottolog](https://glottolog.org/), Biblioteca Digital Curt Nimuendajú e [Trismegistos](https://www.trismegistos.org/).

### Agregadores europeus e edições históricas

[OpenEdition](https://www.openedition.org/), [DigiZeitschriften](https://www.digizeitschriften.de/) e [Monumenta Germaniae Historica](https://www.mgh.de/).

**Importante:** algumas bases especializadas identificam referências ou oferecem ferramentas de leitura, mas não disponibilizam o arquivo integral para download.

## 3.8. Redes acadêmicas, comunidades e plataformas alternativas

- **Redes de pesquisadores:** [ResearchGate](https://www.researchgate.net/) e [Academia.edu](https://www.academia.edu/), onde pode haver versões depositadas pelos autores ou opções para solicitar textos.
- **Compartilhamento e publicações digitais:** [Scribd](https://www.scribd.com/) (Seção 11.3), [SlideShare](https://www.slideshare.net/), Docero, Passei Direto, [Issuu](https://issuu.com/), [Calaméo](https://www.calameo.com/) e [Studocu](https://www.studocu.com/). Verifique qualidade bibliográfica, procedência, direitos e condições de acesso.
- **Comunidades:** grupos e canais do Telegram (Seção 9) e servidores do Discord (Seção 10).
- **Agregadores não oficiais frequentemente associados a acervos não autorizados:** Anna's Archive, Sci-Hub, Library Genesis e Z-Library (Seções 11.4 a 11.6). A presença de um título nesses catálogos não prova a legitimidade da disponibilização nem a segurança do arquivo.

## 3.9. Quando o arquivo não estiver disponível

1. Procure pelo **DOI** ou pelo título no [Unpaywall](https://unpaywall.org/), que indica cópias de acesso aberto disponibilizadas em fontes autorizadas.
2. Consulte repositórios da universidade do autor, a página oficial do periódico e o catálogo da biblioteca.
3. Verifique se existe uma versão **preprint** ou **postprint** disponibilizada legitimamente.
4. Solicite uma cópia ao autor, ou consulte os serviços de empréstimo entre bibliotecas e de empréstimo digital autorizados.
5. Se não houver acesso, preserve o registro bibliográfico na planilha, atualizando o status para **Encontrado** ou **Indisponível**, conforme o caso; não registre como **Baixado** um arquivo não obtido.

A lista completa de alternativas está na Seção 11.8.

## 3.10. Observações sobre este diretório

As fontes foram organizadas a partir de uma lista preliminar e conferidas pontualmente; **isso não significa que a operação, a disponibilidade, os preços ou os acervos de todos os serviços tenham sido verificados individualmente**. Endereços e condições de acesso mudam com frequência.

Fontes oficiais consultadas para pontos específicos (26/11/2026):

- [JSTOR — Introduction to Searching](https://support.jstor.org/hc/en-us/articles/360000063528-An-Introduction-to-Searching-on-JSTOR)
- [Portal CAPES — acesso remoto via CAFe](https://www.periodicos.capes.gov.br/images/documents/Orientacoes_para_o_acesso_remoto_via_CAFe.pdf)
- [BDTD — site do Ibict](https://www.bdtd.ibict.br/)
- [Library of Congress — World Digital Library](https://www.loc.gov/collections/world-digital-library/about-this-collection/)
- [Unpaywall — FAQ](https://unpaywall.org/faq)

# Seção 4 — Formular consultas bibliográficas

## 4.1. Pesquisar com o mínimo necessário

Comece com o sobrenome do autor + duas ou três palavras distintivas do título. Acrescente o ano quando houver resultados demais. Experimente também o título completo entre aspas, variantes de transliteração e, quando aplicável, palavras em outros idiomas.

**Padrão geral:** `"SOBRENOME" AND "PALAVRAS DO TÍTULO"` — e, opcionalmente, `AND "ANO"`.

**Exemplo:** `"Cross" AND "Canaanite Myth" AND "1973"`

## 4.2. Adaptar o padrão a cada plataforma

O significado de `AND`, `OR`, aspas e outros operadores depende de cada plataforma:

| Onde | Como escrever a consulta | Exemplo |
|---|---|---|
| Internet Archive (Seção 8) | Aceita aspas e `AND` em maiúsculas | `"Cross" AND "Canaanite Myth"` |
| JSTOR (Seção 11.1) | Aspas e `AND` na busca por palavras-chave; ou **Advanced Search** | `"Cross" AND "Canaanite Myth"` |
| Google e Google Acadêmico (Seção 14) | Termos separados por espaço; `AND` é desnecessário | `"Cross" "Canaanite Myth" 1973` |
| Repositórios e revistas (Seções 12 e 13) | Varia; prefira os campos separados de autor e título | autor: `Cross` · título: `Canaanite Myth` |
| Telegram — pesquisa da conversa (Seção 9.1) | Uma palavra ou expressão simples | `Canaanite` |
| Telegram File Downloader (Seção 9.3) | Palavras separadas por espaço, **sem** `AND`, `OR` ou aspas; todas devem estar no nome do arquivo | `canaanite myth` |
| Discord (Seção 10) | Palavras simples e filtros nativos (`in:`, `has:`) | `Canaanite has:file` |

## 4.3. Refinar e conferir

Diferencie livros de resenhas, apresentações, sumários e registros de catálogo. Compare a autoria, o ano, a editora, o ISBN/DOI, a extensão e a edição. Se não localizar o arquivo, registre a referência e continue a busca em um repositório ou biblioteca.

# Seção 5 — Conferir livros e artigos em catálogos

Pesquise em catálogos bibliográficos, Google Acadêmico, WorldCat, OpenAlex ou páginas de editoras para confirmar os metadados. Uma ficha de catálogo pode identificar a obra mesmo quando o texto integral não está disponível.

Registre o identificador persistente disponível: DOI para artigos, ISBN para livros ou endereço permanente do catálogo. Uma obra **localizada** não deve ser marcada como **Baixado** se você ainda não recebeu e conferiu um arquivo autorizado.

# Seção 6 — Diferenciar modalidades de acesso

| Modalidade | O que significa para a pesquisa | Na planilha (coluna J / Observações) |
|---|---|---|
| Acesso aberto | Consulta e eventual download conforme a licença | **Aberto** |
| Domínio público | Uso condicionado à legislação e à edição específica | **Aberto**; anote “domínio público” |
| Prévia ou empréstimo digital | Acesso parcial ou temporário, sujeito a prazo e restrições | **Parcial**; anote a modalidade |
| Institucional | Acesso vinculado a biblioteca ou instituição | **Fechado**; anote “acesso institucional” |
| Assinatura | Leitura disponibilizada mediante contrato | **Fechado**; anote o serviço |
| Somente impresso | Sem cópia digital conhecida | **Impresso** |
| Registro bibliográfico | Metadados existentes, sem garantia de texto integral | **Indefinido** até verificar |

Ao utilizar serviços com leitura apenas em aplicativo, conserve o link, a referência e a anotação de disponibilidade. Não transforme empréstimos temporários em arquivos permanentes nem redistribua cópias em desacordo com as regras do serviço.

# Seção 7 — Priorizar fontes e registrar resultados

1. Consulte primeiro fontes oficiais e de acesso aberto.
2. Procure repositórios institucionais e bibliotecas digitais.
3. Verifique catálogos, bases por assinatura e empréstimo.
4. Utilize redes acadêmicas, comunidades e plataformas de terceiros apenas conforme suas condições de acesso e direitos de uso.
5. Confira os metadados, salve o link de origem e atualize a planilha.

**Regra operacional:** o status deve descrever o resultado efetivamente confirmado, não o resultado esperado.

# Seção 8 — Pesquisa e consulta no Internet Archive

**Site:** https://archive.org/

## 8.1. Localizar a publicação

Abra o Internet Archive e use o campo de pesquisa do acervo (não o do Wayback Machine). Pesquise pelo sobrenome do autor e parte do título, no padrão da Seção 4 — por exemplo, `"Cross" AND "Canaanite Myth"`. Examine os resultados e abra o registro correto. Verifique os metadados e compare-os com a referência registrada na planilha.

## 8.2. Identificar as opções disponíveis

Na página do item, procure **Download Options**. Quando houver PDF ou EPUB de acesso aberto, escolha o formato apropriado. A opção **Show All** exibe a listagem técnica de todos os arquivos do item, sem alterar suas permissões de uso. Muitos livros digitalizados já trazem PDF com OCR.

## 8.3. Diferenciar acesso aberto e empréstimo

Os botões **Borrow**, **Borrow for 14 days**, **Return now** e os avisos de indisponibilidade indicam condições distintas:

- **Acesso aberto:** o item exibe as opções de download sem exigir empréstimo.
- **Empréstimo de 1 hora:** leitura apenas no navegador (BookReader), renovável. Nem todo item oferece essa modalidade.
- **Empréstimo de 14 dias:** leitura no navegador ou, quando oferecido, download de um arquivo **criptografado** (LCP) para leitores compatíveis, como o [Thorium Reader](https://thorium.edrlab.org/) (Windows, macOS e Linux). O arquivo deixa de abrir quando o empréstimo termina.
- **Lista de espera:** quando todas as cópias estão emprestadas.

É preciso ter uma conta gratuita no Internet Archive para emprestar. Empréstimo não equivale a licença para manter ou distribuir cópias permanentes. Instruções oficiais: https://help.archive.org/help/borrowing-from-the-lending-library/

## 8.4. Extensão opcional de navegador

Há uma extensão de terceiros denominada **Internet Archive Downloader**, documentada em https://github.com/elementdavv/internet_archive_downloader, para Chrome, Edge e Firefox. Seu uso e sua compatibilidade dependem da versão do navegador, das políticas de instalação, do tipo de item e das autorizações de acesso. O manual não exige sua instalação nem detalha seu uso, e não orienta modificações nas políticas de segurança do navegador. Use-a somente nos limites das condições do Internet Archive.

## 8.5. Conferir o arquivo

Se um download autorizado for concluído, abra o PDF ou EPUB e verifique título, número de páginas, legibilidade, presença de páginas ausentes e possibilidade de pesquisar o texto (Seção 16.2). Um PDF selecionável pode conter OCR imperfeito. Registre **Arquivo Local**, **Link Remoto / Busca** e o status correto na planilha. Um item disponível apenas por empréstimo fica como **Encontrado**, com a modalidade anotada em **Observações**.

# Seção 9 — Pesquisa bibliográfica no Telegram

**Objetivo.** Localizar referências e, quando permitido, documentos publicados em grupos e canais do Telegram e registrar os resultados na planilha de controle bibliográfico. A seção traz a pesquisa manual (9.1), uma lista ilustrativa de comunidades (9.2) e um guia completo, que pode ser lido sozinho, para usar o aplicativo **Telegram File Downloader** no Windows, no macOS ou no Linux (9.3).

## 9.1. Pesquisa manual pelo Telegram

1. Abra um grupo ou canal ao qual sua conta tenha acesso e use a lupa de pesquisa da conversa (no computador, também `Ctrl + F` no Windows e no Linux ou `Command + F` no macOS).
2. Procure primeiro pelo sobrenome do autor, depois por palavras distintivas do título ou do nome do arquivo. Nos aplicativos, a aba **Arquivos** (ou **Files**) do perfil do grupo lista apenas os documentos.
3. Confira a identificação da publicação em fontes acadêmicas, editoras ou catálogos.
4. Quando o arquivo estiver legitimamente disponível, salve-o e confira o conteúdo. Na planilha, registre o endereço da mensagem e o nome do arquivo; use `Encontrado` para um resultado ainda não baixado e `Baixado` após conferir o arquivo.

## 9.2. Catálogo ilustrativo de comunidades

Os identificadores abaixo foram transcritos de capturas de consulta e servem para orientar a pesquisa; **não são uma lista garantidamente acessível**, e a possibilidade de obter documentos depende das permissões e dos direitos aplicáveis. Os números são os IDs **exibidos** nas capturas, aceitos diretamente pelo Telegram File Downloader. Usernames marcados “—” não constavam das capturas; o da última linha estava cortado e precisa ser confirmado no próprio Telegram.

| Nome exibido | Tipo | Username | ID exibido |
|---|---|---|---|
| LIVROS BÍBLICOS DIGITAIS | Supergrupo | livrosbiblicosdigitais | 1413654120 |
| בית המדרש ספרי קודש | Supergrupo | SifreiKodesh | 1274127656 |
| VEM PARA E.B.D. Escola Bíblica Dominical | Canal | vempraescoladominical | 2049946808 |
| 100.000 LIBROS CRISTIANOS | Canal | libros_cristianos_Bpb | 1968101143 |
| Theological Library | Canal | — | 2205662427 |
| druid 1 | Canal | arteume1 | 1290227747 |
| Biblioteca Teológica apologética escola do deserto 1 | Canal | cmu1169 | 1493414035 |
| LIVRARIA TEOLÓGICA DIGITAL | Canal | — | 1244432180 |
| Biblioteca de teologia e filosofia 01 | Canal | bibliotecadorabino | 1112802407 |
| Biblioteca de teologia e filosofia (nome incompleto na captura) | Canal | a confirmar | 1299397506 |

**Para usar a lista no aplicativo (Seção 9.3, etapa 3):** depois de entrar nas comunidades pela sua conta, copie os IDs separados por vírgula, por exemplo:

```text
1413654120, 1274127656, 2049946808, 1968101143, 2205662427
```

Se o programa avisar que uma fonte está inacessível, confirme se a sua conta participa dela; se avisar que um ID é ambíguo, use o ID completo indicado na mensagem.

## 9.3. Como baixar documentos do Telegram passo a passo (Telegram File Downloader v1.3.0)

<!-- incluir: guia_telegram.md nivel=1 sem-titulo -->

## 9.4. Registro na planilha e precauções

Anote o título e o autor verificados, a origem (grupo ou canal), o caminho relativo do arquivo (por exemplo, `downloads/-1002345678901/estudos.pdf`), o eventual arquivo com OCR e os direitos de uso. Antes de arquivar, mova o documento para a estrutura de pastas da Seção 15. A presença no Telegram não prova licença para redistribuição. Não compartilhe `config.json` nem arquivos `.session`, que contêm dados de autenticação. A versão independente deste guia está no pacote como `Como_baixar_documentos_do_Telegram_passo_a_passo` (`.pdf`, `.html` e `.md`).

# Seção 10 — Pesquisa de materiais acadêmicos no Discord

**Objetivo.** Localizar referências bibliográficas e arquivos de pesquisa compartilhados em servidores do Discord, conferir seus dados e registrar o resultado na planilha de controle bibliográfico. O Discord funciona no navegador e nos aplicativos para Windows, macOS, Linux, Android e iOS.

## 10.1. Servidores indicados

- https://discord.gg/wkz8SCtq
- https://discord.gg/SBAmGFvU2

**Observação:** são convites fornecidos como referência. Sua validade, os nomes dos servidores e as permissões atuais não foram confirmados; um convite pode expirar ou exigir aprovação.

## 10.2. Entrar em um servidor

Abra um dos convites no navegador ou no aplicativo Discord. Entre em sua conta e, se o convite estiver ativo, aceite-o. Leia as regras do servidor e verifique quais canais estão disponíveis para pesquisa.

## 10.3. Escolher os termos de pesquisa

Consulte a planilha e identifique o sobrenome do autor e duas ou três palavras características do título. Comece pelo sobrenome ou por uma expressão distintiva do título, por exemplo, `Canaanite Myth` ou `Cross`. Se houver poucos resultados, experimente uma expressão mais ampla.

**Dica:** a sintaxe booleana usada no Internet Archive e no JSTOR não vale no Discord (Seção 4.2). Utilize os filtros nativos.

## 10.4. Utilizar a pesquisa do Discord

No computador, clique na barra de pesquisa no canto superior direito do servidor (atalho: `Ctrl + F` no Windows e no Linux, `Command + F` no macOS). No aplicativo móvel, toque na lupa. Pesquise o termo escolhido e, quando necessário, refine os resultados por canal, autor ou tipo de conteúdo.

Os filtros incluem `in:` (canal), `from:` (autor da mensagem) e `has:` (tipo de conteúdo). `has:file` localiza mensagens com anexos e `has:link`, mensagens com links. Os filtros disponíveis podem variar conforme a versão do aplicativo.

## 10.5. Conferir a publicação

Abra a mensagem correspondente e compare autor, título, ano, edição e idioma com a referência na planilha. Verifique se o material é um arquivo anexado, um link para um repositório ou apenas uma indicação bibliográfica.

Não execute arquivos desconhecidos (`.exe`, `.bat`, `.scr`, `.dmg`, `.app`, `.sh` e similares). Prefira fontes de procedência verificável e baixe somente materiais cujo acesso e uso sejam permitidos.

## 10.6. Atualizar a planilha

Na aba **Controle bibliográfico**, atualize:

- **Status:** `Encontrado` quando houver um registro ou acesso identificado; `Baixado` quando um arquivo autorizado tiver sido efetivamente obtido e conferido.
- **Link Remoto / Busca:** endereço da mensagem (menu da mensagem → **Copiar link da mensagem**) ou da página onde a publicação foi localizada.
- **Arquivo Local:** nome do arquivo, se houver um download concluído.
- **Observações:** nome do servidor, canal, versão da obra ou limitações de acesso.

O material pode permanecer com status `Não encontrado` ou `Indisponível`, conforme o resultado da pesquisa e as condições de acesso verificadas.

## 10.7. Observações finais

A pesquisa no Discord depende da participação no servidor e das permissões de leitura concedidas à conta. Arquivos removidos, mensagens apagadas ou canais privados podem não aparecer nos resultados. Links de convite e de anexos podem deixar de funcionar com o tempo.

**Fonte de referência para o funcionamento da pesquisa:** Discord Support, *How to Use Search on Discord* — https://support.discord.com/hc/en-us/articles/115000468588-How-to-Use-Search-on-Discord

# Seção 11 — Pesquisa em bibliotecas digitais e plataformas especializadas

**Objetivo:** localizar livros, artigos, teses e outros documentos acadêmicos em bases especializadas, identificar as condições de acesso e atualizar a planilha bibliográfica.

> **Antes de começar:** tenha aberta a planilha de controle bibliográfico. Para cada publicação, use o sobrenome do autor, duas ou três palavras distintivas do título e, quando disponível, o DOI, o ISBN ou um endereço permanente. Confira sempre os metadados e a edição correta.

## 11.1. JSTOR — Artigos e livros acadêmicos

**Site:** https://www.jstor.org/

O JSTOR reúne periódicos, artigos e livros, com forte presença das Ciências Humanas e Sociais. Parte do acervo é aberta; outros documentos exigem acesso institucional ou condições específicas.

1. Abra o JSTOR e digite o sobrenome do autor e palavras distintivas do título. Exemplo: `"Cross" AND "Canaanite Myth"`.
2. Se houver muitos resultados, utilize **Advanced Search** ou filtros por tipo, data, disciplina e disponibilidade.
3. Abra o resultado mais compatível e confira autor, título, periódico ou livro, ano, volume e páginas.
4. Copie o **DOI**, quando houver, ou a **Stable URL** do registro; o endereço permanente tem a forma `https://www.jstor.org/stable/IDENTIFICADOR`.
5. Se a opção **Download PDF** estiver disponível para sua conta ou instituição, use-a para baixar o documento autorizado. Caso contrário, registre a referência e verifique alternativas de acesso institucional ou aberto.

**Planilha:** registre o DOI ou a Stable URL na coluna **Link Remoto / Busca**; use **Encontrado** enquanto não houver arquivo local e **Baixado** apenas após obter e conferir o PDF nas condições permitidas.

Documentação: https://support.jstor.org/hc/en-us/articles/115004581487-Searching-Finding-Content-You-Have-Access-To

## 11.2. Perlego — Biblioteca digital por assinatura

**Site:** https://www.perlego.com/

O Perlego é pago e funciona como um “Netflix de livros”: o assinante consulta os títulos incluídos no plano sem comprar cada obra separadamente. É uma ótima fonte para **localizar e ler livros acadêmicos e profissionais**, inclusive quando não há versão de acesso aberto.

1. Entre no Perlego e pesquise **autor, título ou ISBN**.
2. Confira a edição e o idioma antes de abrir a obra.
3. Com uma assinatura que inclua o título, utilize a leitura no navegador (Windows, macOS ou Linux) ou as funções de estudo oferecidas.
4. Quando houver acesso offline, ele é feito pelo **aplicativo móvel do Perlego**; os livros permanecem dentro do aplicativo e não são fornecidos como PDF ou EPUB transferíveis para a pasta de pesquisa.
5. Copie o endereço do registro para manter a localização da obra na planilha.

**Planilha:** quando a obra estiver acessível somente no Perlego, use **Encontrado**, marque **Fechado** em **Acesso Original** e registre em **Observações**: `Consulta por assinatura (Perlego); arquivo independente não baixado`. Não use **Baixado** apenas porque o aplicativo permite leitura offline.

Documentação: [como funciona o acesso](https://help.perlego.com/en/articles/16380239-how-does-book-access-work-on-perlego) e [limitações do download offline](https://publishers.perlego.com/en/support/can-users-download-books-on-perlego).

## 11.3. Scribd — Documentos compartilhados

**Site:** https://pt.scribd.com/

O Scribd hospeda documentos enviados por usuários. Alguns podem ser lidos ou baixados gratuitamente; outros exigem assinatura, e a permissão de download também depende das configurações do documento.

1. Pesquise por título, autor ou palavras características.
2. Abra o documento e confira suas informações, a qualidade do material e sua procedência.
3. Procure a opção **Download**. Se estiver disponível e o download for autorizado, siga a operação indicada pela plataforma.
4. Se o botão não aparecer, não considere que o arquivo está disponível para obtenção direta.
5. Registre o endereço da página e o resultado da busca na planilha.

**Planilha:** `Encontrado` para documento localizado, mas não baixado; `Baixado` somente depois de conferir um download autorizado; registre a necessidade de assinatura nas observações.

Documentação: https://support.scribd.com/hc/en-us/articles/30718664900500-Downloading-documents-from-Scribd

## 11.4. Anna's Archive — Índice e agregador alternativo

**Endereço fornecido para consulta:** https://annas-archive.pk/

A plataforma reúne e indexa registros de livros e outros materiais de diferentes fontes. Pode auxiliar na identificação de **título, autor, edição, idioma e ISBN**, mas a presença de um arquivo no índice não comprova a autorização de sua distribuição. Os domínios desse tipo de serviço mudam com frequência.

1. Pesquise os dados bibliográficos da obra.
2. Compare as edições e os identificadores encontrados com a referência original.
3. Use os metadados para procurar a publicação em editoras, catálogos, bibliotecas universitárias ou repositórios que ofereçam acesso autorizado.
4. Registre a localização e eventuais divergências na planilha.

**Atenção:** alguns acervos alternativos incluem obras disponibilizadas sem autorização dos titulares dos direitos. O manual não descreve formas de contornar restrições de acesso.

## 11.5. Sci-Hub — Artigos acadêmicos por DOI ou Stable URL

**Endereço consultado:** https://sci-hub.box/ (acessível na verificação de 26/11/2026; os domínios mudam com frequência).

O Sci-Hub é usado para **baixar artigos científicos e acadêmicos em PDF**, principalmente de periódicos. A pesquisa é feita pelo identificador do artigo:

- o **DOI**, por exemplo `10.xxxx/identificador` (padrão ilustrativo, não um DOI real); ou
- a **Stable URL do JSTOR**, por exemplo `https://www.jstor.org/stable/IDENTIFICADOR` (padrão ilustrativo).

1. Identifique o **DOI** na referência bibliográfica ou na página oficial do periódico; se o artigo estiver no JSTOR, copie também a **Stable URL** (Seção 11.1).
2. Antes, verifique fontes autorizadas de texto integral: **Unpaywall, Portal CAPES, repositórios institucionais e páginas dos autores** (Seção 11.8).
3. Se usar a plataforma, confira se o PDF corresponde exatamente ao artigo desejado (autor, título, periódico, volume, páginas e DOI).

**Atenção:** o Sci-Hub é uma fonte não oficial; disponibiliza textos que as editoras oferecem sob assinatura, sem autorização dos titulares dos direitos autorais, e seu uso pode ser ilegal em diversos países. Não presuma que o arquivo seja licenciado, de acesso aberto ou redistribuível. Na planilha, confirme os metadados na fonte editorial e registre a procedência em **Observações**.

## 11.6. Z-Library — Catálogo alternativo de livros

**Endereço mencionado:** https://z-lib.gd/

A Z-Library é conhecida por indexar e distribuir livros digitais. Existem muitos domínios semelhantes e páginas impostoras. O manual a registra como plataforma alternativa, sem recomendar downloads de material protegido sem autorização.

Para uma obra identificada ali, confira o título, o autor, o ISBN e a edição; utilize essas informações para procurar o exemplar em bibliotecas, editoras, serviços de empréstimo e fontes de acesso aberto.

## 11.7. DocDownloader e serviços externos de documentos

**Endereço informado:** https://docdownloader.com/

Ferramentas externas que anunciam downloads de documentos de outros serviços não são necessariamente afiliadas a essas plataformas. Seu funcionamento pode mudar, e a divulgação pública de um documento não implica autorização automática para copiá-lo.

Priorize o botão oficial de download do serviço em que o arquivo está hospedado. Não forneça credenciais de conta a serviços desconhecidos nem instale executáveis ou extensões sem verificar sua procedência.

## 11.8. Alternativas acadêmicas antes de classificar uma obra como indisponível

Se não conseguir o documento nas plataformas anteriores, pesquise novamente utilizando **DOI, título entre aspas, autor e ISBN**, preferencialmente em:

- **Portal CAPES:** https://www.periodicos.capes.gov.br/ (acesso depende da instituição);
- **Unpaywall:** https://unpaywall.org/;
- **DOAJ:** https://doaj.org/ (periódicos de acesso aberto);
- **DOAB:** https://www.doabooks.org/ (livros acadêmicos de acesso aberto);
- **CORE:** https://core.ac.uk/ (agregação de publicações de acesso aberto);
- **Internet Archive Scholar:** https://scholar.archive.org/;
- **Repositórios institucionais** de universidades e faculdades (Seção 12);
- **Páginas dos próprios autores**, que podem disponibilizar versões autorizadas ou aceitar pedidos de cópia para fins acadêmicos.

## 11.9. Registro final na planilha

Após cada pesquisa, atualize a mesma linha da bibliografia:

| Campo | O que registrar |
|---|---|
| **Autor / Título / Ano** | Metadados conferidos na publicação. |
| **Status** | `Indefinido`, `Não encontrado`, `Encontrado`, `Baixado` ou `Indisponível`. |
| **Arquivo Local** | Nome exato do PDF, EPUB ou outro arquivo obtido, quando houver. |
| **Link Remoto / Busca** | Página do registro, DOI, Stable URL ou link institucional. |
| **Acesso Original** | `Aberto`, `Parcial`, `Fechado` ou `Impresso`, conforme a fonte (Seção 6). |
| **Observações** | Fonte consultada, assinatura ou acesso institucional exigido, edição e ressalvas. |

**Regra prática:** uma publicação **localizada** em um catálogo ou serviço de leitura por assinatura permanece `Encontrado` se não houver arquivo local obtido; ela só passa a `Baixado` quando o arquivo tiver sido efetivamente salvo e conferido de forma autorizada.

# Seção 12 — Repositórios institucionais e portais acadêmicos

**Objetivo.** Localizar, consultar e baixar, quando disponíveis, teses, dissertações, artigos, livros e outros materiais acadêmicos a partir de repositórios universitários, bibliotecas digitais institucionais e portais científicos.

## 12.1. Onde pesquisar

### Brasil

| Fonte | Endereço | Conteúdo e condição de acesso |
|---|---|---|
| Portal de Periódicos da CAPES | https://www.periodicos.capes.gov.br/ | Artigos, periódicos, livros e bases científicas. Há recursos abertos e conteúdos assinados acessíveis por instituições participantes. |
| BDTD — Biblioteca Digital Brasileira de Teses e Dissertações | https://bdtd.ibict.br/ | Registros de teses e dissertações de instituições brasileiras; normalmente encaminha ao repositório institucional que hospeda o documento. |
| Oasisbr — Portal Brasileiro de Publicações e Dados Científicos em Acesso Aberto | https://oasisbr.ibict.br/vufind/ | Publicações científicas, teses, dissertações e dados em acesso aberto reunidos de diferentes instituições. |
| SciELO | https://www.scielo.org/pt-br/search/ | Artigos de revistas científicas em acesso aberto; é uma plataforma de periódicos, não um repositório universitário. |
| Repositórios de universidades | Site oficial de cada instituição | Teses, dissertações, artigos, livros, relatórios e outros materiais, conforme a política do repositório. |

### Internacionais e regionais

| Fonte | Endereço | Utilidade |
|---|---|---|
| LA Referencia | https://www.lareferencia.info/ | Agrega a produção de repositórios de acesso aberto da América Latina e da Espanha. |
| CORE | https://core.ac.uk/ | Busca artigos de pesquisa de acesso aberto em repositórios e outras fontes. |
| OpenAIRE Explore | https://explore.openaire.eu/ | Pesquisa publicações e outros resultados da ciência aberta internacional. |

**Nota:** nem todo registro possui texto integral disponível. Um serviço pode identificar uma obra, mas encaminhar para uma página externa ou registrar restrições de acesso.

## 12.2. Passo a passo de pesquisa

### Passo 1 — Selecionar uma referência

Abra a planilha de controle bibliográfico. Escolha um item com status **Indefinido**, **Não encontrado** ou **Encontrado**, sem download concluído. Copie o sobrenome do autor e duas ou três palavras características do título. Se houver, copie também o **DOI**.

### Passo 2 — Escolher a fonte mais apropriada

- **Tese ou dissertação brasileira:** comece pela **BDTD** e pelo repositório da universidade de defesa.
- **Artigo publicado em periódico:** comece pela **SciELO**, pelo site oficial da revista (Seção 13) e pelo **Portal CAPES**.
- **Documento científico brasileiro em acesso aberto:** consulte também o **Oasisbr**.
- **Publicação internacional:** tente **CORE**, **OpenAIRE** e **LA Referencia**, conforme a origem e a área do trabalho.

### Passo 3 — Realizar a pesquisa

Digite o título exato entre aspas, o sobrenome do autor ou palavras distintivas do título. Acrescente o ano somente se necessário. Exemplo genérico: `"SOBRENOME" "PALAVRAS DO TÍTULO"`.

Use os campos de pesquisa avançada disponíveis. **Não presuma que todos os portais interpretam `AND`, aspas e outros operadores da mesma maneira** (Seção 4.2). Se a busca não encontrar a obra, experimente menos termos e os campos separados de autor e título.

### Passo 4 — Filtrar resultados

Quando o portal oferecer filtros, restrinja os resultados por **tipo de documento, autor, instituição, data, idioma ou área do conhecimento**.

### Passo 5 — Conferir o registro bibliográfico

Abra o registro mais provável e confirme o **título integral, a autoria, o ano, a instituição ou revista, a edição** e, quando existir, o **DOI ou identificador permanente**. Cuidado com versões preliminares, edições diferentes e homônimos.

### Passo 6 — Abrir ou baixar o texto integral

Se houver um botão oficial como **PDF**, **Download**, **Texto completo**, **Acessar documento** ou equivalente, utilize-o para abrir ou salvar o arquivo, respeitando as condições da fonte. Na **BDTD**, normalmente é necessário seguir o link até o repositório da instituição responsável; o PDF costuma estar hospedado lá.

No **Portal CAPES**, alguns documentos exigem autenticação institucional. Quando a instituição oferece acesso remoto, utilize **Acesso CAFe** ou o método oficial indicado pela biblioteca (como VPN ou proxy institucional). O acesso à interface do portal não assegura acesso a todos os conteúdos contratados.

### Passo 7 — Conferir o arquivo e atualizar a planilha

Abra o documento baixado e verifique se está íntegro, se corresponde à referência selecionada e se contém páginas legíveis. Na planilha:

- **Link Remoto / Busca:** registre o endereço estável do documento ou de seu registro.
- **Arquivo Local:** registre o nome do PDF, EPUB ou outro arquivo realmente salvo.
- **Status — Encontrado:** quando o registro ou acesso existir, mas o arquivo ainda não estiver baixado.
- **Status — Baixado:** quando o arquivo tiver sido obtido e conferido.
- **Status — Não encontrado:** quando a busca não localizar uma correspondência confiável.
- **Status — Indisponível:** quando o material foi identificado, mas não há acesso utilizável nas condições verificadas.
- **Observações:** indique eventual embargo, autenticação exigida, edição divergente, acesso parcial ou link quebrado.

## 12.3. Casos específicos

### CAPES e acesso institucional

1. Acesse https://www.periodicos.capes.gov.br/.
2. Faça a pesquisa básica pelo tema, título ou autor.
3. Se o texto integral estiver restrito, procure **Acesso CAFe** e selecione a instituição à qual você está vinculado, quando elegível.
4. Utilize exclusivamente as credenciais fornecidas por essa instituição.
5. Abra o artigo no site do provedor e utilize as opções de acesso ou download disponíveis.

### BDTD e teses/dissertações

1. Acesse https://bdtd.ibict.br/.
2. Pesquise por título, autor ou assunto; use a busca avançada quando necessário.
3. Abra a ficha da tese ou dissertação.
4. Siga o endereço para o repositório da universidade.
5. Verifique se o PDF está disponível e registre o link permanente.

### SciELO e artigos

1. Acesse https://www.scielo.org/pt-br/search/.
2. Pesquise pelo título, autor ou termo do assunto.
3. Selecione o artigo e confira DOI, revista, volume, número e ano.
4. Utilize a opção de texto integral ou PDF disponibilizada pela revista.

## 12.4. Dicas úteis

- **Pesquise em mais de um idioma** quando o assunto tiver bibliografia internacional.
- **Priorize o DOI ou link permanente** para registrar a fonte, em vez da URL provisória de uma página de resultados.
- **Não confunda acesso ao registro com acesso ao texto completo.**
- **Prefira o arquivo do repositório institucional** quando houver múltiplas cópias de procedência incerta.
- Se a publicação não aparecer num agregador, **pesquise diretamente no repositório da instituição ou no site da revista**.
- Caso o trabalho esteja sob embargo, registre essa condição e procure versões autorizadas ou acesso pela biblioteca.

## 12.5. Resultado esperado e referências de serviço

Ao concluir esta seção, o pesquisador deverá ser capaz de localizar documentos em fontes institucionais, confirmar os dados bibliográficos, obter arquivos disponíveis e manter a planilha atualizada.

- CAPES — Obter acesso ao Portal de Periódicos: https://www.gov.br/capes/pt-br/acesso-a-informacao/acoes-e-programas/carta-de-servicos-ao-usuario/obter-acesso-ao-portal-de-periodicos-da-capes
- BDTD — Perguntas frequentes: https://bdtd.ibict.br/vufind/faq/home
- Ibict — Apresentação do Oasisbr: https://www.gov.br/ibict/pt-br/site-ibict-2025/assuntos/informacao-cientifica/oasisbr/apresentacao
- SciELO — Pesquisa: https://www.scielo.org/pt-br/search/
- LA Referencia: https://www.lareferencia.info/
- CORE: https://core.ac.uk/
- OpenAIRE Explore: https://explore.openaire.eu/

# Seção 13 — Pesquisa diretamente em revistas acadêmicas

**Objetivo.** Localizar artigos científicos nos próprios sites dos periódicos acadêmicos, incluindo revistas brasileiras e internacionais, sem depender exclusivamente de grandes bases de dados.

## 13.1. Onde pesquisar

| Fonte | Endereço | Utilidade |
|---|---|---|
| SciELO | https://www.scielo.org/ | Pesquisa em periódicos e artigos, com ampla cobertura de produção latino-americana em acesso aberto. |
| DOAJ | https://doaj.org/ | Busca de periódicos e artigos de acesso aberto. |
| Crossref Metadata Search | https://search.crossref.org/ | Identificação e verificação de DOI e metadados bibliográficos. Não é um repositório de PDFs. |
| Portal oficial do periódico | Endereço identificado na referência ou em buscador | Acesso aos artigos, fascículos, volumes e informações editoriais. |
| Portal de periódicos de universidade | Endereço institucional da universidade | Revistas científicas administradas pela instituição, frequentemente com interface OJS. |

## 13.2. Procedimento geral

**Passo 1 — Escolher um artigo da planilha.** Consulte as colunas de autor, título, ano, referência ABNT e DOI ou Stable URL, quando disponíveis.

**Passo 2 — Identificar a revista.** Localize o nome do periódico na referência completa. Se houver DOI, consulte `https://doi.org/` seguido do identificador, ou pesquise no Crossref.

**Passo 3 — Acessar a revista.** Abra o site oficial. Procure os menus *Search / Buscar*, *Archives / Edições anteriores*, *Issues / Números* ou *Current / Edição atual*. Os nomes variam conforme o portal.

**Passo 4 — Pesquisar por título ou autor.** Comece por uma expressão distintiva entre aspas, quando o sistema aceitar. Alternativamente, digite apenas o sobrenome do autor e duas ou três palavras do título.

**Passo 5 — Navegar por volume e fascículo.** Se o mecanismo de busca falhar, use as informações de ano, volume e número da referência para abrir o fascículo em que o artigo foi publicado.

**Passo 6 — Conferir a referência.** Compare título, autoria, ano, periódico, volume, número, intervalo de páginas e DOI. Nem todos esses campos existem em toda revista; registre somente os efetivamente confirmados.

**Passo 7 — Obter o arquivo.** Se a página oferecer *PDF*, *Download PDF* ou outra opção legítima, utilize-a. Algumas revistas disponibilizam apenas HTML para leitura; outras exigem autenticação ou assinatura. Não confunda o link da página do artigo com um link direto para o PDF.

**Passo 8 — Atualizar a planilha.** Registre o URL permanente da página ou o DOI na coluna **Link Remoto / Busca**, o nome do arquivo em **Arquivo Local**, quando houver, e atualize o **Status**:

- **Encontrado:** publicação localizada e conferida, mas sem arquivo baixado.
- **Baixado:** arquivo efetivamente salvo e conferido.
- **Não encontrado:** busca realizada sem localizar a publicação.
- **Indisponível:** publicação conhecida, mas sem acesso utilizável nas condições verificadas.
- **Indefinido:** pesquisa ainda não realizada.

## 13.3. Caminho alternativo pelo DOI

1. Copie o DOI da referência, por exemplo `10.xxxx/identificador`.
2. Abra `https://doi.org/10.xxxx/identificador`, substituindo pelo DOI real, ou pesquise-o em `https://search.crossref.org/`.
3. Confirme a página e os metadados correspondentes.
4. Procure o texto completo no site do periódico ou em repositório institucional autorizado.

**Importante:** possuir DOI não significa que o texto integral seja gratuito. O Crossref é usado principalmente para identificação e conferência bibliográfica.

## 13.4. Quando o site utiliza OJS

Muitas revistas utilizam o **Open Journal Systems (OJS)**. É comum encontrar as seções *Atual*, *Arquivos*, *Sobre*, *Buscar* e páginas próprias para cada artigo. Para localizar uma publicação antiga, abra **Arquivos**, escolha o fascículo e procure o artigo no sumário. A disposição exata depende da versão e do tema visual utilizado pelo periódico.

## 13.5. Boas práticas de pesquisa

- Prefira o PDF disponibilizado pelo site oficial da revista ou pelo repositório institucional.
- Registre o DOI e o endereço da página do artigo, não apenas o endereço temporário do PDF.
- Quando localizar versões diferentes, confira edição, paginação, data, correções e retratações.
- Preserve o título original do artigo, incluindo diacríticos e caracteres de outros alfabetos.
- Verifique, sempre que possível, a licença e as condições de reutilização.
- Antes de marcar **Baixado**, abra o arquivo, confira se corresponde à referência e teste se o texto está legível.

## 13.6. Resultado esperado e fontes consultadas

Ao concluir o procedimento, o leitor terá localizado uma publicação no site oficial de uma revista, conferido seus dados bibliográficos e registrado corretamente sua disponibilidade e, quando permitido, seu arquivo na planilha de acompanhamento.

- SciELO: https://www.scielo.org/
- Directory of Open Access Journals (DOAJ): https://doaj.org/
- Crossref — Looking up metadata and identifiers: https://support.crossref.org/hc/en-us/articles/213420286-Looking-up-metadata-and-identifiers
- Crossref Metadata Search: https://search.crossref.org/
- Public Knowledge Project — documentação OJS: https://docs.pkp.sfu.ca/

# Seção 14 — Pesquisa avançada no Google para localizar publicações acadêmicas

**Objetivo.** Localizar referências, páginas de editoras e repositórios e arquivos acadêmicos em formatos como PDF, DOCX, DJVU e EPUB. Os comandos desta seção são exemplos de pesquisa, não garantias de que o arquivo esteja disponível ou possa ser baixado. Eles funcionam da mesma forma em qualquer navegador, no Windows, no macOS ou no Linux.

## 14.1. Partir da planilha

Na planilha de controle bibliográfico, copie o sobrenome do autor (coluna A) e duas ou três palavras características do título (coluna B). Acrescente o ano (coluna C) apenas se ajudar a distinguir edições.

```text
"Cross" "Canaanite Myth" "1973"
```

No Google, escrever dois termos ou expressões entre aspas já combina os critérios; **não é necessário digitar `AND`**. Aspas exigem correspondência da expressão, o que pode restringir demais a pesquisa quando o título aparece com grafia ou pontuação diferente.

## 14.2. Localizar PDFs

Acrescente `filetype:pdf` à consulta:

```text
"Cross" "Canaanite Myth" filetype:pdf
```

Para artigos, substitua pelo sobrenome e por palavras do título. O filtro de formato é útil para encontrar PDFs indexados pelo Google, mas não garante acesso gratuito nem legitimidade da cópia.

## 14.3. Experimentar outros formatos

Repita a busca, trocando o formato por um de cada vez:

```text
"linguística histórica" filetype:docx
"história antiga" filetype:epub
"gramática" filetype:pdf
```

O Google documenta a indexação de PDF, DOCX e EPUB. Para **DJVU**, o resultado pode ser irregular: essa extensão não consta da relação principal de formatos indexáveis publicada pelo Google. Quando a consulta `filetype:djvu` não produzir resultados confiáveis, procure o título sem filtro e examine a página da biblioteca digital.

## 14.4. Restringir a busca a um domínio

Utilize `site:` para pesquisar apenas em um endereço:

```text
"religious texts" site:archive.org
"linguística" filetype:pdf site:edu.br
"história" filetype:pdf site:scielo.br
```

Não adicione espaço depois de `site:` ou `filetype:`. A busca por `site:edu.br` pode retornar resultados de diferentes instituições com esse domínio; para pesquisar uma universidade, prefira seu domínio completo.

## 14.5. Excluir resultados irrelevantes e ampliar consultas

O sinal de menos exclui um termo específico:

```text
"Canaanite Myth" -resenha
```

Para ampliar o resultado, retire o ano, remova parte das aspas, experimente uma variante do título ou consulte a forma abreviada do nome do autor. O operador `OR` (em maiúsculas) serve para alternativas, como `"thesis" OR "dissertation"`, mas o Google pode interpretar consultas complexas de modo diferente das bases acadêmicas especializadas.

## 14.6. Conferir a fonte

Antes de baixar um arquivo, compare **autor, título, edição, ano, editora e paginação**, quando disponíveis. Prefira a página oficial da revista, editora, universidade ou repositório. Não confunda uma resenha, um resumo ou um índice com a publicação integral.

Se a busca localizar apenas uma referência, o registro bibliográfico ainda pode ser útil: copie o DOI ou o endereço do catálogo e continue a procura em outra fonte.

## 14.7. Atualizar a planilha de controle

- **Link Remoto / Busca (F):** registre a URL da página em que encontrou o documento ou o registro bibliográfico.
- **Arquivo Local (E):** informe o nome do arquivo quando ele tiver sido obtido e conferido.
- **Status (D):** use *Encontrado* quando a obra estiver localizada, mas sem arquivo salvo; use *Baixado* para arquivo efetivamente obtido nas condições de acesso permitidas.
- **Observações (K):** indique se o arquivo possui OCR, se é uma edição diferente ou se exige acesso institucional.

## 14.8. Consulta rápida — operadores do Google

| Operador | Função | Exemplo |
|---|---|---|
| `"..."` | Busca expressão exata | `"Canaanite Myth"` |
| `filetype:` | Restringe a formato indexado | `filetype:pdf` |
| `site:` | Restringe a domínio ou site | `site:edu.br` |
| `-` | Exclui palavra | `-resenha` |
| `OR` | Aceita uma ou outra alternativa | `"thesis" OR "dissertation"` |
| `after:` / `before:` | Filtra pela data de atualização ou indexação da página, **não necessariamente** pelo ano original da publicação | `after:2020` |

A ausência de resultados não significa que a obra não exista: ela pode estar em catálogo não indexado, sob outro título, em outra edição ou disponível apenas por assinatura. Para recuperação bibliográfica completa, complemente a busca com Google Acadêmico, repositórios institucionais, páginas dos periódicos, JSTOR e catálogos de bibliotecas.

**Fontes oficiais consultadas (26/11/2026):**

- Google Search Help — Refine Google searches: https://support.google.com/websearch/answer/2466433
- Google Search Central — File types indexable by Google: https://developers.google.com/search/docs/crawling-indexing/indexable-file-types

# Seção 15 — Organização dos arquivos bibliográficos no Windows, macOS e Linux

**Objetivo.** Organizar os documentos acadêmicos localizados durante a pesquisa para que possam ser recuperados com facilidade, relacionados à planilha de controle bibliográfico e preservados sem perdas ou duplicações desnecessárias. O procedimento vale para livros, artigos, teses, dissertações e materiais complementares obtidos por meios autorizados. Cada etapa pode ser feita pelo gerenciador de arquivos (Explorador de Arquivos, Finder ou o gerenciador do Linux) ou, opcionalmente, pelo terminal (Seção 15.6).

## 15.1. Criar uma pasta principal de pesquisa

Crie uma pasta denominada `Pesquisa_Bibliografica` em **Documentos** ou em outro local com espaço suficiente. Dentro dela, organize os documentos por **tipo** ou por **tema/projeto** de pesquisa, conforme a necessidade. Exemplo:

```text
Pesquisa_Bibliografica/
├── 00_Entrada/
├── 01_Livros/
├── 02_Artigos/
├── 03_Teses_Dissertacoes/
├── 04_Capitulos/
├── 05_Outros/
├── 90_Revisar/
└── Controle_Bibliografico.xlsx
```

Para várias pesquisas, repita a estrutura dentro de uma pasta por tema, por exemplo `Pesquisa_Bibliografica/Historia_da_Escrita/02_Artigos/`. A pasta `00_Entrada` recebe arquivos recém-obtidos. Os documentos cuja identificação ainda não foi confirmada vão para `90_Revisar`. Não crie estruturas muito profundas: uma hierarquia simples facilita a busca e a sincronização.

- **Windows:** abra o Explorador de Arquivos (`Win + E`), selecione **Documentos** e pressione `Ctrl + Shift + N` (ou **Novo → Pasta**).
- **macOS:** abra o Finder, entre em **Documentos** e pressione `Shift + Command + N`.
- **Linux:** no gerenciador de arquivos, entre em **Documentos** e pressione `Ctrl + Shift + N` (ou botão direito → **Nova pasta**).

## 15.2. Padronizar os nomes dos arquivos

Formato sugerido, que mantém os arquivos ordenados por **autor**, depois **ano** e **título**:

```text
SOBRENOME_Ano_Titulo-abreviado.extensao
```

Exemplos fictícios:

```text
Silva_2021_Historia-das-religioes.pdf
Oliveira_2018_Analise-de-manuscritos.pdf
Pereira_2024_Fontes-documentais.epub
```

**Recomendações:** mantenha o sobrenome principal, o ano da edição efetivamente consultada e palavras distintivas do título; preserve a extensão original (`.pdf`, `.epub`, `.docx` etc.); evite caracteres incompatíveis entre sistemas (`/`, `\`, `:`, `*`, `?`, `"`, `<`, `>`, `|`); diferencie edições e traduções com um complemento, se necessário (por exemplo, `_2ed` ou `_pt`). Atualize a coluna **Arquivo Local** da planilha sempre que renomear um arquivo.

Para renomear pelo gerenciador de arquivos: selecione o arquivo e pressione `F2` (Windows e Linux) ou `Enter` (macOS).

## 15.3. Conferir cada documento antes de arquivar

1. Abra o arquivo e confirme se ele não está corrompido.
2. Compare **autor, título, ano e edição** com a referência procurada.
3. No caso de PDFs digitalizados, teste a busca ou a seleção de palavras. Se não houver texto pesquisável, registre essa condição; o OCR é uma etapa opcional (Seção 16).
4. Confira se o documento está completo (quando aplicável) e se a fonte permite sua guarda e utilização.
5. Mova o arquivo da pasta `00_Entrada` para a pasta de destino.

Ao registrar a procedência, prefira a página oficial do documento, o DOI, a Stable URL ou o endereço do repositório, em vez de apenas um endereço temporário de download.

## 15.4. Identificar duplicatas sem excluir arquivos precipitadamente

Duas cópias com nomes diferentes podem ser idênticas, mas também podem corresponder a **edições distintas** ou a versões com qualidade diferente (OCR, paginação, cores, notas). Compare primeiro as propriedades e o conteúdo.

- **Windows:** no Explorador, use a pesquisa e ordene por nome, tamanho ou data. Abra os candidatos e compare-os.
- **macOS:** no Finder, utilize a busca por nome e a visualização em lista para comparar tamanho e data.
- **Linux:** no gerenciador de arquivos, use a busca e a visualização em lista com as colunas de tamanho e data.
- **Comparação precisa:** arquivos com o mesmo hash SHA-256 têm os mesmos bytes. Hashes diferentes **não provam** que os documentos sejam obras diferentes (podem conter o mesmo texto com metadados ou digitalização distintos).

Para conferir o hash de **um** arquivo, sem modificá-lo:

```powershell
# Windows (PowerShell)
Get-FileHash -Algorithm SHA256 "C:\caminho\para\arquivo.pdf"
```

```bash
# macOS
shasum -a 256 "/caminho/para/arquivo.pdf"

# Linux
sha256sum "/caminho/para/arquivo.pdf"
```

Não utilize comandos de exclusão em lote como parte do procedimento básico. Mantenha os candidatos a duplicata em `90_Revisar` até decidir qual versão preservar.

## 15.5. Relacionar os arquivos à planilha

Na aba **Controle bibliográfico**, atualize os campos já definidos no manual:

| Coluna | Campo | O que registrar |
|---|---|---|
| D | Status | `Encontrado` quando apenas localizado; `Baixado` quando uma cópia autorizada foi efetivamente salva e conferida |
| E | Arquivo Local | Nome do arquivo e, preferencialmente, o caminho relativo à pasta principal, como `02_Artigos/Silva_2021_Historia-das-religioes.pdf` |
| F | Link Remoto / Busca | DOI, Stable URL ou endereço da página de origem |
| G | Referência Completa (ABNT) | Dados bibliográficos consolidados |
| K | Observações | Edição, condição do OCR, permissões, acesso restrito, link da cópia na nuvem, necessidade de revisão e outras informações |

Use barras normais (`/`) no caminho relativo, que valem nos três sistemas. **Importante:** se o material só puder ser lido em um aplicativo por assinatura ou por empréstimo temporário, não marque `Baixado` como se houvesse um arquivo independente autorizado para arquivamento. Registre `Encontrado` e descreva a modalidade de acesso em **Observações**.

## 15.6. Mover e renomear pelo terminal (opcional)

Os comandos abaixo criam a estrutura da Seção 15.1, trazem os PDFs da pasta **Downloads** para `00_Entrada`, renomeiam um arquivo e o movem para a pasta definitiva. Eles **não substituem** arquivos que já existam no destino. Troque os nomes de exemplo pelos seus.

**Windows (PowerShell):**

```powershell
$base = Join-Path ([Environment]::GetFolderPath('MyDocuments')) 'Pesquisa_Bibliografica'
'00_Entrada','01_Livros','02_Artigos','03_Teses_Dissertacoes','04_Capitulos','05_Outros','90_Revisar' | ForEach-Object { New-Item -ItemType Directory -Force -Path (Join-Path $base $_) | Out-Null }
Move-Item -Path "$HOME\Downloads\*.pdf" -Destination "$base\00_Entrada"
Rename-Item -Path "$base\00_Entrada\arquivo baixado.pdf" -NewName 'Silva_2021_Historia-das-religioes.pdf'
Move-Item -Path "$base\00_Entrada\Silva_2021_Historia-das-religioes.pdf" -Destination "$base\02_Artigos"
Get-ChildItem "$base\02_Artigos" | Sort-Object Name
```

No Windows, a pasta **Documentos** pode estar sincronizada com o OneDrive; o primeiro comando encontra o local correto em qualquer caso. Se um arquivo de mesmo nome já existir no destino, o `Move-Item` mostra um erro e não move: confira as duas cópias (Seção 15.4).

**macOS (Terminal):**

```bash
cd ~/Documents
mkdir -p Pesquisa_Bibliografica/{00_Entrada,01_Livros,02_Artigos,03_Teses_Dissertacoes,04_Capitulos,05_Outros,90_Revisar}
cd Pesquisa_Bibliografica
mv -n ~/Downloads/*.pdf 00_Entrada/
mv -n "00_Entrada/arquivo baixado.pdf" "00_Entrada/Silva_2021_Historia-das-religioes.pdf"
mv -n 00_Entrada/Silva_2021_Historia-das-religioes.pdf 02_Artigos/
ls -1 02_Artigos
```

**Linux (Terminal):**

```bash
cd "$(xdg-user-dir DOCUMENTS)"
mkdir -p Pesquisa_Bibliografica/{00_Entrada,01_Livros,02_Artigos,03_Teses_Dissertacoes,04_Capitulos,05_Outros,90_Revisar}
cd Pesquisa_Bibliografica
mv -n "$(xdg-user-dir DOWNLOAD)"/*.pdf 00_Entrada/
mv -n "00_Entrada/arquivo baixado.pdf" "00_Entrada/Silva_2021_Historia-das-religioes.pdf"
mv -n 00_Entrada/Silva_2021_Historia-das-religioes.pdf 02_Artigos/
ls -1 02_Artigos
```

No macOS e no Linux, a opção `-n` impede que `mv` substitua um arquivo existente. Para outros formatos, repita o terceiro comando trocando `*.pdf` por `*.epub`, `*.djvu` ou `*.docx`. Arquivos baixados pelo Telegram File Downloader ficam na pasta `downloads` do aplicativo (Seção 9.3); use o mesmo comando, trocando a pasta de origem.

## 15.7. Fazer cópias de segurança

Mantenha pelo menos uma cópia atualizada da pasta de pesquisa em outro dispositivo ou serviço de armazenamento autorizado. Não confie exclusivamente na pasta Downloads. Os sistemas trazem ferramentas próprias: **Histórico de Arquivos** ou **Backup do Windows** (Windows), **Time Machine** (macOS) e **Backups/Déjà Dup** (Linux). A rotina completa está na Seção 17.4.

Uma rotina simples é atualizar a cópia de segurança após cada sessão relevante de pesquisa e conferir periodicamente se o arquivo `Controle_Bibliografico.xlsx` pode ser aberto.

## 15.8. Enviar para a nuvem e copiar o link de compartilhamento (opcional)

Serviços como **Google Drive**, **OneDrive** e **Dropbox** guardam uma cópia fora do computador e permitem gerar um link para colaboradores.

| Serviço | Enviar a pasta | Copiar o link |
|---|---|---|
| **Google Drive** | No navegador (drive.google.com), **Novo → Upload de pasta**; no Windows e no macOS, também pelo aplicativo *Google Drive para computador* | Botão direito no item → **Compartilhar** → **Copiar link** |
| **OneDrive** | No Windows, mova a pasta para *OneDrive* no Explorador; no macOS, pelo aplicativo OneDrive; no Linux, pelo navegador (onedrive.live.com) | Botão direito → **Compartilhar** → **Copiar link** |
| **Dropbox** | Aplicativos para Windows, macOS e Linux (pasta *Dropbox*) ou navegador (dropbox.com) | Botão direito → **Compartilhar** → **Copiar link** |

Antes de enviar o link, confira **quem pode abrir**: prefira o acesso restrito às pessoas indicadas e a permissão de **leitura** (*Leitor*/*Visualizador*); evite “qualquer pessoa com o link” para materiais com restrição de direitos. Registre o link da cópia em **Observações** na planilha, se for útil, e siga as regras de compartilhamento da Seção 17.5.

## 15.9. Checklist de encerramento de uma sessão

- [ ] Arquivos recentes conferidos e movidos de `00_Entrada`.
- [ ] Nomes ajustados sem perder a identificação de edição e formato.
- [ ] Duplicatas possíveis isoladas para revisão, sem exclusão automática.
- [ ] Planilha atualizada com status, arquivo local e link de origem.
- [ ] Cópia de segurança atualizada.

**Resultado esperado:** cada referência da planilha passa a apontar para uma fonte verificável e, quando houver arquivo local, para uma cópia identificada e organizada. O pesquisador reencontra rapidamente um documento, distingue edições e evita buscas e downloads repetidos.

# Seção 16 — OCR, conversão de formatos e verificação da qualidade dos documentos

**Objetivo.** Verificar se um arquivo acadêmico está íntegro e legível, reconhecer o texto de PDFs digitalizados quando necessário e converter formatos compatíveis para facilitar a leitura e a pesquisa.

> Esta seção pressupõe arquivos obtidos legalmente e conversões permitidas pelos respectivos direitos de uso. Não aborda a remoção de DRM nem a transformação de empréstimos temporários em cópias permanentes.

## 16.1. Identificar o tipo de documento

- **PDF com texto:** permite selecionar, copiar e localizar palavras; normalmente não precisa de OCR.
- **PDF digitalizado (imagem):** exibe páginas como imagens; pode precisar de OCR para pesquisa textual.
- **PDF híbrido:** mistura texto eletrônico e imagens; exige avaliação página a página.
- **EPUB:** livro eletrônico com texto geralmente refluível; a paginação e o layout variam conforme o leitor.
- **DJVU:** formato usado em certas digitalizações de livros, que pode conter uma camada de texto ou apenas imagens.
- **DOCX/TXT:** formatos editáveis ou de texto; a conversão para PDF não substitui a conferência do conteúdo.

## 16.2. Primeiro teste: o PDF já possui texto pesquisável?

1. Abra o PDF no visualizador habitual: navegador ou Adobe Acrobat Reader (Windows, macOS), Pré-Visualização (macOS), Visualizador de Documentos/Evince ou Okular (Linux).
2. Tente **selecionar uma palavra** do corpo do texto com o cursor.
3. Use **Ctrl + F** (Windows e Linux) ou **Command + F** (macOS) e pesquise um termo visível na página.
4. Repita o teste em páginas do início, do meio e do fim do arquivo. Confira especialmente notas de rodapé, caracteres especiais, tabelas e páginas com duas colunas.
5. Se o texto já for corretamente selecionável e pesquisável, **não execute OCR novamente sem necessidade**.

Com o Poppler instalado (Seção 16.4), o comando `pdffonts "arquivo.pdf"` ajuda no diagnóstico: se a lista de fontes vier vazia, o PDF provavelmente contém apenas imagens.

**Atenção:** texto selecionável não significa OCR perfeito. Em publicações acadêmicas, verifique sinais diacríticos, ligaduras, fórmulas e letras gregas e hebraicas.

## 16.3. Aplicar OCR pela interface gráfica

No **Adobe Acrobat** (Windows e macOS), abra uma cópia do PDF digitalizado e procure as ferramentas de **Digitalização e OCR / Reconhecer texto**. Escolha o idioma quando solicitado, execute o reconhecimento e salve com outro nome. As opções exatas variam conforme a versão e o plano do software. No Linux, o aplicativo gráfico **OCRFeeder** ou o OCRmyPDF (Seção 16.4) cumprem essa função.

Depois, volte ao teste da Seção 16.2. Não sobrescreva o documento original antes de verificar a qualidade do resultado.

## 16.4. OCR gratuito com OCRmyPDF (opcional; Windows, macOS e Linux)

**Ferramentas:** [OCRmyPDF](https://ocrmypdf.readthedocs.io/) e [Tesseract OCR](https://tesseract-ocr.github.io/). O processamento é local, sem enviar o arquivo a terceiros.

**Instalação:**

| Sistema | Comandos |
|---|---|
| **macOS** (Homebrew) | `brew install ocrmypdf tesseract-lang poppler` |
| **Linux** (Ubuntu/Debian) | `sudo apt install ocrmypdf tesseract-ocr-por tesseract-ocr-eng poppler-utils` (outros idiomas: `tesseract-ocr-heb`, `tesseract-ocr-grc` etc.) |
| **Windows** | Instale o Tesseract (com os idiomas desejados) e o Ghostscript, inclua o Tesseract no PATH e rode `py -3 -m pip install ocrmypdf`, como na etapa 1.3 da Seção 9.3. Alternativa: WSL com os comandos do Linux. |

Exemplo de uso em um terminal, dentro da pasta que contém o PDF (o comando é o mesmo nos três sistemas):

```bash
ocrmypdf --skip-text -l por+eng "arquivo_original.pdf" "arquivo_com_ocr.pdf"
```

- `--skip-text`: preserva as páginas que já contêm texto, evitando reconhecimento repetido.
- `-l por+eng`: reconhecimento em português e inglês, desde que ambos os pacotes de idioma estejam instalados. Outros códigos: `spa`, `fra`, `deu`, `ita`, `heb` (hebraico), `grc` (grego antigo), `ell` (grego moderno).
- O segundo nome designa **um arquivo novo**, preservando o original.

Para conferir os idiomas instalados, rode `tesseract --list-langs`. Teste os resultados primeiro em um trecho pequeno.

**Não utilize `--force-ocr` como configuração padrão:** essa opção rasteriza o conteúdo digital, pode prejudicar vetores e altera a qualidade do documento. Quando o OCR existente estiver defeituoso, refaça o OCR sobre **uma cópia**, conforme a documentação da ferramenta (opção `--redo-ocr`).

**PDFs baixados pelo Telegram File Downloader:** o aplicativo executa o OCR sem `--skip-text`; por isso, falha em PDFs que já têm texto (o original continua em `downloads`). Para esses arquivos, use o comando acima.

## 16.5. Conferir a qualidade depois do OCR

Inspecione pelo menos:

1. **Integridade:** o arquivo abre, o número de páginas foi preservado e não há página ausente ou em branco inesperadamente.
2. **Leitura visual:** caracteres nítidos, margens completas e páginas sem rotação errada.
3. **Pesquisa:** palavras reais são encontradas pela função de busca.
4. **Seleção:** trechos copiados correspondem ao que está impresso.
5. **Textos complexos:** notas, colunas, índices, numeração, caracteres gregos e hebraicos, diacríticos e fórmulas.
6. **Tamanho:** tamanho do arquivo compatível com a resolução e a quantidade de páginas.

Quando a camada de texto for muito defeituosa, anote **OCR a revisar** nas observações da planilha; o status **Baixado** continua apropriado apenas se o arquivo tiver sido efetivamente obtido e verificado.

## 16.6. Converter formatos com o Calibre

O [Calibre](https://calibre-ebook.com/) (Windows, macOS e Linux) organiza e converte diversos formatos de livros digitais sem DRM. O procedimento geral consiste em adicionar o arquivo à biblioteca, selecionar **Converter livros**, escolher o formato de saída e revisar o resultado.

| Origem | Destino | Considerações |
|---|---|---|
| EPUB | PDF | Útil para impressão ou compartilhamento autorizado; pode alterar a paginação. |
| EPUB | EPUB | Revisão de metadados e formatação, quando necessário. |
| DOCX | PDF | Útil para arquivamento; revise fontes, notas e quebras de página. |
| DJVU | PDF | A qualidade depende da ferramenta e do conteúdo de origem; revise as camadas de texto. |
| PDF | EPUB | Conversão frequentemente problemática em livros com notas, colunas e diagramação complexa. |

**Importante:** a conversão de PDF para EPUB tende a gerar erros de ordem de leitura e formatação, especialmente em trabalhos acadêmicos. O Calibre não converte livros protegidos por DRM.

## 16.7. Organização e registro na planilha

Sugestão de nomes, mantendo as cópias distintas:

```text
SOBRENOME_Ano_Titulo.pdf
SOBRENOME_Ano_Titulo_OCR.pdf
SOBRENOME_Ano_Titulo.epub
```

Não altere o status para **Baixado** apenas porque uma publicação foi encontrada em um site ou está disponível dentro de um aplicativo de assinatura. Na planilha, atualize:

- **Status:** `Baixado` somente para arquivo disponível localmente e legitimamente obtido; `Encontrado` se houver apenas link, prévia ou acesso temporário.
- **Arquivo Local:** nome exato e, se conveniente, a pasta relativa.
- **Link Remoto / Busca:** página de origem ou DOI.
- **Observações:** `PDF pesquisável`, `OCR aplicado`, `OCR a revisar`, `EPUB convertido`, `Acesso apenas por assinatura` etc.

## 16.8. Checklist final

- [ ] Documento identificado por autor, título e edição.
- [ ] Arquivo abre corretamente e não faltam páginas.
- [ ] Texto pesquisável testado em diferentes páginas.
- [ ] OCR aplicado somente quando necessário.
- [ ] Símbolos e idiomas especiais conferidos.
- [ ] Arquivo original preservado.
- [ ] Conversão revisada em diferentes páginas.
- [ ] Nome e pasta padronizados.
- [ ] Planilha atualizada com localização, origem e observações.

**Fontes técnicas:**

- Adobe Acrobat — Reconhecimento de texto em PDFs: https://helpx.adobe.com/acrobat/desktop/create-documents/scan-documents-to-pdfs/recognize-text.html
- OCRmyPDF — instalação e receitas: https://ocrmypdf.readthedocs.io/en/stable/installation.html e https://ocrmypdf.readthedocs.io/en/stable/cookbook.html
- Tesseract — dados e idiomas suportados: https://tesseract-ocr.github.io/tessdoc/Data-Files-in-different-versions
- Calibre — manual de conversão: https://manual.calibre-ebook.com/conversion.html
- Calibre — gerenciamento de direitos digitais: https://manual.calibre-ebook.com/drm.html

# Seção 17 — Catalogação, cópias de segurança e compartilhamento da biblioteca digital

**Objetivo.** Concluir a pesquisa bibliográfica mantendo os documentos identificáveis, localizáveis, íntegros e acessíveis às pessoas autorizadas.

## 17.1. Conferir a planilha de controle

Abra `Controle_Bibliografico.xlsx` e revise os registros. Cada linha deve corresponder a **uma publicação ou edição claramente identificada**, evitando criar novas linhas apenas porque o mesmo documento apareceu em sites diferentes.

Confira os campos essenciais:

- **Autor (sobrenome), Título e Ano:** reproduza os dados da edição consultada.
- **Status:** `Indefinido`, `Não encontrado`, `Encontrado`, `Baixado` ou `Indisponível`.
- **Arquivo Local:** nome exato do documento salvo; se útil, o caminho relativo na biblioteca.
- **Link Remoto / Busca:** endereço da página do periódico, repositório, catálogo ou registro bibliográfico.
- **Referência Completa (ABNT):** a referência revisada.
- **Tipo, Língua, Acesso Original e Observações:** detalhes úteis à recuperação, ao acesso e à qualidade.

**Critério:** `Encontrado` significa que foi localizada uma fonte, um registro ou uma possibilidade de consulta, mas não há cópia local verificada. `Baixado` significa que um arquivo foi efetivamente obtido, está acessível e foi conferido, respeitadas as condições de uso. Um livro consultável apenas no aplicativo de uma assinatura não deve ser classificado como arquivo local baixado.

## 17.2. Criar um inventário da biblioteca

Além da planilha bibliográfica, mantenha, quando o acervo crescer, um inventário técnico (por exemplo, `Inventario_Arquivos.csv`) com os campos:

| Campo | Exemplo | Finalidade |
|---|---|---|
| Identificador | `ART-0042` | Referência interna estável |
| Nome do arquivo | `Silva_2021_Titulo-abreviado.pdf` | Identificar rapidamente |
| Caminho relativo | `02_Artigos/Silva_2021_Titulo-abreviado.pdf` | Localizar o arquivo |
| Formato | `PDF` | Identificar o tipo |
| Tamanho | `8,4 MB` | Conferir movimentações |
| SHA-256 | sequência hexadecimal | Detectar alterações e duplicatas exatas |
| OCR | `Sim / Não / Parcial` | Saber se é pesquisável |
| Licença ou condição de acesso | `CC BY / institucional / assinatura / verificar` | Orientar o uso e o compartilhamento |
| Data da conferência | `AAAA-MM-DD` | Rastrear a revisão |

O inventário não substitui a referência bibliográfica: ele documenta **o arquivo digital** relacionado à obra.

## 17.3. Verificar integridade e duplicatas

Antes de arquivar definitivamente:

1. Abra o documento e confirme que corresponde à referência.
2. Verifique as páginas iniciais e finais, a legibilidade e a integridade do PDF.
3. Confirme, quando necessário, se o texto permite seleção e pesquisa; se o OCR for recente, faça uma amostragem.
4. Compare documentos aparentemente duplicados por nome, edição e quantidade de páginas.
5. Opcionalmente, calcule o hash SHA-256 para reconhecer cópias **byte a byte idênticas**:

```powershell
# Windows (PowerShell)
Get-FileHash -Algorithm SHA256 "arquivo.pdf"
```

```bash
# macOS
shasum -a 256 "arquivo.pdf"

# Linux
sha256sum "arquivo.pdf"
```

Hashes iguais identificam cópias exatas; hashes diferentes **não provam** que sejam edições distintas, pois metadados, OCR ou compressão alteram os bytes. Não apague duplicatas automaticamente. Mova as suspeitas para `90_Revisar` e decida após a conferência.

## 17.4. Fazer cópias de segurança

Adote, sempre que possível, o princípio **3-2-1**: três cópias dos dados, em pelo menos dois meios ou sistemas distintos, com uma cópia fora do dispositivo principal.

1. **Cópia de trabalho:** pasta `Pesquisa_Bibliografica` no computador.
2. **Cópia local independente:** SSD ou HD externo, com **Histórico de Arquivos**/**Backup do Windows** (Windows), **Time Machine** (macOS) ou **Backups/Déjà Dup** (Linux).
3. **Cópia externa:** armazenamento em nuvem (Seção 15.8) ou outro local físico seguro.

Inclua a planilha, os documentos, o inventário e as notas de pesquisa. A sincronização em nuvem é útil, mas não substitui necessariamente um backup com histórico de versões: exclusões ou alterações acidentais também são sincronizadas.

Estabeleça uma rotina simples: backup após grandes sessões de pesquisa e teste periódico de restauração. Proteja com criptografia as cópias que contiverem informações pessoais ou confidenciais (BitLocker no Windows, FileVault ou disco criptografado no macOS, LUKS no Linux).

## 17.5. Compartilhar de modo organizado e autorizado

Ao disponibilizar resultados a colaboradores:

- Compartilhe primeiro **a bibliografia e a planilha**, indicando o estado de cada item e seus links de origem.
- Prefira URLs permanentes, DOI, repositórios institucionais e páginas oficiais de editoras e periódicos.
- Envie arquivos diretamente apenas quando a licença, a titularidade ou a autorização de uso permitirem.
- Para materiais de assinatura, empréstimo temporário ou acesso institucional, compartilhe o **link de consulta** em vez de redistribuir uma cópia restrita.
- Ao usar armazenamento em nuvem, conceda somente a permissão necessária (*Leitor*/*Visualizador* ou *Editor*), evite links públicos inadvertidos e revise os destinatários.
- Não inclua senhas, tokens, credenciais de plataformas, arquivos de sessão de aplicativos (como `config.json` e `.session` do Telegram File Downloader) ou dados pessoais nos pacotes compartilhados.

Para uma entrega de pesquisa, uma estrutura simples é suficiente:

```text
Entrega_Bibliografica/
├── 00_LEIA-ME.txt
├── Bibliografia_Simplificada.txt
├── Controle_Bibliografico.xlsx
├── Inventario_Arquivos.csv
└── Documentos_Autorizados/
```

O arquivo `00_LEIA-ME.txt` deve explicar o conteúdo da pasta, a data da entrega, as convenções de nomenclatura e eventuais limitações de acesso. Para enviar a pasta inteira como um arquivo, compacte-a: botão direito → **Compactar para arquivo ZIP** (Windows), **Comprimir** (macOS) ou **Comprimir...** (Linux).

## 17.6. Concluir a pesquisa e registrar pendências

Use o filtro **Status** da planilha para revisar os itens ainda não concluídos:

| Status | Próxima ação |
|---|---|
| `Indefinido` | Iniciar ou retomar a pesquisa |
| `Não encontrado` | Tentar novas grafias, catálogos, DOI e bases alternativas |
| `Encontrado` | Conferir a fonte e as opções autorizadas de acesso |
| `Baixado` | Verificar nome, localização, integridade e backup |
| `Indisponível` | Registrar o motivo e conservar a referência |

Se uma obra for descoberta durante a pesquisa e não constar da bibliografia inicial, acrescente uma nova linha após confirmar sua identidade. Não modifique registros já consolidados sem uma justificativa bibliográfica clara.

## 17.7. Checklist final

- [ ] Todas as referências possuem status atualizado.
- [ ] Nomes de arquivos e caminhos correspondem aos documentos existentes.
- [ ] PDFs e demais formatos foram abertos e conferidos.
- [ ] Arquivos duplicados ou problemáticos foram revisados.
- [ ] A planilha, a bibliografia e os documentos estão organizados.
- [ ] Há pelo menos uma cópia de segurança independente, testada quando possível.
- [ ] Licenças e condições de compartilhamento foram consideradas.
- [ ] As pendências foram registradas para a próxima rodada de pesquisa.

**Resultado esperado:** uma biblioteca digital pesquisável, com referências confiáveis, arquivos identificados, histórico de localização e condições de acesso claramente documentadas.

<!-- incluir: anexo_a_kit.md -->

# Anexo B — Checklist de publicação e privacidade

Use esta lista antes de compartilhar a sua pesquisa ou uma versão adaptada deste pacote.

- [ ] Referências conferidas e sem dados de contas pessoais.
- [ ] Planilhas exemplificativas preenchidas somente com dados fictícios.
- [ ] Capturas de tela de sessões autenticadas excluídas ou devidamente anonimizadas.
- [ ] Campos de API, senhas, tokens, cookies, arquivos de sessão e números de telefone removidos (inclusive `config.json` e `*.session` do Telegram File Downloader).
- [ ] Links de acesso privado, caminhos locais (como `C:\Users\NOME` ou `/Users/NOME`) e nomes de usuários excluídos.
- [ ] Documentos compartilhados apenas nos limites de suas licenças e permissões.
- [ ] Cópias de segurança testadas e inventário atualizado.
- [ ] Metadados dos arquivos finais revisados: autor e empresa em PDF, DOCX e XLSX (Windows: botão direito → **Propriedades → Detalhes → Remover propriedades e informações pessoais**; Microsoft Office: **Arquivo → Informações → Verificar problemas → Inspecionar documento**; macOS e Linux: inspecione no aplicativo que gerou o arquivo).

**Nota editorial.** Os identificadores públicos de grupos presentes em exemplos de pesquisa não comprovam que os grupos estejam ativos nem que os materiais oferecidos neles possam ser redistribuídos. A referência técnica ao Telegram File Downloader aponta para o repositório público `dougyfannie/telegram-file-downloader`, na versão documentada (v1.3.0). Este pacote passa por uma verificação automática de privacidade e coerência a cada nova geração; o resultado está em `auditoria_privacidade_v3.json`.
