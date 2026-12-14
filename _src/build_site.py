"""Gera o site publicado (raiz do repositório) com o visual v3. Rode: python3 _src/build_site.py"""
import os, shutil, subprocess, sys, tempfile
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
tmp = os.path.join(tempfile.gettempdir(), "uptalk_site")
env = dict(os.environ, PREVIEW_OUT=tmp)
subprocess.run([sys.executable, os.path.join(ROOT, "_src/build_preview.py")], check=True, env=env, cwd=ROOT)
for d in ("faixas", "modulos", "missoes"):
    shutil.rmtree(os.path.join(ROOT, d), ignore_errors=True)
for dp, dn, fn in os.walk(tmp):
    for f in fn:
        src = os.path.join(dp, f); rel = os.path.relpath(src, tmp); dst = os.path.join(ROOT, rel)
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        if f.endswith(".html"):
            open(dst, "w").write(open(src).read().replace('<meta name="robots" content="noindex">', ""))
        else:
            shutil.copy(src, dst)
# a antiga prévia agora aponta para o site principal
shutil.rmtree(os.path.join(ROOT, "preview"), ignore_errors=True)
os.makedirs(os.path.join(ROOT, "preview"))
open(os.path.join(ROOT, "preview/index.html"), "w").write('<!DOCTYPE html><meta charset="utf-8"><meta http-equiv="refresh" content="0; url=../"><link rel="canonical" href="../"><title>Uptalk</title><a href="../">Ir para o site</a>')
print("site ok")
