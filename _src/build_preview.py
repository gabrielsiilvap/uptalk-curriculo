"""Gera a prévia premium (v2) em preview/. Rode: python3 _src/build_preview.py"""
import os, shutil, subprocess, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.environ.get("PREVIEW_OUT") or os.path.join(ROOT, "preview")
shutil.rmtree(OUT, ignore_errors=True)
os.makedirs(os.path.join(OUT, "assets"))
shutil.copy(os.path.join(ROOT, "assets/logo.png"), os.path.join(OUT, "assets/logo.png"))
shutil.copy(os.path.join(ROOT, "_src/premium/site.css" if os.path.exists(os.path.join(ROOT, "_src/premium/site.css")) else "assets/site.css"), os.path.join(OUT, "assets/site.css"))
for n in ("chrome", "content"):
    shutil.copy(os.path.join(ROOT, f"_src/premium/{n}.css"), os.path.join(OUT, f"assets/p-{n}.css"))
for n in ("v2", "v2-base"):
    shutil.copy(os.path.join(ROOT, f"_src/premium/{n}.css"), os.path.join(OUT, f"assets/{n}.css"))
shutil.copy(os.path.join(ROOT, "_src/premium/v3.css"), os.path.join(OUT, "assets/v3.css"))
shutil.copytree(os.path.join(ROOT, "assets/ill"), os.path.join(OUT, "assets/ill"))
# v3: a fonte de texto vem de uma variável, não do Inter fixo
for f in os.listdir(os.path.join(OUT, "assets")):
    if f.endswith(".css") and f != "site.css":
        q = os.path.join(OUT, "assets", f); c = open(q).read()
        for a in ("Inter,system-ui,sans-serif", "Inter,sans-serif", "'Inter',sans-serif"): c = c.replace(a, "var(--sans)")
        open(q, "w").write(c)
env = dict(os.environ, SITE_OUT=OUT)
subprocess.run([sys.executable, os.path.join(ROOT, "_src/build.py")], check=True, env=env, cwd=ROOT)
# apresentação: mesma página do site principal, com cabeçalho e rodapé novos
s = open(os.path.join(ROOT, "_src/deck_base.html")).read()
sys.path.insert(0, os.path.join(ROOT, "_src")); os.environ["SITE_OUT"] = OUT
from build import FONT2 as FONT
s = s.replace("</head>", f'<meta name="robots" content="noindex">{FONT}<link rel="stylesheet" href="assets/p-chrome.css?v=2"><link rel="stylesheet" href="assets/v2.css?v=1"><link rel="stylesheet" href="assets/v3.css?v=1">\n</head>', 1)
sys.path.insert(0, os.path.join(ROOT, "_src")); os.environ["SITE_OUT"] = OUT
import re
from build import header2
s = re.sub(r"<header>.*?</header>", header2("").replace('<a class="cta" href="apresentacao.html">', '<a class="cta" aria-current="page" href="apresentacao.html">'), s, count=1, flags=re.S)
open(os.path.join(OUT, "apresentacao.html"), "w").write(s)
print("preview v2 ok")
