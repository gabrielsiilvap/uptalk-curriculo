"""Gera a prévia premium em preview/ a partir das páginas já construídas. Rode depois de build.py e build_deck.py."""
import os, shutil, glob
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "preview")
shutil.rmtree(OUT, ignore_errors=True)
os.makedirs(os.path.join(OUT, "assets"))
shutil.copy(os.path.join(ROOT, "assets/logo.png"), os.path.join(OUT, "assets/logo.png"))
shutil.copy(os.path.join(ROOT, "assets/site.css"), os.path.join(OUT, "assets/site.css"))
for n in ("chrome", "content"):
    shutil.copy(os.path.join(ROOT, f"_src/premium/{n}.css"), os.path.join(OUT, f"assets/p-{n}.css"))
FONT = '<link href="https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght,SOFT@0,9..144,300..600,0..100;1,9..144,300..600,0..100&display=swap" rel="stylesheet">'
pages = ["index.html", "apresentacao.html"] + sorted(glob.glob("faixas/*.html", root_dir=ROOT) + glob.glob("modulos/*.html", root_dir=ROOT) + glob.glob("missoes/*.html", root_dir=ROOT))
for rel in pages:
    s = open(os.path.join(ROOT, rel)).read()
    up = "../" * rel.count("/")
    css = f'<link rel="stylesheet" href="{up}assets/p-chrome.css?v=1">'
    if rel != "apresentacao.html":
        css += f'<link rel="stylesheet" href="{up}assets/p-content.css?v=1">'
    s = s.replace("</head>", f'<meta name="robots" content="noindex">{FONT}{css}\n</head>', 1)
    p = os.path.join(OUT, rel); os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, "w").write(s)
print("preview ok", len(pages))
