"""Regénère site/img/drapeaux-sprite.webp (tous les drapeaux du bandeau en une seule image).
À lancer après avoir ajouté un pays dans src/pays.py : python3 src/sprite.py  (puis python3 src/build.py).
Nécessite Playwright (node) et Pillow."""
import json, os, subprocess, sys, tempfile
from PIL import Image
ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ICI)
from pays import PAYS

COLS, TW, TH = 16, 96, 72  # tuile 2x pour un affichage en 48x36
codes = list(dict.fromkeys(c for c, *_ in PAYS))
site = os.path.join(ICI, "..", "site")
rows = (len(codes) + COLS - 1) // COLS
html = (f'<html><body style="margin:0;background:transparent"><div style="display:grid;grid-template-columns:repeat({COLS},{TW}px);grid-auto-rows:{TH}px;width:{COLS*TW}px">'
        + "".join(f'<img src="file://{os.path.abspath(site)}/img/drapeaux/{c}.svg" style="width:{TW}px;height:{TH}px;object-fit:cover;display:block">' for c in codes)
        + "</div></body></html>")
tmp = tempfile.mkdtemp()
open(os.path.join(tmp, "s.html"), "w").write(html)
png = os.path.join(tmp, "s.png")
js = f"""const {{chromium}}=require('playwright');(async()=>{{const b=await chromium.launch();const p=await b.newPage({{viewport:{{width:{COLS*TW},height:{rows*TH}}}}});
await p.goto('file://{tmp}/s.html');await p.waitForTimeout(800);await p.screenshot({{path:'{png}',omitBackground:true}});await b.close()}})();"""
open(os.path.join(tmp, "s.js"), "w").write(js)
subprocess.run(["node", os.path.join(tmp, "s.js")], check=True)
Image.open(png).save(os.path.join(site, "img", "drapeaux-sprite.webp"), "WEBP", quality=86, method=6)
print(len(codes), "drapeaux,", os.path.getsize(os.path.join(site, "img", "drapeaux-sprite.webp")) // 1024, "Ko")
