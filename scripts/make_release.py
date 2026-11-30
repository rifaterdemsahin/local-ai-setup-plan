"""Release checklist (/release.html): where the video is right now on the way to public, and everything the creator
still has to check, with ticks kept in the browser (localStorage).

  python3 scripts/make_release.py   # perf/release.json → release.html
"""
import html, json, pathlib

root = pathlib.Path(__file__).resolve().parent.parent
E = html.escape
D = json.load(open(root / "perf/release.json"))
CFG = json.load(open(root / "perf/cost_config.json")) if (root / "perf/cost_config.json").exists() else {}
V = D["video"]
ids = [s["id"] for s in D["steps"]]
here = ids.index(D["you_are_here"])
track = "".join(f'<div class="stp {"done" if i < here else ("now" if i == here else "")}"><div class="dot">{"✓" if i < here else s["emoji"]}</div><div class="sl">{E(s["label"])}</div></div>'
                for i, s in enumerate(D["steps"]))

def item(it, who):
    lnk = f' <a href="{E(it["link"])}" target="_blank">open ↗</a>' if it.get("link") else ""
    tag = '<span class="must">MUST</span>' if it.get("must") else ""
    if who == "agent" or it.get("done"):
        return f'<li class="it fixed"><span class="bx on">✓</span><span class="tx">{E(it["text"])}{lnk}</span>{tag}</li>'
    return f'<li class="it"><label><input type="checkbox" data-k="{E(it["key"])}"><span class="tx">{E(it["text"])}{lnk}</span></label>{tag}</li>'

groups = "".join(f'<section class="card"><h2>{E(g["title"])}</h2><ul>{"".join(item(it, g["who"]) for it in g["items"])}</ul></section>' for g in D["groups"])
todo = [it for g in D["groups"] if g["who"] == "you" for it in g["items"] if not it.get("done")]

page = f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>🚀 Release checklist · {E(CFG.get("title", V["title"]))}</title>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@500;600&family=Outfit:wght@700;800&display=swap" rel="stylesheet">
<style>
:root{{--bg:#070b14;--panel:#0e1626;--panel2:#121c30;--line:rgba(255,255,255,.1);--ink:#eaf2f5;--muted:#8fa3b0;--teal:#0bb5a4;--orange:#e5470e;--amber:#f2c14e;--border:rgba(11,181,164,.25)}}
*{{box-sizing:border-box;margin:0;padding:0}} [hidden]{{display:none!important}}
body{{background:var(--bg);color:var(--ink);font:400 17px/1.6 Inter,system-ui,sans-serif}}
header{{display:flex;justify-content:space-between;align-items:center;gap:12px;padding:10px 20px;background:rgba(14,22,38,.95);border-bottom:1px solid var(--border);flex-wrap:wrap;position:sticky;top:0;z-index:5}}
.brand{{font:800 16px Outfit,sans-serif}}
.links{{display:flex;gap:6px;flex-wrap:wrap}}
.links a{{color:var(--ink);text-decoration:none;font:500 12px 'JetBrains Mono',monospace;padding:6px 10px;border-radius:8px;border:1px solid rgba(255,255,255,.12);background:rgba(255,255,255,.04)}}
.links a.on{{border-color:var(--teal);background:rgba(11,181,164,.12)}}
main{{max-width:920px;margin:0 auto;padding:28px 20px 70px;display:flex;flex-direction:column;gap:18px}}
h1{{font:800 32px Outfit,sans-serif}} h2{{font:700 21px Outfit,sans-serif;margin-bottom:10px}}
.lead{{color:var(--muted)}}
.hero{{background:linear-gradient(135deg,rgba(11,181,164,.18),rgba(14,22,38,.9));border:2px solid var(--teal);border-radius:16px;padding:20px 24px}}
.hero .big{{font:800 30px Outfit,sans-serif;color:var(--teal)}} .hero p{{margin-top:6px}}
.hero a{{color:var(--teal)}}
.track{{display:grid;grid-template-columns:repeat({len(ids)},1fr);gap:6px;margin-top:6px}}
.stp{{text-align:center}} .stp .dot{{width:44px;height:44px;margin:0 auto;border-radius:50%;display:grid;place-items:center;border:2px solid var(--line);background:var(--panel);font-size:20px}}
.stp.done .dot{{background:var(--teal);color:#070b14;border-color:var(--teal);font-weight:800}}
.stp.now .dot{{border:3px solid var(--amber);box-shadow:0 0 0 6px rgba(242,193,78,.18)}}
.stp .sl{{font:600 12px Inter,sans-serif;margin-top:6px;color:var(--muted)}} .stp.now .sl{{color:var(--amber)}} .stp.done .sl{{color:var(--ink)}}
.here{{font:700 13px 'JetBrains Mono',monospace;color:var(--amber)}}
.card{{background:var(--panel);border:1px solid var(--line);border-radius:14px;padding:18px 22px}}
ul{{list-style:none;display:flex;flex-direction:column;gap:8px}}
.it{{display:flex;align-items:flex-start;gap:10px;background:var(--panel2);border:1px solid var(--line);border-radius:10px;padding:10px 14px}}
.it label{{display:flex;gap:12px;align-items:flex-start;cursor:pointer;flex:1}}
.it input{{width:22px;height:22px;margin-top:3px;accent-color:#0bb5a4;flex:none}}
.it.ticked .tx{{color:var(--muted);text-decoration:line-through}}
.bx{{width:22px;height:22px;border-radius:6px;display:grid;place-items:center;flex:none;margin-top:3px;background:var(--teal);color:#070b14;font-weight:800;font-size:14px}}
.it.fixed .tx{{color:#cfdbe0}}
.it a{{color:var(--teal);font-size:14px;white-space:nowrap}}
.must{{margin-left:auto;font:700 11px 'JetBrains Mono',monospace;color:var(--orange);border:1px solid var(--orange);border-radius:999px;padding:2px 8px;flex:none;margin-top:3px}}
.count{{font:700 14px 'JetBrains Mono',monospace;color:var(--teal)}}
.note{{font-size:12px;color:var(--muted)}}
@media (max-width:700px){{.track{{grid-template-columns:repeat(4,1fr)}}}}
</style></head><body>
<header><div class="brand">🚀 Release checklist</div><div class="links"></div></header>
<main>
<div><h1>🚀 Release checklist</h1><p class="lead">{E(V["title"])} · {E(V["version"])} · {E(V["runtime"])}</p></div>
<div class="hero"><div class="here">📍 YOU ARE HERE</div>
 <div class="big">📅 Scheduled · goes public {E(V["publish_at_uk"])}</div>
 <p>Private until then. Slot rule: {E(V["slot_rule"])}. <a href="{E(V["studio"])}" target="_blank">Open in Studio ↗</a> · <a href="{E(V["watch"])}" target="_blank">Watch (private) ↗</a></p>
 <p class="count" id="cnt"></p>
 <div class="track">{track}</div></div>
{groups}
<p class="note">Your ticks are saved in this browser only. Generated by scripts/make_release.py from perf/release.json.</p>
</main>
<script>
const KEY = "release-{E(V["id"])}";
const st = JSON.parse(localStorage.getItem(KEY) || "{{}}");
const boxes = [...document.querySelectorAll("input[data-k]")];
const must = boxes.filter(b => b.closest(".it").querySelector(".must"));
function paint() {{
  boxes.forEach(b => b.closest(".it").classList.toggle("ticked", b.checked));
  const left = must.filter(b => !b.checked).length;
  document.getElementById("cnt").textContent = left ? `🙋 ${{left}} MUST item(s) left for you · ${{boxes.filter(b => !b.checked).length}} in total` : "✅ All MUST items done";
}}
boxes.forEach(b => {{ b.checked = !!st[b.dataset.k]; b.onchange = () => {{ st[b.dataset.k] = b.checked; localStorage.setItem(KEY, JSON.stringify(st)); paint(); }}; }});
paint();
</script></body></html>"""
(root / "release.html").write_text(page)
print(f"release.html · now: {D['you_are_here']} · {len(todo)} items for the creator")
