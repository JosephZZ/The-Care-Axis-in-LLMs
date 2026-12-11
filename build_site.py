"""Project page in a web (not slide) style: hero + nav + one section per slide.
Each section: small label (the slide's question), H2 (the slide's conclusion), the slide's evidence as a figure, the slide footer as caption.
Usage: python build_site.py DECK_DIR LANG OUTFILE   (DECK_DIR has deck.css + slides/ or project/deck.css + project/slides/)"""
import os, re, sys, html, asyncio
DECK, LANG, OUTFILE = sys.argv[1], sys.argv[2], sys.argv[3]
ROOT = os.path.dirname(os.path.abspath(__file__)); DOCS = os.path.join(ROOT, "docs"); IMG = os.path.join(DOCS, "img", LANG)
os.makedirs(IMG, exist_ok=True)
css_path = os.path.join(DECK, "deck.css") if os.path.exists(os.path.join(DECK, "deck.css")) else os.path.join(DECK, "project", "deck.css")
SL = os.path.join(DECK, "slides") if os.path.isdir(os.path.join(DECK, "slides")) else os.path.join(DECK, "project", "slides")
DECKCSS = open(css_path).read()
ORDER = ["chain", "example", "whom", "vary", "price", "saydo", "equation", "dirmethod", "terms", "causal", "recog", "gate", "binding", "route", "route4", "gain", "learn", "intervene"]
NAV = {"en": [("overview", "Overview", "chain"), ("task", "Task", "example"), ("regularity", "Regularity", "equation"), ("representation", "Representation", "dirmethod"),
              ("mechanism", "Mechanism", "recog"), ("learning", "Learning", "learn"), ("interventions", "Interventions", "intervene"), ("findings", "Key findings", None)],
       "zh": [("overview", "总览", "chain"), ("task", "任务", "example"), ("regularity", "规律", "equation"), ("representation", "表征", "dirmethod"),
              ("mechanism", "机制", "recog"), ("learning", "学习", "learn"), ("interventions", "干预", "intervene"), ("findings", "结论", None)]}
T = {"en": dict(badge="Paper to be released", findings="Key findings", btn1="Paper (coming soon)", btn2="Code (coming soon)", lang="Language"),
     "zh": dict(badge="论文即将发布", findings="结论", btn1="论文（即将发布）", btn2="代码（即将发布）", lang="Language")}[LANG]
def text(s): return html.unescape(re.sub(r"<[^>]+>", "", s)).strip()
def get(cls_or_tag, h):
    m = re.search(cls_or_tag, h, re.S); return text(m.group(1)) if m else ""

async def shoot():
    from playwright.async_api import async_playwright
    out = {}
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--headless", "--no-sandbox"])
        pg = await b.new_page(viewport={"width": 1920, "height": 1080}, device_scale_factor=1.5)
        for sid in ORDER:
            h = open(os.path.join(SL, sid + ".html")).read(); h = re.sub(r"<aside>[\s\S]*?</aside>", "", h)
            out[sid] = h
            doc = (f"<html><head><link rel='stylesheet' href='https://fonts.googleapis.com/css2?family=Noto+Sans+SC:wght@400;500;700&display=swap'>"
                   f"<style>p,h1,h2,h3{{margin:0}} body{{margin:0;background:#fff;font-family:'Noto Sans SC',Arial,sans-serif}} "
                   f"section{{width:1920px;height:1080px;box-sizing:border-box;position:relative;overflow:hidden}} {DECKCSS} "
                   f"section{{background:#fff !important;padding-top:40px !important}} section>.q, section>h2, section>.foot{{display:none !important}}</style></head><body>{h}</body></html>")
            await pg.set_content(doc); await pg.wait_for_timeout(900)
            box = await pg.evaluate("""() => {const s=document.querySelector('section'); let t=1e9,l=1e9,r=0,btm=0;
              for (const c of s.children){const st=getComputedStyle(c); if(st.display==='none'||c.tagName==='ASIDE') continue; const q=c.getBoundingClientRect(); if(q.width===0) continue;
                t=Math.min(t,q.top); l=Math.min(l,q.left); r=Math.max(r,q.right); btm=Math.max(btm,q.bottom);} return {x:l,y:t,w:r-l,h:btm-t};}""")
            pad = 16
            await pg.screenshot(path=os.path.join(IMG, sid + ".png"), clip={"x": max(0, box["x"] - pad), "y": max(0, box["y"] - pad), "width": min(1920, box["w"] + 2 * pad), "height": min(1080, box["h"] + 2 * pad)})
        await b.close()
    return out
H = asyncio.run(shoot())
cover = open(os.path.join(SL, "cover.html")).read(); close = open(os.path.join(SL, "close.html")).read()
title = "Notice, Weigh, Act: How LLM Agents Decide Whose Harm Counts"; kicker = get(r'<p class="q">(.*?)</p>', cover); lead = get(r'<p class="lead"[^>]*>(.*?)</p>', cover)
anchors = {v[2]: v[0] for v in NAV[LANG] if v[2]}
secs = []
for i, sid in enumerate(ORDER):
    h = H[sid]; q = get(r'<p class="q"[^>]*>(.*?)</p>', h); h2 = get(r"<h2[^>]*>(.*?)</h2>", h); foot = get(r'<p class="foot"[^>]*>(.*?)</p>', h)
    aid = anchors.get(sid, sid); alt = " alt" if i % 2 else ""
    secs.append(f'<section class="sec{alt}" id="{aid}"><div class="inner"><p class="label">{html.escape(q)}</p><h2>{html.escape(h2)}</h2>'
                f'<figure><img src="img/{LANG}/{sid}.png" alt="{html.escape(h2)}" loading="lazy"></figure>'
                + (f'<p class="cap">{html.escape(foot)}</p>' if foot else "") + '</div></section>')
items = re.findall(r'<p class="lead"[^>]*><b[^>]*>(.*?)</b>(.*?)</p>', close, re.S)
findings = "".join(f"<li><b>{text(k)}</b> {text(v)}</li>" for k, v in items)
other = ("zh.html", "中文") if LANG == "en" else ("index.html", "English")
nav = "".join(f'<a href="#{a}">{n}</a>' for a, n, _ in NAV[LANG])
page = f"""<!doctype html><html lang="{LANG}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title><meta name="description" content="{html.escape(lead)}">
<link href="https://fonts.googleapis.com/css2?family=Noto+Sans:wght@400;500;600;700&family=Noto+Serif:wght@400;600&family=Noto+Sans+SC:wght@400;500;700&family=Noto+Serif+SC:wght@600&display=swap" rel="stylesheet">
<style>
:root{{--bg:#fff;--alt:#f7f8fa;--text:#1a1a2e;--sec:#555;--accent:#2B59C3;--border:#e5e7eb;--max:960px;--r:8px}}
*{{box-sizing:border-box}} html{{scroll-behavior:smooth}}
body{{margin:0;font-family:'Noto Sans','Noto Sans SC',-apple-system,'Segoe UI',Roboto,sans-serif;color:var(--text);background:var(--bg);line-height:1.7;font-size:16px;-webkit-font-smoothing:antialiased}}
nav{{position:sticky;top:0;z-index:10;background:rgba(255,255,255,.93);backdrop-filter:blur(10px);border-bottom:1px solid var(--border)}}
nav .in{{max-width:var(--max);margin:0 auto;padding:0 24px;height:52px;display:flex;align-items:center;gap:16px;overflow-x:auto}}
nav .brand{{font-weight:700;color:var(--accent);text-decoration:none;white-space:nowrap}} nav a{{font-size:.85rem;font-weight:500;color:var(--sec);text-decoration:none;white-space:nowrap}} nav a:hover{{color:var(--accent)}}
nav .lang{{margin-left:auto;font-size:.82rem;color:var(--sec);white-space:nowrap}} nav .lang a{{border:1px solid var(--border);border-radius:6px;padding:3px 10px;margin-left:6px}}
.hero{{max-width:var(--max);margin:0 auto;padding:56px 24px 40px;text-align:center}}
.badge{{display:inline-block;background:#e8eefc;color:#1e3a8a;font-size:.78rem;font-weight:600;padding:4px 14px;border-radius:20px;margin-bottom:18px;letter-spacing:.03em;text-transform:uppercase}}
.hero .kicker{{color:var(--accent);font-weight:600;font-size:.95rem;margin:0 0 6px}}
.hero h1{{font-family:'Noto Serif','Noto Serif SC',Georgia,serif;font-size:2.5rem;font-weight:600;line-height:1.2;margin:0 0 14px;letter-spacing:-.02em}}
.hero .authors{{font-size:1rem;color:var(--text);margin:0 0 22px}}
.hero .lead{{font-size:1.1rem;color:var(--sec);max-width:740px;margin:0 auto 26px;line-height:1.65}}
.btns{{display:flex;justify-content:center;gap:12px;flex-wrap:wrap}} .btn{{display:inline-block;padding:9px 20px;border-radius:6px;font-size:.88rem;font-weight:500;border:1px solid var(--border);color:var(--sec);background:#fff}}
.sec{{padding:48px 0}} .sec.alt{{background:var(--alt)}} .inner{{max-width:var(--max);margin:0 auto;padding:0 24px}}
.label{{color:var(--accent);font-weight:600;font-size:.9rem;margin:0 0 6px}}
.sec h2{{font-family:'Noto Serif','Noto Serif SC',Georgia,serif;font-size:1.55rem;font-weight:600;line-height:1.35;margin:0 0 22px;letter-spacing:-.01em}}
figure{{margin:0}} figure img{{width:100%;display:block;border-radius:var(--r);box-shadow:0 4px 14px rgba(0,0,0,.1);background:#fff}}
.cap{{margin:12px auto 0;font-size:.86rem;color:var(--sec);line-height:1.55}}
.findings ul{{padding-left:20px;margin:0}} .findings li{{margin:0 0 12px;color:var(--sec)}} .findings li b{{color:var(--text)}}
footer{{border-top:1px solid var(--border);text-align:center;color:var(--sec);font-size:.85rem;padding:24px}}
@media (max-width:640px){{.hero h1{{font-size:1.8rem}} .sec h2{{font-size:1.25rem}}}}
</style></head><body>
<nav><div class="in"><a class="brand" href="#top">The Care Axis</a>{nav}<span class="lang">{T['lang']}<a href="{other[0]}">{other[1]}</a></span></div></nav>
<header class="hero" id="top"><span class="badge">{T['badge']}</span><p class="kicker">{html.escape(kicker)}</p><h1>Notice, Weigh, Act<br><span style="font-size:.62em;font-weight:400;color:#333">How LLM Agents Decide Whose Harm Counts</span></h1>{'<p class="kicker" style="color:#555;font-weight:400">注意、权衡、行动：LLM 智能体如何决定谁的伤害算数</p>' if LANG == "zh" else ""}
<p class="authors">Zhou Ziheng · Ying Nian Wu · Demetri Terzopoulos<br><span style="color:#888;font-size:.9em">University of California, Los Angeles</span></p><p class="lead">{html.escape(lead)}</p>
<div class="btns"><span class="btn">{T['btn1']}</span><span class="btn">{T['btn2']}</span></div></header>
{''.join(secs)}
<section class="sec{' alt' if len(ORDER) % 2 else ''} findings" id="findings"><div class="inner"><h2>{T['findings']}</h2><ul>{findings}</ul></div></section>
<footer>Zhou Ziheng, Ying Nian Wu, Demetri Terzopoulos · {html.escape(title)} · {T['badge']}</footer>
</body></html>"""
open(os.path.join(DOCS, OUTFILE), "w").write(page); open(os.path.join(DOCS, ".nojekyll"), "w").write("")
print("wrote", OUTFILE, len(page))
