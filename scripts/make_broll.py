"""B-roll page (/broll.html): the scene-by-scene shot list (keywords, orientation, duration), the source for each shot
(own footage · Canva Pro via info@pexabo.com · free stock · Wikimedia Commons + local Flux restyle · AI generation),
why, licensing watch-outs, status, and thumbnails of every B-roll already created.

  python3 scripts/make_broll.py      # perf/broll.json → broll.html (generated; build_composition.py runs it)
"""
import html, json, pathlib

root = pathlib.Path(__file__).resolve().parent.parent
D = json.load(open(root / "perf/broll.json")) if (root / "perf/broll.json").exists() else {"shots": []}
CFG = json.load(open(root / "perf/cost_config.json")) if (root / "perf/cost_config.json").exists() else {}
E = html.escape
SRC = {"canva": ("🎨 Canva Pro", "#7aa2ff"), "free": ("🆓 Free stock", "#0bb5a4"), "commons+flux": ("🖼️ Commons + Flux", "#f2c14e"),
       "own": ("📷 Own footage", "#0bb5a4"), "ai": ("🤖 AI (paid)", "#e5470e"), "reuse": ("♻️ Reuse", "#8fa3b0")}
ST = {"done": "✅ created", "pending-canva": "🔐 waiting for Canva sign-in", "needs-you": "🙋 needs you", "todo": "○ to fetch", "optional": "◌ optional"}
shots = D["shots"]
cnt = {k: sum(s["status"] == k for s in shots) for k in ST}

def thumbs(s):
    out = []
    for f in [x.strip() for x in s.get("file", "").split("·") if x.strip()]:
        p = root / f
        if f.endswith(".mp4"):
            out.append(f'<video src="{E(f)}" muted loop playsinline autoplay></video>')
        elif p.exists():
            out.append(f'<img src="{E(f)}" alt="">')
    return "".join(out)

def gcard(s):
    extra = ""
    if s.get("canva_design"):
        extra += f'<small>🎨 <a href="{E(s["canva_design"])}" target="_blank" rel="noopener" style="color:#7aa2ff">Open the editable design in Canva ↗</a> · media {E(s.get("canva_media", ""))}</small>'
    if s.get("placement"):
        extra += f'<small>📍 {E(s["placement"])}</small>'
    if s.get("file") and not s["file"].endswith(".mp4") and "·" not in s["file"]:
        extra += f'<small><a href="{E(s["file"])}" download style="color:var(--teal)">⬇️ Download PNG (1920×1080)</a></small>' if "canva" in s["file"] else ""
    return f'<div class="card g"><div class="gt">{thumbs(s)}</div><b>{E(s["scene"].upper())} · {E(s["shot"])}</b><small>{E(s["site"])}</small>{extra}<small class="w">⚖️ {E(s["watch"])}</small></div>'
canva_done = [s for s in shots if s["status"] == "done" and s["source"] == "canva"]
gallery = "".join(gcard(s) for s in shots if s["status"] == "done" and s["source"] != "canva")
canva_gallery = "".join(gcard(s) for s in canva_done)
W = D.get("why_hybrid")
why = ""
if W:
    li = lambda xs: "".join(f'<li><span class="e">{E(e)}</span><div><b>{E(t)}</b><small>{E(d)}</small></div></li>' for e, t, d in xs)
    why = (f'<div class="card why"><h2>🤝 {E(W["title"])}</h2><div class="wcols">'
           f'<div><h3>💳 Why buy Canva</h3><ul class="wl">{li(W["why_canva"])}</ul></div>'
           f'<div><h3>🔀 Why hybrid, not Canva-only</h3><ul class="wl">{li(W["why_hybrid"])}</ul></div></div>'
           f'<div class="verdict">📏 <b>The rule:</b> {E(W["rule"])}</div></div>')
T = D.get("canva_trial")
trial = ""
if T:
    trial = (f'<div class="card trial"><h2>💳 Canva trial: would this make Canva worth buying?</h2>'
             f'<p class="lead">{E(T["date"])} · {E(T["account"])} · {len(canva_done)} assets created</p><table class="tr">'
             + "".join(f'<tr><td class="ic">{E(a)}</td><td><b>{E(b)}</b><small>{E(d)}</small></td></tr>' for a, b, d in T["results"])
             + f'</table><p style="margin-top:12px;font-size:14px"><b>🆚 vs the free path:</b> {E(T["vs_free"])}</p>'
             f'<div class="verdict">🏁 <b>Verdict:</b> {E(T["verdict"])}</div><p class="lead" style="margin-top:10px">➡️ {E(T["next"])}</p></div>')
rows = "".join(f'<tr><td class="mono">{E(s["scene"].upper())}</td><td><b>{E(s["shot"])}</b><small>🔎 {E(s["keywords"])}</small></td>'
               f'<td class="mono">{E(s["orient"])}<br>{E(s["dur"])}</td>'
               f'<td><span class="src" style="border-color:{SRC.get(s["source"], ("", "#8fa3b0"))[1]};color:{SRC.get(s["source"], ("", "#8fa3b0"))[1]}">{SRC.get(s["source"], (s["source"],))[0]}</span><small>{E(s["site"])}</small><small>💡 {E(s["why"])}</small></td>'
               f'<td><small class="w">⚖️ {E(s["watch"])}</small></td><td class="st">{ST.get(s["status"], s["status"])}</td></tr>' for s in shots)
page = f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>🎞️ B-roll · {E(CFG.get("title", root.name))}</title>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@500;600&family=Outfit:wght@700;800&display=swap" rel="stylesheet">
<style>
:root{{--bg:#070b14;--panel:#0e1626;--line:rgba(255,255,255,.1);--ink:#eaf2f5;--muted:#8fa3b0;--teal:#0bb5a4;--orange:#e5470e;--border:rgba(11,181,164,.25)}}
*{{box-sizing:border-box;margin:0;padding:0}}
body{{background:var(--bg);color:var(--ink);font-family:Inter,system-ui,sans-serif;line-height:1.45}}
header{{display:flex;justify-content:space-between;align-items:center;gap:12px;padding:10px 20px;background:rgba(14,22,38,.92);border-bottom:1px solid var(--border);flex-wrap:wrap}}
.brand{{font:800 16px Outfit,sans-serif}} .links{{display:flex;gap:8px;flex-wrap:wrap}}
.links a{{color:var(--ink);text-decoration:none;font:500 12px 'JetBrains Mono',monospace;padding:6px 12px;border-radius:8px;border:1px solid rgba(255,255,255,.12);background:rgba(255,255,255,.04)}} .links a.on{{border-color:var(--teal)}}
main{{max-width:1180px;margin:0 auto;padding:24px 20px 60px;display:flex;flex-direction:column;gap:20px}}
h1{{font:800 30px Outfit,sans-serif}} h2{{font:700 18px Outfit,sans-serif;margin-bottom:10px}} .lead{{color:var(--muted);font-size:15px}}
.card{{background:var(--panel);border:1px solid var(--line);border-radius:14px;padding:18px 20px}}
.tiles{{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:12px}} .tile .k{{font:600 11px 'JetBrains Mono',monospace;color:var(--muted)}} .tile .v{{font:800 30px Outfit,sans-serif}}
ol.pr{{margin-left:20px;font-size:14px}} ol.pr li{{margin:4px 0}}
.gal{{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:14px}}
.g .gt{{display:flex;gap:6px;margin-bottom:10px}} .g img,.g video{{width:100%;min-width:0;aspect-ratio:4/3;object-fit:cover;border-radius:10px;flex:1}}
.g b{{font-size:14px;display:block}} small{{display:block;color:var(--muted);font-size:12px;margin-top:3px}} small.w{{color:#c9b37a}}
table{{width:100%;border-collapse:collapse;font-size:13px}} th,td{{text-align:left;padding:9px 8px;border-bottom:1px solid var(--line);vertical-align:top}}
th{{font:600 11px 'JetBrains Mono',monospace;color:var(--muted)}} td.mono{{font:600 12px 'JetBrains Mono',monospace;color:var(--muted);white-space:nowrap}} td.st{{white-space:nowrap;font-size:12px}}
.src{{font:700 11px 'JetBrains Mono',monospace;border:1px solid;border-radius:999px;padding:2px 8px;white-space:nowrap}}
.warn{{border-color:#7aa2ff}} .why{{border:2px solid var(--teal)}} .wcols{{display:grid;grid-template-columns:1fr 1fr;gap:20px}} .why h3{{font:700 16px Outfit,sans-serif;margin-bottom:8px}} ul.wl{{list-style:none;display:flex;flex-direction:column;gap:10px}} ul.wl li{{display:flex;gap:10px;background:#121c30;border:1px solid var(--line);border-radius:10px;padding:10px 12px}} ul.wl .e{{font-size:22px}} ul.wl b{{font-size:14px}} @media (max-width:800px){{.wcols{{grid-template-columns:1fr}}}} .trial{{border:2px solid #7aa2ff;background:rgba(122,162,255,.05)}} .canva{{border-color:#7aa2ff}}
table.tr td{{border-bottom:1px solid var(--line)}} td.ic{{width:34px;font-size:18px}} .verdict{{margin-top:12px;padding:12px 14px;border-radius:10px;background:rgba(11,181,164,.1);border:1px solid var(--teal);font-size:15px}}
</style></head><body>
<header><div class="brand">🎞️ B-roll · {E(CFG.get("title", root.name))}</div>
<div class="links"><a href="review.html">📝 Review</a><a href="player.html">▶️ Player</a><a href="script.html">🎙️ Script</a><a href="ai-studio-feedback.html">🎬 AI Studio</a><a class="on" href="broll.html">🎞️ B-roll</a><a href="prerequisites.html">✅ Prereqs</a><a href="pipeline.html">🛤️ Pipeline</a><a href="claims.html">🔎 Claims</a><a href="sanity.html">🩺 Sanity</a><a href="cost.html">💸 Cost</a></div></header>
<main>
<div><h1>🎞️ B-roll: shot list, sources and what's created</h1>
<p class="lead">Cost-first sourcing: your own footage, then Canva Pro (info@pexabo.com), then free no-watermark stock, then CC photos restyled with local Flux. AI video only for bespoke shots nothing else covers.</p></div>
<div class="tiles">
 <div class="card tile"><div class="k">SHOTS</div><div class="v">{len(shots)}</div></div>
 <div class="card tile"><div class="k">✅ CREATED</div><div class="v">{cnt["done"]}</div></div>
 <div class="card tile"><div class="k">🎨 FROM CANVA</div><div class="v">{len(canva_done)}</div></div>
 <div class="card tile"><div class="k">○ TO FETCH</div><div class="v">{cnt["todo"]}</div></div>
 <div class="card tile"><div class="k">🙋 NEEDS YOU</div><div class="v">{cnt["needs-you"]}</div></div>
</div>
{why}
{trial}
{('<div class="card canva"><h2>🎨 Created with Canva (' + str(len(canva_done)) + ')</h2><div class="gal">' + canva_gallery + '</div></div>') if canva_done else ''}
{'<div class="card warn"><h2>🔐 Canva shots are waiting for sign-in</h2><p class="lead">Run <b>/mcp</b> → <b>claude.ai Canva</b> → sign in with info@pexabo.com (see ✅ Prereqs).</p></div>' if cnt["pending-canva"] else ''}
<div class="card"><h2>🧭 Sourcing order</h2><ol class="pr">{"".join(f"<li>{E(p)}</li>" for p in D.get("principles", []))}</ol></div>
<div class="card"><h2>✅ Other B-roll created ({cnt["done"] - len(canva_done)})</h2><div class="gal">{gallery or '<p class="lead">Nothing yet.</p>'}</div></div>
<div class="card"><h2>🎬 Scene-by-scene shot list</h2><table><thead><tr><th>SCENE</th><th>SHOT · KEYWORDS</th><th>FORMAT</th><th>SOURCE · WHY</th><th>LICENSING / WORKFLOW</th><th>STATUS</th></tr></thead><tbody>{rows}</tbody></table></div>
<p class="lead" style="font-size:12px">Generated by scripts/make_broll.py from perf/broll.json. Credits for CC images go in the YouTube description (see SPEC.md §5).</p>
</main></body></html>"""
(root / "broll.html").write_text(page)
print(f"broll.html · {len(shots)} shots · {cnt}")
