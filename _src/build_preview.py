"""Gera a prévia premium (v2) em preview/. Rode: python3 _src/build_preview.py"""
import os, shutil, subprocess, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "preview")
shutil.rmtree(OUT, ignore_errors=True)
os.makedirs(os.path.join(OUT, "assets"))
shutil.copy(os.path.join(ROOT, "assets/logo.png"), os.path.join(OUT, "assets/logo.png"))
shutil.copy(os.path.join(ROOT, "assets/site.css"), os.path.join(OUT, "assets/site.css"))
for n in ("chrome", "content"):
    shutil.copy(os.path.join(ROOT, f"_src/premium/{n}.css"), os.path.join(OUT, f"assets/p-{n}.css"))
for n in ("v2", "v2-base"):
    shutil.copy(os.path.join(ROOT, f"_src/premium/{n}.css"), os.path.join(OUT, f"assets/{n}.css"))
env = dict(os.environ, SITE_OUT=OUT)
subprocess.run([sys.executable, os.path.join(ROOT, "_src/build.py")], check=True, env=env, cwd=ROOT)
# apresentação: mesma página do site principal, com cabeçalho e rodapé novos
s = open(os.path.join(ROOT, "apresentacao.html")).read()
FONT = '<link href="https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght,SOFT@0,9..144,300..600,0..100;1,9..144,300..600,0..100&display=swap" rel="stylesheet">'
s = s.replace("</head>", f'<meta name="robots" content="noindex">{FONT}<link rel="stylesheet" href="assets/p-chrome.css?v=2"><link rel="stylesheet" href="assets/v2.css?v=1">\n</head>', 1)
sys.path.insert(0, os.path.join(ROOT, "_src")); os.environ["SITE_OUT"] = OUT
import re
from build import header2
s = re.sub(r"<header>.*?</header>", header2("").replace('<a class="cta" href="apresentacao.html">', '<a class="cta" aria-current="page" href="apresentacao.html">'), s, count=1, flags=re.S)
open(os.path.join(OUT, "apresentacao.html"), "w").write(s)
print("preview v2 ok")
