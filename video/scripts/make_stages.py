"""Stages page (/stages.html): the 7 stages of a video, where we are now, what each one does, the rounds already run
(with times) and the copy-ready prompt that starts the next one.

  python3 scripts/make_stages.py   # versions.json (stages, prompts, current stage) + perf/stages.json (rounds) → stages.html
"""
import datetime, html, json, pathlib

root = pathlib.Path(__file__).resolve().parent.parent
load = lambda p, d: json.load(open(root / p)) if (root / p).exists() else d
E = html.escape
V = load("versions.json", {"stages": [], "stage": 1, "current": "draft-v1"})
P = load("perf/stages.json", {"stages": []})
CFG = load("perf/cost_config.json", {})
TITLE = CFG.get("title", root.name)
cur = V.get("stage", 1)
rounds = {s["n"]: s.get("rounds", []) for s in P.get("stages", [])}
info = {s["n"]: s for s in V.get("stages", [])}
for s in P.get("stages", []):
    info.setdefault(s["n"], {"n": s["n"], "name": s["name"], "icon": "🔎", "what": s.get("what", "")})

def mins(r):
    try:
        a, b = (datetime.datetime.fromisoformat(r[k]) for k in ("start", "end"))
        return f"{round((b - a).total_seconds() / 60)} min"
    except Exception:
        return "—"

cards = []
for n in sorted(info):
    s = info[n]
    state = "done" if n < cur else ("now" if n == cur else "next")
    label = {"done": "✅ DONE", "now": "🟢 NOW", "next": "⏳ NEXT"}[state]
    rs = "".join(f'<tr><td class="mono">{E(r["id"])}</td><td class="mono">{E(r.get("start", "")[5:16].replace("T", " "))}</td><td class="mono">{mins(r)}</td><td>{E(r.get("what", ""))}</td></tr>' for r in rounds.get(n, []))
    prompt = s.get("prompt", "").replace("{current}", V.get("current", "")).replace("{site}", V.get("site", "")).replace("{next}", "the next draft").replace("{notes}", "[your notes]")
    cards.append(f"""<section class="card stage {state}" id="stage-{n}">
  <div class="sh"><span class="ic">{s.get("icon", "")}</span><div><div class="mono k">STAGE {n}{" · " + E(s["phase"]) if s.get("phase") else ""}</div><h2>{E(s["name"])}</h2></div><span class="st {state}">{label}</span></div>
  <p class="what">{E(s.get("what", ""))}</p>
  {f'<table><thead><tr><th>Round</th><th>Started (UTC)</th><th>Took</th><th>What happened</th></tr></thead><tbody>{rs}</tbody></table>' if rs else '<p class="none">No rounds yet.</p>'}
  {f'<details><summary>📋 Prompt to start this stage</summary><pre>{E(prompt)}</pre><button class="cp" data-t="{E(prompt)}">Copy prompt</button></details>' if prompt else ''}
</section>""")

page = f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>🗺️ Stages · {E(TITLE)}</title>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@500;600&family=Outfit:wght@700;800&display=swap" rel="stylesheet">
<style>
:root{{--bg:#070b14;--panel:#0e1626;--panel2:#121c30;--line:rgba(255,255,255,.1);--ink:#eaf2f5;--muted:#8fa3b0;--teal:#0bb5a4;--orange:#e5470e;--amber:#f2c14e;--border:rgba(11,181,164,.25)}}
*{{box-sizing:border-box;margin:0;padding:0}}
body{{background:var(--bg);color:var(--ink);font-family:Inter,system-ui,sans-serif;line-height:1.6;font-size:16px}}
header{{display:flex;justify-content:space-between;align-items:center;gap:12px;padding:10px 20px;background:rgba(14,22,38,.95);border-bottom:1px solid var(--border);flex-wrap:wrap;position:sticky;top:0;z-index:5}}
.brand{{font:800 16px Outfit,sans-serif}}
.links{{display:flex;gap:6px;flex-wrap:wrap}}
.links a{{color:var(--ink);text-decoration:none;font:500 12px 'JetBrains Mono',monospace;padding:6px 10px;border-radius:8px;border:1px solid rgba(255,255,255,.12);background:rgba(255,255,255,.04)}}
.links a.on{{border-color:var(--teal);background:rgba(11,181,164,.12)}}
main{{max-width:960px;margin:0 auto;padding:28px 20px 60px;display:flex;flex-direction:column;gap:18px}}
h1{{font:800 32px Outfit,sans-serif}} h2{{font:700 22px Outfit,sans-serif}}
.lead{{color:var(--muted)}}
.mono{{font-family:'JetBrains Mono',monospace}}
.track{{display:flex;gap:6px;flex-wrap:wrap}}
.track a{{flex:1;min-width:110px;text-decoration:none;color:var(--ink);text-align:center;padding:10px 6px;border-radius:10px;border:1px solid var(--line);background:var(--panel);font:600 13px Inter,sans-serif}}
.track a.done{{border-color:rgba(11,181,164,.5)}} .track a.now{{background:var(--teal);color:#070b14;border-color:var(--teal)}}
.card{{background:var(--panel);border:1px solid var(--line);border-radius:14px;padding:18px 22px;display:flex;flex-direction:column;gap:12px}}
.stage.now{{border:2px solid var(--teal)}} .stage.next{{opacity:.85}}
.sh{{display:flex;align-items:center;gap:14px}} .ic{{font-size:34px}} .k{{font-size:12px;color:var(--muted);letter-spacing:.08em}}
.st{{margin-left:auto;font:700 12px 'JetBrains Mono',monospace;border:1px solid;border-radius:999px;padding:3px 12px;white-space:nowrap}}
.st.done{{color:var(--teal)}} .st.now{{color:#070b14;background:var(--teal);border-color:var(--teal)}} .st.next{{color:var(--muted)}}
.what{{font-size:16px}}
table{{width:100%;border-collapse:collapse;font-size:14px}} th,td{{text-align:left;padding:8px 10px;border-top:1px solid var(--line);vertical-align:top}} th{{color:var(--muted);font:600 12px 'JetBrains Mono',monospace}}
td.mono{{white-space:nowrap;font-size:13px}}
.none{{color:var(--muted);font-size:14px}}
details summary{{cursor:pointer;font-weight:600;color:var(--teal)}}
pre{{white-space:pre-wrap;background:var(--panel2);border:1px solid var(--line);border-radius:10px;padding:12px;margin:10px 0;font:500 13px/1.5 'JetBrains Mono',monospace}}
.cp{{background:var(--teal);color:#070b14;border:0;border-radius:8px;padding:6px 12px;font-weight:700;cursor:pointer}}
</style></head><body>
<header><div class="brand">🗺️ Stages · {E(TITLE)}</div><div class="links"></div></header>
<main>
<div><h1>🗺️ Stages: where the video is</h1>
<p class="lead">Now at <b>stage {cur}</b> · latest version <b>{E(V.get("current", ""))}</b>. Each stage lists the rounds already run and the prompt that starts it.</p></div>
<nav class="track">{"".join(f'<a class="{"done" if n < cur else ("now" if n == cur else "")}" href="#stage-{n}">{info[n].get("icon", "")} {n} · {E(info[n]["name"])}</a>' for n in sorted(info))}</nav>
{"".join(cards)}
<p class="lead" style="font-size:12px">Generated by scripts/make_stages.py from versions.json + perf/stages.json.</p>
</main>
<script>document.querySelectorAll(".cp").forEach(b => b.onclick = () => navigator.clipboard.writeText(b.dataset.t).then(() => b.textContent = "✅ Copied"));</script>
</body></html>"""
(root / "stages.html").write_text(page)
print(f"stages.html · {len(info)} stages · now {cur}")
