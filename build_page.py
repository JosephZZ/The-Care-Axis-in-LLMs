"""Assemble docs/index.html: the deck as one scrolling page, each slide a section scaled to the viewport width."""
import os, re, sys
EN = sys.argv[1]
LANG = sys.argv[2] if len(sys.argv) > 2 else "en"
OUTFILE = sys.argv[3] if len(sys.argv) > 3 else "index.html"
LANGS = sys.argv[4].split(",") if len(sys.argv) > 4 else ["en"]
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "docs")
ORDER = ["cover", "chain", "example", "whom", "saydo", "equation", "dirmethod", "terms", "causal", "recog", "binding", "route", "gain", "learn", "intervene", "close"]
css = open(os.path.join(EN, "deck.css") if os.path.exists(os.path.join(EN, "deck.css")) else os.path.join(EN, "project", "deck.css")).read()
SL = os.path.join(EN, "slides") if os.path.isdir(os.path.join(EN, "slides")) else os.path.join(EN, "project", "slides")
secs = []
for i, sid in enumerate(ORDER):
    h = open(os.path.join(SL, sid + ".html")).read()
    h = re.sub(r"<aside>[\s\S]*?</aside>", "", h)
    secs.append(f'<div class="slot" id="s-{sid}"><div class="slide">{h}</div></div>')
NAMES = {"en": ("English", "index.html"), "zh": ("中文", "zh.html")}
OPTS = "".join(f'<option value="{NAMES[l][1]}"{" selected" if l == LANG else ""}>{NAMES[l][0]}</option>' for l in LANGS) + ("" if "en" in LANGS else '<option disabled>English (coming soon)</option>')
page = f"""<!doctype html>
<html lang="{LANG}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>The Care Axis in LLM Agents</title>
<meta name="description" content="How LLM agents weigh whose interests count: a behavioural regularity, the internal care axis, harm recognition, how post-training teaches the decision to use it, and interventions.">
<link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?family=Noto+Sans+SC:wght@400;500;700&display=swap" rel="stylesheet">
<style>
html,body{{margin:0;background:#14213D;}}
p,h1,h2,h3{{margin:0}}
header.top{{position:sticky;top:0;z-index:5;display:flex;justify-content:space-between;align-items:center;gap:16px;padding:10px 16px;background:#14213D;color:#FBFAF6;font-family:'Noto Sans SC',Arial,sans-serif;font-size:15px;border-bottom:1px solid #2b3a5c}}
header.top b{{font-size:16px}} header.top span{{color:#9DB6F0}}
main{{max-width:1100px;margin:28px auto;padding:0 16px;}}
.slot{{position:relative;width:100%;aspect-ratio:16/9;overflow:hidden;margin:0 0 22px 0;border-radius:10px;box-shadow:0 6px 24px rgba(0,0,0,.35);}}
.slide{{position:absolute;left:0;top:0;width:1920px;height:1080px;transform-origin:0 0;}}
.slide section{{width:1920px;height:1080px;box-sizing:border-box;position:relative;overflow:hidden}}
footer{{color:#9DB6F0;font-family:Arial,sans-serif;font-size:14px;text-align:center;padding:18px 16px 28px}}
{css}
</style></head><body>
<header class="top"><div><b>The Care Axis in LLM Agents</b> · Zhou Ziheng</div><div style="display:flex;gap:14px;align-items:center"><span>Paper to be released</span><label style="color:#9DB6F0">Language <select id="lang" style="font-size:14px;padding:2px 6px;border-radius:6px;width:auto;max-width:200px">{OPTS}</select></label></div></header>
<main>
{''.join(secs)}
</main>
<footer>Zhou Ziheng · The Care Axis in LLM Agents · paper to be released</footer>
<script>
function fit(){{document.querySelectorAll('.slot').forEach(function(s){{var k=s.clientWidth/1920;s.firstElementChild.style.transform='scale('+k+')';}});}}
document.getElementById('lang').addEventListener('change',function(e){{var v=e.target.value;if(v)location.href=v;}});window.addEventListener('resize',fit);window.addEventListener('load',fit);fit();
</script>
</body></html>"""
os.makedirs(OUT, exist_ok=True)
open(os.path.join(OUT, OUTFILE), "w").write(page)
open(os.path.join(OUT, ".nojekyll"), "w").write("")
print("wrote", os.path.join(OUT, OUTFILE), len(page))
