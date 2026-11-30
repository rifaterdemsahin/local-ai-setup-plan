"""AI Studio feedback page (/ai-studio-feedback.html): YouTube Studio "Ask Studio" review of the script, title ideas and
channel fit, reformatted with emojis, mapped to scenes, with the agent's take and a status per note.

  python3 scripts/make_studio_feedback.py   # perf/ai_studio_feedback.json → ai-studio-feedback.html (generated)
"""
import html, json, pathlib

root = pathlib.Path(__file__).resolve().parent.parent
src = root / "perf/ai_studio_feedback.json"
D = json.load(open(src)) if src.exists() else {}
CFG = json.load(open(root / "perf/cost_config.json")) if (root / "perf/cost_config.json").exists() else {}
TITLE = CFG.get("title", root.name)
E = html.escape
ST = {"proposed": ("📝 PROPOSED", "#f2c14e"), "decide": ("🤔 YOUR CALL", "#e5470e"), "needs-you": ("🙋 NEEDS YOU", "#7aa2ff"),
      "applied": ("✅ APPLIED", "#0bb5a4"), "keep": ("👍 KEEP", "#0bb5a4"), "rejected": ("🚫 NOT DOING", "#8fa3b0")}
notes = D.get("notes", [])
cnt = {k: sum(n.get("status") == k for n in notes) for k in ST}

def badge(s):
    t, c = ST.get(s, (s.upper(), "#8fa3b0"))
    return f'<span class="st" style="border-color:{c};color:{c}">{t}</span>'

cards = "".join(f"""<div class="card note">
  <div class="nh"><span class="em">{n["emoji"]}</span><h3>{E(n["area"])}</h3><span class="sc">🎬 {E(n["scenes"])}</span>{badge(n.get("status", ""))}</div>
  <p class="find">🔍 {E(n["finding"])}</p>
  <div class="row"><div class="box act"><b>✅ Action</b><p>{E(n["action"])}</p></div><div class="box why"><b>💡 Why</b><p>{E(n["why"])}</p></div></div>
  <div class="take"><b>🛠️ Our take</b> {E(n.get("take", ""))}</div>
</div>""" for n in notes)
T = D.get("titles", {})
li = lambda xs: "".join(f'<li><span>{E(x)}</span><button class="cp" data-t="{E(x)}">📋</button></li>' for x in xs)
F = D.get("fit", {})
themes = "".join(f'<div class="card th"><div class="em">{t["emoji"]}</div><h3>{E(t["title"])}</h3><p>{E(t["detail"])}</p></div>' for t in F.get("themes", []))

page = f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>🎬 AI Studio Feedback · {E(TITLE)}</title>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@500;600&family=Outfit:wght@700;800&display=swap" rel="stylesheet">
<style>
:root{{--bg:#070b14;--panel:#0e1626;--panel2:#121c30;--line:rgba(255,255,255,.1);--ink:#eaf2f5;--muted:#8fa3b0;--teal:#0bb5a4;--orange:#e5470e;--amber:#f2c14e;--border:rgba(11,181,164,.25)}}
*{{box-sizing:border-box;margin:0;padding:0}}
body{{background:var(--bg);color:var(--ink);font-family:Inter,system-ui,sans-serif;line-height:1.5}}
header{{display:flex;justify-content:space-between;align-items:center;gap:12px;padding:10px 20px;background:rgba(14,22,38,.92);border-bottom:1px solid var(--border);flex-wrap:wrap;position:sticky;top:0;z-index:5}}
.brand{{font:800 16px Outfit,sans-serif}}
.links{{display:flex;gap:8px;flex-wrap:wrap}}
.links a{{color:var(--ink);text-decoration:none;font:500 12px 'JetBrains Mono',monospace;padding:6px 12px;border-radius:8px;border:1px solid rgba(255,255,255,.12);background:rgba(255,255,255,.04)}}
.links a.on{{border-color:var(--teal);background:rgba(11,181,164,.12)}}
main{{max-width:1080px;margin:0 auto;padding:24px 20px 60px;display:flex;flex-direction:column;gap:20px}}
h1{{font:800 30px Outfit,sans-serif}} h2{{font:700 20px Outfit,sans-serif;margin-bottom:12px}} h3{{font:700 17px Outfit,sans-serif}}
.lead{{color:var(--muted);font-size:15px}}
.card{{background:var(--panel);border:1px solid var(--line);border-radius:14px;padding:18px 20px}}
.tiles{{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:12px}}
.tile .k{{font:600 11px 'JetBrains Mono',monospace;color:var(--muted);letter-spacing:.08em}} .tile .v{{font:800 30px Outfit,sans-serif;margin-top:4px}}
.ov{{border-left:4px solid var(--teal)}}
.note{{display:flex;flex-direction:column;gap:12px}}
.nh{{display:flex;align-items:center;gap:10px;flex-wrap:wrap}} .nh .em{{font-size:26px}}
.sc{{font:600 12px 'JetBrains Mono',monospace;color:var(--muted)}}
.st{{margin-left:auto;font:700 11px 'JetBrains Mono',monospace;border:1px solid;border-radius:999px;padding:3px 10px}}
.find{{font-size:15px}}
.row{{display:grid;grid-template-columns:1fr 1fr;gap:12px}}
.box{{background:var(--panel2);border:1px solid var(--line);border-radius:10px;padding:10px 14px}} .box b{{font:700 13px Outfit,sans-serif}} .box p{{font-size:14px;margin-top:4px}}
.box.act{{border-left:4px solid var(--teal)}} .box.why{{border-left:4px solid var(--amber)}}
.take{{font-size:14px;color:var(--muted);background:rgba(11,181,164,.06);border:1px dashed var(--border);border-radius:10px;padding:10px 14px}} .take b{{color:var(--teal)}}
.tcols{{display:grid;grid-template-columns:1fr 1fr;gap:16px}}
ul.tl{{list-style:none;display:flex;flex-direction:column;gap:8px;margin-top:8px}}
ul.tl li{{display:flex;justify-content:space-between;align-items:center;gap:8px;background:var(--panel2);border:1px solid var(--line);border-radius:10px;padding:10px 12px;font-weight:600}}
.cp{{background:none;border:1px solid var(--line);border-radius:6px;color:var(--ink);cursor:pointer;padding:3px 8px}} .cp:hover{{border-color:var(--teal)}}
.hero{{font:800 22px Outfit,sans-serif;color:var(--teal)}}
.ths{{display:grid;grid-template-columns:repeat(auto-fit,minmax(280px,1fr));gap:12px}} .th .em{{font-size:30px}} .th p{{font-size:14px;color:var(--muted);margin-top:6px}}
.warn{{border-color:var(--orange)}} .q{{border-color:var(--amber)}}
.note2{{font-size:12px;color:var(--muted)}}
.toast{{position:fixed;bottom:20px;left:50%;transform:translateX(-50%);background:var(--teal);color:#070b14;padding:8px 14px;border-radius:8px;font:600 13px 'JetBrains Mono',monospace;opacity:0;transition:opacity .2s}} .toast.show{{opacity:1}}
@media (max-width:760px){{.row,.tcols{{grid-template-columns:1fr}}}}
</style></head><body>
<header><div class="brand">🎬 AI Studio Feedback · {E(TITLE)}</div>
<div class="links"><a href="review.html">📝 Review</a><a href="player.html">▶️ Player</a><a href="script.html">🎙️ Script</a><a class="on" href="ai-studio-feedback.html">🎬 AI Studio</a><a href="broll.html">🎞️ B-roll</a><a href="prerequisites.html">✅ Prereqs</a><a href="pipeline.html">🛤️ Pipeline</a><a href="claims.html">🔎 Claims</a><a href="sanity.html">🩺 Sanity</a><a href="cost.html">💸 Cost</a></div></header>
<main>
<div><h1>🎬 AI Studio feedback</h1>
<p class="lead">🤖 {E(D.get("source", ""))} · 📄 reviewed {E(D.get("reviewed_version", ""))} · 📅 {E(D.get("received", ""))}</p></div>
<div class="tiles">
 <div class="card tile"><div class="k">NOTES</div><div class="v">{len(notes)}</div></div>
 <div class="card tile"><div class="k">📝 PROPOSED</div><div class="v">{cnt["proposed"]}</div></div>
 <div class="card tile"><div class="k">🤔 YOUR CALL</div><div class="v">{cnt["decide"]}</div></div>
 <div class="card tile"><div class="k">🙋 NEEDS YOU</div><div class="v">{cnt["needs-you"]}</div></div>
 <div class="card tile"><div class="k">✅ APPLIED</div><div class="v">{cnt["applied"]}</div></div>
</div>
<div class="card ov"><h2>🧾 Overview</h2><p>{E(D.get("overview", ""))}</p></div>
<h2>📝 Script feedback</h2>
{cards}
<div class="card"><h2>🏷️ Title suggestions</h2><p class="lead">✍️ {E(T.get("note", ""))}</p>
 <div class="tcols"><div><h3>🎯 Matches your style</h3><ul class="tl">{li(T.get("matches_style", []))}</ul></div>
 <div><h3>🔥 Most engaging</h3><ul class="tl">{li(T.get("most_engaging", []))}</ul></div></div>
 <h3 style="margin-top:16px">🧠 Architecture-first angle</h3><ul class="tl">{li([T["architecture_first"]] if T.get("architecture_first") else [])}</ul>
 <div class="take" style="margin-top:14px"><b>🛠️ Our take</b> {E(T.get("take", ""))}</div></div>
<div class="card"><h2>📺 Does it fit the channel?</h2><p class="hero">{E(F.get("verdict", ""))}</p></div>
<div class="ths">{themes}</div>
<div class="card warn"><h3>{E(F.get("risk", ""))}</h3><p style="margin-top:8px">🔧 {E(F.get("fix", ""))}</p>
 <div class="take" style="margin-top:12px"><b>🛠️ Our take</b> {E(F.get("take", ""))}</div></div>
<div class="card q"><h3>❓ Studio's question for you</h3><p style="margin-top:6px">{E(F.get("question", ""))}</p></div>
<p class="note2">ℹ️ {E(F.get("caveat", ""))} Studio says its notes are creative suggestions and don't influence YouTube discovery.<br>Generated by scripts/make_studio_feedback.py from perf/ai_studio_feedback.json.</p>
</main><div class="toast" id="toast"></div>
<script>
document.querySelectorAll(".cp").forEach(b => b.onclick = async () => {{
  try {{ await navigator.clipboard.writeText(b.dataset.t); }} catch (_) {{}}
  const t = document.getElementById("toast"); t.textContent = "📋 Title copied"; t.classList.add("show"); setTimeout(() => t.classList.remove("show"), 1500);
}});
</script></body></html>"""
(root / "ai-studio-feedback.html").write_text(page)
print(f"ai-studio-feedback.html · {len(notes)} notes · {cnt}")
