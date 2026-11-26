#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# SPDX-License-Identifier: MIT
"""Gerador genérico de bibliografias a partir de JSON revisado.

Produz uma página HTML interativa, com abas por idioma e três opções de
exportação por aba: Markdown completo, Markdown simplificado e TXT simples.
A versão simplificada contém somente as referências (uma por parágrafo),
sem números, categorias, informações de acesso ou comentários.

Não pesquisa a internet nem verifica automaticamente as referências.

Uso (no Windows, troque "python3" por "py -3"):
    python3 gerar_bibliografia.py exemplo-dados.json -o exemplo.html --exportar-textos
    python3 gerar_bibliografia.py dados.json -o bibliografia.html --exportar-textos
    python3 gerar_bibliografia.py --esquema -o dados.json
"""

import argparse, json, datetime, re, pathlib, sys, html as html_lib

VERSAO = "2"

LINGUAS = ("pt", "en", "es", "de", "it", "fr", "he", "other")
ACESSOS = {"aberto": "Acesso aberto", "parcial": "Acesso parcial",
           "fechado": "Acesso fechado", "impresso": "Impresso"}
# Desempate entre obras do mesmo autor e do mesmo ano (menor = primeiro).
ORDEM_CATEGORIAS = {
    "Edição crítica": 1, "Comentário": 2, "Livro": 3, "Monografia": 3,
    "Manual": 4, "Coletânea": 5, "Capítulo": 6, "Tradução": 7,
    "Artigo": 8, "Tese": 9, "Dissertação": 10,
}

# --------------------------------------------------------------------------- #
#  ESQUELETO (saída de --esquema)                                             #
# --------------------------------------------------------------------------- #
ESQUEMA = {
    "meta": {
        "tema": "TEMA DA PESQUISA",
        "data": "",
        "eyebrow": "Levantamento bibliográfico acadêmico",
        "h1_pre": "Tema: ",
        "h1_em": "TEMA DA PESQUISA",
        "escopo_html": "<b>Escopo:</b> informe o recorte da pesquisa.",
        "criterios_html": "<b>Critérios:</b> indique os critérios utilizados no levantamento.",
        "rodape_html": "Levantamento bibliográfico para fins de pesquisa.",
        "lang_notes": {}, "notas": {}, "notas_md": {}
    },
    "referencias": [{
        "sk": "Sobrenome", "y": 2024, "lang": "pt", "cat": "Livro",
        "acc": "fechado",
        "md": "SOBRENOME, Nome. *Título do trabalho*: subtítulo. Local: Editora, 2024.",
        "note": "", "vlang": None, "he": False
    }]
}

# --------------------------------------------------------------------------- #
#  TEMPLATE HTML (tokens: __TOKEN__ e /*__JSON__*/)                            #
# --------------------------------------------------------------------------- #
TEMPLATE = r"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>__TITULO_HTML__</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,500;0,700;0,900;1,500&family=Lato:ital,wght@0,400;0,700;0,900;1,400&family=Frank+Ruhl+Libre:wght@500;700&display=swap" rel="stylesheet">
<style>
  :root{
    --crimson:#8B1C2A; --crimson-deep:#6e1521;
    --gold:#c9a84c; --gold-soft:#e3d29a;
    --blue:#1B3A6B; --blue-soft:#3a5a8c;
    --cream:#fdf6e3; --cream-deep:#f4ead0;
    --ink:#2a221c; --ink-soft:#5c5147;
    --paper:#fffdf6; --line:#e0d4b4;
    --ok:#3f7d54; --ok-bg:#e7f1e8;
    --warn:#9a7322; --warn-bg:#f6edd5;
    --closed:#6b6258; --closed-bg:#ece6da;
    --print:#365b86; --print-bg:#e3ebf4;
    --rab:#b3261e; --rab-bg:#f7e3e1;
  }
  *{box-sizing:border-box} html,body{margin:0;padding:0}
  body{background:radial-gradient(1200px 500px at 80% -10%, #fff8e6 0%, transparent 60%),var(--cream);
    color:var(--ink);font-family:'Lato',system-ui,sans-serif;line-height:1.5;-webkit-font-smoothing:antialiased;}
  .wrap{max-width:1060px;margin:0 auto;padding:28px 20px 70px}
  header.masthead{border-bottom:3px solid var(--crimson);padding-bottom:18px;margin-bottom:6px;position:relative;}
  .eyebrow{font-size:.72rem;letter-spacing:.22em;text-transform:uppercase;color:var(--blue);font-weight:900;
    margin:0 0 8px;display:flex;align-items:center;gap:10px;flex-wrap:wrap;}
  .eyebrow .dot{width:6px;height:6px;border-radius:50%;background:var(--gold);display:inline-block}
  h1{font-family:'Playfair Display',serif;font-weight:900;font-size:clamp(1.7rem,4.4vw,2.7rem);line-height:1.05;
    margin:0 0 .35em;color:var(--crimson);letter-spacing:-.01em;}
  h1 em{font-style:italic;color:var(--blue)}
  .scope{font-size:.92rem;color:var(--ink-soft);max-width:74ch;margin:0 0 4px;}
  .scope b{color:var(--ink);font-weight:700}
  .meta-row{display:flex;gap:18px;flex-wrap:wrap;margin-top:12px;font-size:.76rem;color:var(--ink-soft);}
  .meta-row span{display:inline-flex;align-items:center;gap:6px}
  .meta-row strong{color:var(--crimson);font-weight:900}
  .criteria{background:var(--paper);border:1px solid var(--line);border-left:4px solid var(--gold);
    border-radius:7px;padding:12px 16px;margin:18px 0 14px;font-size:.82rem;color:var(--ink-soft);}
  .criteria b{color:var(--ink)}
  .tabs{display:flex;gap:4px;flex-wrap:wrap;margin:18px 0 0;border-bottom:1px solid var(--line)}
  .tab{appearance:none;border:1px solid transparent;border-bottom:none;background:transparent;cursor:pointer;
    font-family:'Lato',sans-serif;font-weight:700;font-size:.85rem;color:var(--ink-soft);padding:9px 14px;
    border-radius:8px 8px 0 0;transition:background .15s,color .15s;display:flex;align-items:center;gap:8px;position:relative;top:1px;}
  .tab:hover{color:var(--crimson);background:var(--cream-deep)}
  .tab .cnt{font-size:.68rem;font-weight:900;background:var(--cream-deep);color:var(--ink-soft);border-radius:20px;
    padding:1px 8px;min-width:22px;text-align:center;}
  .tab[aria-selected="true"]{background:var(--paper);border-color:var(--line);color:var(--crimson);}
  .tab[aria-selected="true"]::after{content:"";position:absolute;left:0;right:0;bottom:-1px;height:2px;background:var(--paper);}
  .tab[aria-selected="true"] .cnt{background:var(--crimson);color:#fff}
  .panel{background:var(--paper);border:1px solid var(--line);border-top:none;border-radius:0 0 10px 10px;padding:20px 22px 26px;}
  .panel-head{display:flex;justify-content:space-between;align-items:flex-start;gap:16px;flex-wrap:wrap;margin-bottom:6px;}
  .panel-head .lead{flex:1;min-width:220px}
  .export-actions{display:flex;flex-wrap:wrap;align-items:center;gap:7px}
  .lang-name{font-family:'Playfair Display',serif;font-weight:700;font-size:1.3rem;color:var(--blue);margin:0 0 2px;}
  .lang-note{font-size:.82rem;color:var(--ink-soft);margin:0;max-width:70ch}
  .btn-export{appearance:none;border:1.5px solid var(--crimson);background:var(--crimson);color:#fff;
    font-family:'Lato',sans-serif;font-weight:900;font-size:.78rem;letter-spacing:.04em;padding:9px 15px;border-radius:8px;
    cursor:pointer;display:inline-flex;align-items:center;gap:8px;white-space:nowrap;transition:background .15s,transform .05s;}
  .btn-export:hover{background:var(--crimson-deep)} .btn-export:active{transform:translateY(1px)}
  .btn-export svg{width:15px;height:15px;fill:none;stroke:#fff;stroke-width:2}
  .btn-export.secondary{background:var(--paper);color:var(--crimson)}
  .btn-export.secondary:hover{background:var(--cream-deep)}
  .btn-export.secondary svg{stroke:var(--crimson)}
  ol.biblist{list-style:none;margin:14px 0 0;padding:0}
  .entry{display:grid;grid-template-columns:2.4rem 1fr;gap:6px 10px;padding:13px 0;border-top:1px solid var(--cream-deep);}
  .entry:first-child{border-top:none}
  .num{font-family:'Playfair Display',serif;font-weight:700;font-size:1rem;color:var(--gold);text-align:right;
    padding-top:1px;font-variant-numeric:tabular-nums;}
  .cite{font-size:.93rem;color:var(--ink);line-height:1.48}
  .cite em{font-style:italic;color:var(--blue-soft)}
  .cite .he{font-family:'Frank Ruhl Libre',serif;font-size:1.02rem;direction:rtl;unicode-bidi:isolate}
  .cite .rom{color:var(--ink-soft)}
  .clarify{display:block;font-size:.78rem;color:var(--ink-soft);margin-top:3px;font-style:italic}
  .chips{grid-column:2;display:flex;gap:6px;flex-wrap:wrap;margin-top:7px}
  .chip{font-size:.68rem;font-weight:700;letter-spacing:.02em;padding:2px 9px;border-radius:20px;border:1px solid transparent;white-space:nowrap;}
  .chip.cat{background:var(--cream-deep);color:var(--ink-soft);border-color:var(--line)}
  .chip.a-aberto{background:var(--ok-bg);color:var(--ok);border-color:#cfe3d2}
  .chip.a-parcial{background:var(--warn-bg);color:var(--warn);border-color:#ead9ad}
  .chip.a-fechado{background:var(--closed-bg);color:var(--closed);border-color:#dcd4c5}
  .chip.a-impresso{background:var(--print-bg);color:var(--print);border-color:#cddcec}
  .chip.rab{background:var(--rab-bg);color:var(--rab);border-color:#e9c4c0;font-weight:900}
  .infobox{background:var(--cream);border:1px dashed var(--gold);border-radius:8px;padding:13px 16px;margin:16px 0 0;
    font-size:.84rem;color:var(--ink-soft);}
  .infobox h4{margin:0 0 6px;font-family:'Lato',sans-serif;font-size:.74rem;letter-spacing:.12em;text-transform:uppercase;
    color:var(--crimson);font-weight:900;}
  .infobox b{color:var(--ink)} .infobox ul{margin:7px 0 0;padding-left:18px} .infobox li{margin:3px 0}
  .empty-note{text-align:left;padding:8px 0 0;color:var(--ink-soft);font-size:.9rem;}
  .legend{margin-top:22px;padding-top:16px;border-top:1px solid var(--line);
    display:grid;grid-template-columns:repeat(auto-fit,minmax(230px,1fr));gap:14px 26px;font-size:.8rem;color:var(--ink-soft);}
  .legend h4{margin:0 0 6px;font-size:.7rem;letter-spacing:.13em;text-transform:uppercase;color:var(--blue);font-weight:900;}
  .legend p{margin:0 0 6px}
  .legend .swatch{display:inline-block;width:10px;height:10px;border-radius:50%;margin-right:6px;vertical-align:middle}
  footer.foot{margin-top:30px;font-size:.74rem;color:var(--ink-soft);text-align:center;border-top:2px solid var(--gold);padding-top:14px;}
  footer.foot b{color:var(--crimson)}
  .toast{position:fixed;left:50%;bottom:26px;transform:translateX(-50%) translateY(20px);background:var(--blue);color:#fff;
    padding:11px 20px;border-radius:9px;font-size:.84rem;font-weight:700;opacity:0;pointer-events:none;
    transition:opacity .25s,transform .25s;box-shadow:0 8px 24px rgba(27,58,107,.3);z-index:50;}
  .toast.show{opacity:1;transform:translateX(-50%) translateY(0)}
  @media (max-width:560px){.entry{grid-template-columns:2rem 1fr}.panel{padding:16px 14px 22px}.tab{padding:8px 10px;font-size:.8rem}}
  @media (prefers-reduced-motion:reduce){*{transition:none!important}}
</style>
</head>
<body>
<div class="wrap">
  <header class="masthead">
    <p class="eyebrow"><span class="dot"></span> __EYEBROW__ <span class="dot"></span></p>
    <h1>__H1_PRE__<em>__H1_EM__</em></h1>
    <p class="scope">__ESCOPO_HTML__</p>
    <div class="meta-row">
      <span><strong id="totalCount">—</strong> referências</span>
      <span id="langCount">— línguas catalogadas</span>
      <span>Ordenação ABNT (autor · ano)</span>
      <span id="dataGer">Atualizado</span>
    </div>
  </header>

  <div class="criteria">__CRITERIOS_HTML__</div>

  <nav class="tabs" id="tabs" role="tablist" aria-label="Abas por idioma"></nav>
  <section class="panel" id="panel" role="tabpanel" aria-live="polite"></section>

  <div class="legend">
    <div>
      <h4>Categoria &amp; acesso</h4>
      <p><span class="swatch" style="background:#3f7d54"></span><b>Aberto</b> — texto integral livre (open access / domínio público).</p>
      <p><span class="swatch" style="background:#9a7322"></span><b>Parcial</b> — prévia (Google Books) ou empréstimo digital (Internet Archive).</p>
      <p><span class="swatch" style="background:#6b6258"></span><b>Fechado</b> — atrás de assinatura; metadados e citação completos.</p>
      <p><span class="swatch" style="background:#365b86"></span><b>Impresso</b> — sem cópia digital conhecida; consulta física.</p>
    </div>
    <div>
      <h4>Convenções</h4>
      <p>Cada obra é arquivada pela <b>língua do seu texto erudito</b>.</p>
      <p>As abas organizam a bibliografia segundo o idioma principal de cada publicação.</p>
      <p><b>Lista simples:</b> exporta apenas as referências, sem número, notas ou classificações.</p>
    </div>
  </div>

  <footer class="foot">__RODAPE_HTML__</footer>
</div>
<div class="toast" id="toast"></div>

<script>
const DATA = /*__DATA__*/;
const META = /*__META__*/;

const LANGS = [
  {code:"all", label:"Resultados totais"},
  {code:"pt",  label:"Português"},
  {code:"en",  label:"Inglês"},
  {code:"es",  label:"Espanhol"},
  {code:"de",  label:"Alemão"},
  {code:"it",  label:"Italiano"},
  {code:"fr",  label:"Francês"},
  {code:"he",  label:"Hebraico"},
  {code:"other", label:"Outras línguas"}
];
const LANG_NOTE = Object.assign({
  all:"Todas as referências, em ordem alfabética de autor (depois por ano), no padrão ABNT.",
  pt:"Referências cujo texto erudito está em português.",
  en:"Referências cujo texto erudito está em inglês.",
  es:"Referências cujo texto erudito está em espanhol.",
  de:"Referências cujo texto erudito está em alemão.",
  it:"Referências cujo texto erudito está em italiano.",
  fr:"Referências cujo texto erudito está em francês.",
  he:"Publicações cujo texto principal está em hebraico.",
  other:"Publicações em outros idiomas, identificados quando possível."
}, (META && META.langNotes) || {});

const CAT_ORDER = /*__CAT_ORDER__*/;
const ACC_LABEL = /*__ACC_LABEL__*/;
let current = "all";

function escapeHtml(s){return String(s).replace(/[&<>"']/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;","\"":"&quot;","'":"&#39;"}[c]));}
function mdToHtml(s, rtl){ if(rtl || /<span/.test(s)) return String(s).replace(/\*(.+?)\*/g,"<em>$1</em>"); return escapeHtml(s).replace(/\*(.+?)\*/g,"<em>$1</em>"); }
function plainCite(s){ return String(s).replace(/<[^>]+>/g,"").replace(/\*(.+?)\*/g,"$1"); }

function entriesFor(code){
  let list = (code==="all") ? DATA.slice() : DATA.filter(e=>e.lang===code);
  list.sort((a,b)=>{
    const ak=(a.sk||"").toLowerCase(), bk=(b.sk||"").toLowerCase();
    if(ak<bk) return -1; if(ak>bk) return 1;
    if((a.y||0)!==(b.y||0)) return (a.y||0)-(b.y||0);
    return (CAT_ORDER[a.cat]||99)-(CAT_ORDER[b.cat]||99);
  });
  return list;
}
function renderTabs(){
  const nav = document.getElementById("tabs"); nav.innerHTML="";
  let used = 0;
  LANGS.forEach(l=>{
    const n = (l.code==="all") ? DATA.length : DATA.filter(e=>e.lang===l.code).length;
    if(l.code!=="all" && n>0) used++;
    const b=document.createElement("button");
    b.className="tab"; b.setAttribute("role","tab");
    b.setAttribute("aria-selected", l.code===current ? "true":"false");
    b.innerHTML = `${l.label} <span class="cnt">${n}</span>`;
    b.onclick=()=>{current=l.code;renderTabs();renderPanel();};
    nav.appendChild(b);
  });
  document.getElementById("totalCount").textContent = DATA.length;
  document.getElementById("langCount").textContent = used + " línguas catalogadas";
  document.getElementById("dataGer").textContent = "Atualizado em " + (META.data || "");
}
function chipHtml(e){
  let h = `<span class="chip cat">${escapeHtml(e.cat)}</span>`;
  h += `<span class="chip a-${e.acc}">${ACC_LABEL[e.acc]||e.acc}</span>`;
  if(e.vlang) h += `<span class="chip cat">Versão: ${escapeHtml(e.vlang)}</span>`;

  return h;
}
function renderPanel(){
  const panel=document.getElementById("panel");
  const list=entriesFor(current);
  const langObj=LANGS.find(l=>l.code===current);
  let html = `<div class="panel-head">
    <div class="lead"><p class="lang-name">${langObj.label}</p>
    <p class="lang-note">${escapeHtml(LANG_NOTE[current]||"")}</p></div>
    <div class="export-actions">
      <button class="btn-export" onclick="exportMd('${current}', false)" title="Referências com classificação e observações">Exportar Markdown completo</button>
      <button class="btn-export secondary" onclick="exportMd('${current}', true)" title="Somente as referências, uma por parágrafo">Exportar lista simples (.md)</button>
      <button class="btn-export secondary" onclick="exportTxt('${current}')" title="Abre no Bloco de Notas ou no TextEdit">Exportar lista simples (.txt)</button>
    </div></div>`;
  if(list.length===0){
    html += `<p class="empty-note">Nenhuma referência nesta aba.</p>`;
  } else {
    html += `<ol class="biblist">`;
    list.forEach((e,i)=>{
      html += `<li class="entry"><div class="num">${i+1}.</div>
        <div class="cite">${mdToHtml(e.md, e.he===true)}${e.note?`<span class="clarify">${escapeHtml(e.note)}</span>`:""}</div>
        <div class="chips">${chipHtml(e)}</div></li>`;
    });
    html += `</ol>`;
  }
  if(META.notas && META.notas[current]) html += `<div class="infobox">${META.notas[current]}</div>`;
  panel.innerHTML = html;
}
function plainReference(s){
  return plainCite(s).replace(/\s+/g," ").trim();
}
function simpleText(code){
  const list=entriesFor(code);
  return list.map(e=>plainReference(e.md)).filter(Boolean).join("\n\n") + (list.length ? "\n" : "");
}
function exportMd(code, simplified=false){
  const list=entriesFor(code);
  const langObj=LANGS.find(l=>l.code===code);
  const names={all:"totais",pt:"portugues",en:"ingles",es:"espanhol",de:"alemao",it:"italiano",fr:"frances",he:"hebraico",other:"outras-linguas"};
  const suffix=names[code]||code;
  const tema=(META.tema||"tema").toLowerCase().normalize("NFD").replace(/[\u0300-\u036f]/g,"").replace(/[^a-z0-9]+/g,"-").replace(/^-|-$/g,"")||"tema";
  if(simplified){
    download(`bibliografia-${tema}_${suffix}-simplificada.md`,simpleText(code),"text/markdown");
    toast(`Lista simplificada: ${list.length} ${list.length===1?"referência":"referências"}`);
    return;
  }
  let md=`# Levantamento bibliográfico — ${META.tema||""}\n## Aba: ${langObj.label}\n\n`;
  const credito=[META.instituicao,META.autor].filter(Boolean);
  if(credito.length) md+=`> ${credito.join(" · ")}\n`;
  if(META.data) md+=`> Gerado em ${META.data}\n`;
  md+=`> Ordenação alfabética por autor e, em seguida, por ano.\n\n`;
  if(!list.length){md+="_Nenhuma referência nesta língua._\n\n";}
  else list.forEach((e,i)=>{
    md+=`${i+1}. ${plainCite(e.md)}\n`;
    md+=`   — ${e.cat||"Não classificado"} · ${ACC_LABEL[e.acc]||e.acc||"Acesso não informado"}`;
    if(e.vlang) md+=` · Idioma/versão: ${e.vlang}`;
    md+="\n";
    if(e.note) md+=`   ${e.note}\n`;
    md+="\n";
  });
  if(META.notasMd && META.notasMd[code]) md+=`---\n${META.notasMd[code]}\n`;
  download(`bibliografia-${tema}_${suffix}.md`,md,"text/markdown");
  toast(`Markdown completo: ${list.length} ${list.length===1?"referência":"referências"}`);
}
function exportTxt(code){
  const list=entriesFor(code);
  const names={all:"totais",pt:"portugues",en:"ingles",es:"espanhol",de:"alemao",it:"italiano",fr:"frances",he:"hebraico",other:"outras-linguas"};
  const tema=(META.tema||"tema").toLowerCase().normalize("NFD").replace(/[\u0300-\u036f]/g,"").replace(/[^a-z0-9]+/g,"-").replace(/^-|-$/g,"")||"tema";
  download(`bibliografia-${tema}_${names[code]||code}-simplificada.txt`,simpleText(code),"text/plain");
  toast(`Texto simples: ${list.length} ${list.length===1?"referência":"referências"}`);
}
function download(filename, content, mime){
  const blob=new Blob([content],{type:(mime||"text/plain")+";charset=utf-8"});
  const url=URL.createObjectURL(blob);
  const a=document.createElement("a"); a.href=url; a.download=filename;
  document.body.appendChild(a); a.click(); document.body.removeChild(a);
  setTimeout(()=>URL.revokeObjectURL(url),1500);
}
let toastTimer;
function toast(msg){
  const t=document.getElementById("toast"); t.textContent=msg; t.classList.add("show");
  clearTimeout(toastTimer); toastTimer=setTimeout(()=>t.classList.remove("show"),2600);
}
renderTabs(); renderPanel();
</script>
</body>
</html>
"""

# --------------------------------------------------------------------------- #
#  Lógica do gerador                                                          #
# --------------------------------------------------------------------------- #
def _js_json(obj):
    """JSON seguro para embutir dentro de <script> (evita fechar a tag)."""
    return json.dumps(obj, ensure_ascii=False).replace("</", "<\\/")


def preparar_meta(dados):
    """Devolve uma cópia de `meta` com a data preenchida (data do dia se vazia)."""
    meta = dict(dados.get("meta", {}))
    if not meta.get("data"):
        meta["data"] = datetime.date.today().strftime("%d/%m/%Y")
    return meta


def construir(dados, meta=None):
    meta = meta or preparar_meta(dados)
    refs = dados.get("referencias", [])

    # METADADOS expostos ao JS (apenas o necessário p/ render + export)
    meta_js = {
        "tema": meta.get("tema", ""),
        "autor": meta.get("autor", ""),
        "instituicao": meta.get("instituicao", ""),
        "data": meta["data"],
        "langNotes": meta.get("lang_notes", {}),
        "notas": meta.get("notas", {}),
        "notasMd": meta.get("notas_md", {}),
    }

    titulo_html = meta.get("titulo_html") or f"Levantamento bibliográfico — {meta.get('tema','')}"

    repl = {
        "__TITULO_HTML__": titulo_html,
        "__EYEBROW__": meta.get("eyebrow", "Levantamento bibliográfico acadêmico"),
        "__H1_PRE__": meta.get("h1_pre", "Tema: "),
        "__H1_EM__": meta.get("h1_em", meta.get("tema", "")),
        "__ESCOPO_HTML__": meta.get("escopo_html", ""),
        "__CRITERIOS_HTML__": meta.get("criterios_html", ""),
        "__RODAPE_HTML__": meta.get("rodape_html", "Levantamento bibliográfico para fins de pesquisa."),
    }
    html = TEMPLATE
    for k, v in repl.items():
        html = html.replace(k, str(v))
    html = html.replace("/*__CAT_ORDER__*/", _js_json(ORDEM_CATEGORIAS))
    html = html.replace("/*__ACC_LABEL__*/", _js_json(ACESSOS))
    html = html.replace("/*__DATA__*/", _js_json(refs))
    html = html.replace("/*__META__*/", _js_json(meta_js))
    return html


def slug(s):
    import unicodedata
    s = unicodedata.normalize("NFD", s or "tema")
    s = "".join(c for c in s if unicodedata.category(c) != "Mn").lower()
    return re.sub(r"[^a-z0-9]+", "-", s).strip("-") or "tema"


def referencias_ordenadas(refs, lingua="all"):
    itens = [e for e in refs if lingua == "all" or e.get("lang") == lingua]
    return sorted(itens, key=lambda e: (
        str(e.get("sk") or "").lower(), e.get("y") or 0,
        ORDEM_CATEGORIAS.get(e.get("cat"), 99)))


def referencia_simples(referencia):
    """Descarta marcas de itálico/HTML, mas preserva os dados da citação."""
    s = re.sub(r"<[^>]*>", "", str(referencia or ""))
    s = html_lib.unescape(s)
    s = re.sub(r"(?<!\\)\*{1,2}", "", s)  # asteriscos de Markdown
    s = s.replace("\\*", "*")
    return re.sub(r"\s+", " ", s).strip()


def exportacao_simplificada(refs):
    linhas = [referencia_simples(e.get("md", "")) for e in referencias_ordenadas(refs)]
    linhas = [linha for linha in linhas if linha]
    return "\n\n".join(linhas) + ("\n" if linhas else "")


def exportacao_completa(refs, meta):
    itens = referencias_ordenadas(refs)
    linhas = [f"# Levantamento bibliográfico — {meta.get('tema','')}",
              "## Aba: Resultados totais", ""]
    credito = " · ".join(v for v in (meta.get("instituicao"), meta.get("autor")) if v)
    if credito:
        linhas.append(f"> {credito}")
    if meta.get("data"):
        linhas.append(f"> Gerado em {meta['data']}")
    linhas.extend(["> Ordenação alfabética por autor e, em seguida, por ano.", ""])
    for i, e in enumerate(itens, 1):
        linhas.append(f"{i}. {referencia_simples(e.get('md'))}")
        info = f"   — {e.get('cat') or 'Não classificado'} · {ACESSOS.get(e.get('acc'), 'Acesso não informado')}"
        if e.get("vlang"):
            info += f" · Idioma/versão: {e['vlang']}"
        linhas.append(info)
        if e.get("note"):
            linhas.append(f"   {e['note']}")
        linhas.append("")
    if meta.get("notas_md", {}).get("all"):
        linhas.extend(["---", meta["notas_md"]["all"]])
    return "\n".join(linhas) + "\n"


# --------------------------------------------------------------------------- #
#  Leitura e conferência do JSON                                              #
# --------------------------------------------------------------------------- #
def erro(msg):
    print(f"ERRO: {msg}", file=sys.stderr)
    sys.exit(1)


def aviso(msg):
    print(f"Aviso: {msg}", file=sys.stderr)


def carregar_dados(caminho):
    """Lê o JSON em UTF-8 (com ou sem BOM).

    Se a IA devolveu o JSON dentro de cercas ```json ou com texto antes/depois,
    aproveita somente o trecho entre a primeira "{" e a última "}" e avisa.
    """
    arq = pathlib.Path(caminho)
    if not arq.is_file():
        erro(f"arquivo '{caminho}' não encontrado. Rode o comando dentro da pasta "
             "do kit (use cd) ou informe o caminho completo do JSON.")
    try:
        texto = arq.read_text(encoding="utf-8-sig")
    except UnicodeDecodeError:
        erro(f"'{caminho}' não está em UTF-8. Abra o arquivo no editor de texto e "
             "salve-o novamente com a codificação UTF-8.")
    try:
        return json.loads(texto)
    except json.JSONDecodeError as e:
        ini, fim = texto.find("{"), texto.rfind("}")
        if 0 <= ini < fim and (ini > 0 or fim < len(texto.rstrip()) - 1):
            try:
                dados = json.loads(texto[ini:fim + 1])
            except json.JSONDecodeError:
                pass
            else:
                aviso("havia texto ou cercas de código fora do JSON; foram ignorados. "
                      "Confira se nada importante ficou de fora.")
                return dados
        erro(f"JSONDecodeError — o JSON é inválido (linha {e.lineno}, coluna {e.colno}: {e.msg}). "
             "Apague tudo o que estiver fora das chaves { } e confira vírgulas e aspas.")


def conferir(dados):
    """Avisos que não impedem a geração, mas indicam dados a revisar."""
    if not isinstance(dados, dict) or not isinstance(dados.get("referencias"), list):
        erro('o JSON precisa ter os blocos "meta" e "referencias" (uma lista). '
             "Gere um molde com: --esquema -o dados.json")
    refs = dados["referencias"]
    nao_confirmados = 0
    for n, e in enumerate(refs, 1):
        rotulo = f"referência {n} ({e.get('sk') or 'sem sk'})"
        if not str(e.get("md") or "").strip():
            aviso(f"{rotulo}: campo md vazio; ela não aparecerá nas listas simples.")
        if e.get("lang") not in LINGUAS:
            aviso(f"{rotulo}: lang={e.get('lang')!r} não é um código previsto "
                  f"({', '.join(LINGUAS)}); ela só aparecerá em Resultados totais.")
        if e.get("acc") not in ACESSOS:
            aviso(f"{rotulo}: acc={e.get('acc')!r} não é um valor previsto "
                  f"({', '.join(ACESSOS)}).")
        if "NÃO CONFIRMADO" in str(e.get("note") or "").upper():
            nao_confirmados += 1
    if nao_confirmados:
        aviso(f"{nao_confirmados} referência(s) marcada(s) como NÃO CONFIRMADO. "
              "Confirme-as na fonte ou retire-as antes da versão final.")
    return refs


def main():
    ap = argparse.ArgumentParser(
        description=f"Kit Bibliográfico v{VERSAO}: gera a página HTML (com abas por idioma) "
                    "e, opcionalmente, listas MD/TXT a partir de um JSON revisado.")
    ap.add_argument("dados", nargs="?", help="arquivo JSON de entrada (ex.: dados.json)")
    ap.add_argument("-o", "--saida", help="arquivo de saída (HTML; com --esquema, o JSON-molde)")
    ap.add_argument("--esquema", action="store_true",
                    help="cria um JSON-molde (em -o) ou o imprime na tela, e sai")
    ap.add_argument("--exportar-textos", action="store_true",
                    help="também grava Markdown completo, Markdown simplificado e TXT simplificado")
    ap.add_argument("--substituir", action="store_true",
                    help="com --esquema -o, permite substituir um arquivo existente")
    args = ap.parse_args()

    if args.esquema:
        molde = json.dumps(ESQUEMA, ensure_ascii=False, indent=2) + "\n"
        if args.saida:
            destino = pathlib.Path(args.saida)
            if destino.exists() and not args.substituir:
                erro(f"'{destino}' já existe e não foi alterado. Escolha outro nome "
                     "ou acrescente --substituir.")
            destino.write_text(molde, encoding="utf-8")
            print(f"OK · molde JSON criado em {destino}")
            return
        try:
            sys.stdout.write(molde)
        except BrokenPipeError:
            pass  # saída interrompida por | head, | less etc. — inofensivo
        return
    if not args.dados:
        ap.error("informe o JSON de entrada (ou use --esquema). Ex.: python3 gerar_bibliografia.py dados.json")

    dados = carregar_dados(args.dados)
    refs = conferir(dados)
    meta = preparar_meta(dados)

    tema = meta.get("tema", "tema")
    saida = pathlib.Path(args.saida or f"bibliografia-{slug(tema)}.html")
    criados = [saida]
    saida.write_text(construir(dados, meta), encoding="utf-8")

    if args.exportar_textos:
        base = str(saida.with_suffix(""))
        simples = exportacao_simplificada(refs)
        textos = {
            base + "_totais.md": exportacao_completa(refs, meta),
            base + "_totais-simplificada.md": simples,
            base + "_totais-simplificada.txt": simples,
        }
        for filename, content in textos.items():
            pathlib.Path(filename).write_text(content, encoding="utf-8")
            criados.append(pathlib.Path(filename))

    print(f"OK · {len(refs)} {'referência' if len(refs) == 1 else 'referências'} · '{tema}'")
    print(f"Arquivos criados ({len(criados)}):")
    for c in criados:
        print(f"  -> {c}")


if __name__ == "__main__":
    main()
