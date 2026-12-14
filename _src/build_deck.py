"""Gera apresentacao.html a partir da cópia da apresentação em _src/deck (deck.json, deck.css, slides/)."""
import json, os, re
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = os.path.join(ROOT, "_src/deck")
deck = json.load(open(os.path.join(D, "deck.json")))
css = open(os.path.join(D, "deck.css")).read()
def scope(css):
    out=[];i=0;depth=0
    for m in re.finditer(r"([^{}]+)\{([^{}]*)\}|([^{}]+)\{|\}", css):
        if m.group(1) is not None:
            sel=m.group(1).strip()
            if sel.startswith("@") or re.fullmatch(r"(from|to|[\d.]+%)(\s*,\s*(from|to|[\d.]+%))*", sel):
                out.append(sel+"{"+m.group(2)+"}")
            else:
                parts=[]
                for x in sel.split(","):
                    x=x.strip()
                    x=".stage" if x in(":root","body","html") else ".stage "+x
                    parts.append(x)
                out.append(",".join(parts)+"{"+m.group(2)+"}")
        elif m.group(3) is not None:
            out.append(m.group(3).strip()+"{")
        else:
            out.append("}")
    return "\n".join(out)
css = ".stage .tag{display:flex;background:none;border-radius:0;padding:0;margin:0;font-size:inherit;color:inherit}\n.stage th,.stage td{font-size:inherit;border-top:0}\n.stage table{background:none;border-radius:0}\n.stage .pill{border:0;margin:0}\n.stage .card{padding:0;border-radius:0;background:none}\n.stage .note{font-size:inherit;margin:0;color:inherit}\n" + scope(css)
fonts = "".join(f'<link href="{f["href"]}" rel="stylesheet">' for f in deck["faces"].values())
slides = []
for i, sid in enumerate(deck["order"]):
    s = open(os.path.join(D, "slides", sid + ".html")).read()
    s = re.sub(r"<aside>.*?</aside>", "", s, flags=re.S)
    s = re.sub(r'src="/_blob/[0-9a-f]+"', 'src="assets/logo.png"', s)
    slides.append(f'<div class="frame" id="s{i+1}"><div class="stage">{s}</div></div>')
html = f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Apresentação · Escola do Imigrante</title>
<meta name="description" content="Apresentação do novo currículo da Escola do Imigrante para a diretoria da Uptalk.">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
{fonts}
<link href="https://fonts.googleapis.com/css2?family=Alfa+Slab+One&family=Archivo:wght@500;600;700;800&family=Inter:wght@400;500;600&family=Yellowtail&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/site.css?v=4">
<style>
.deck{{--w:1920px}}
.deckwrap{{max-width:1240px;margin:0 auto;padding:0 max(16px,4vw) 40px;display:grid;gap:18px}}
.frame{{position:relative;width:100%;aspect-ratio:16/9;border-radius:16px;overflow:hidden;box-shadow:0 8px 30px -18px #0005;background:#F2F3F7}}
.stage{{position:absolute;top:0;left:0;width:1920px;height:1080px;transform-origin:0 0}}
.stage section{{width:1920px;height:1080px;box-sizing:border-box;margin:0}}
.stage *{{box-sizing:border-box}}
.stage h1,.stage h2,.stage h3{{line-height:1.1}}
.stage x-shape{{background:none!important;display:inline-flex;align-items:center;justify-content:center;color:#4B3BE8;font-size:48px;font-weight:700;line-height:1}}
x-shape[kind=arrow-right]::before{{content:"→"}}
x-shape[kind=arrow-down]::before{{content:"↓"}}
.dtools{{display:flex;justify-content:space-between;align-items:center;gap:12px;flex-wrap:wrap}}
</style>
<style>{css.replace("</", "<\\/")}</style>
<style>.stage section{{width:1920px;height:1080px}}</style>
</head>
<body>
<header><div class="wrap">
<a href="index.html"><img class="logo" src="assets/logo.png" alt="Uptalk"></a>
<nav><a href="index.html">Visão geral</a><a href="apresentacao.html" aria-current="page">Apresentação</a><a href="faixas/faixa-1.html">Faixa 1</a><a href="faixas/faixa-2.html">Faixa 2</a><a href="faixas/faixa-3.html">Faixa 3</a><a href="faixas/faixa-4.html">Faixa 4</a></nav>
</div></header>
<div class="hero"><div class="wrap">
<span class="pill">Proposta para a diretoria</span>
<h1>{deck["title"]}</h1>
<p class="lead">{len(slides)} slides. A mesma apresentação feita para a diretoria, agora no site.</p>
</div></div>
<div class="deckwrap">{''.join(slides)}</div>
<footer><div class="wrap"><img src="assets/logo.png" alt="Uptalk"><span>Uptalk · Escola do Imigrante · proposta de currículo em construção</span></div></footer>
<script>
{{const fit=()=>document.querySelectorAll('.frame').forEach(f=>{{f.firstElementChild.style.transform=`scale(${{f.clientWidth/1920}})`}});
const ro=new ResizeObserver(fit);document.querySelectorAll('.frame').forEach(f=>ro.observe(f));fit();}}
</script>
</body>
</html>
"""
open(os.path.join(ROOT, "_src/deck_base.html"), "w").write(html)
print("deck ok", len(slides))
