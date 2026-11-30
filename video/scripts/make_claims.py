"""Claims page: every factual claim in the video with its check result and sources, plus the YouTube Studio
copyright-claims check. Built on every build (build_composition.py runs it), linked from every menu.

  python3 scripts/make_claims.py      # perf/claims.json → claims.html + claims.json (generated; never hand-edit)

perf/claims.json: {"video": {id, url, studio_claims}, "youtube_check": {checked_at, result, studio_says[], how},
                   "content_checked_at", "claims": [{n, scenes, claim, result, detail, sources: [[name, url]]}], "left_out": []}
"""
import html, json, pathlib

root = pathlib.Path(__file__).resolve().parent.parent
src = root / "perf/claims.json"
D = json.load(open(src)) if src.exists() else {"claims": [], "left_out": []}
(root / "claims.json").write_text(json.dumps(D, indent=1, ensure_ascii=False))
TITLE = (json.load(open(root / "perf/cost_config.json")).get("title") if (root / "perf/cost_config.json").exists() else root.name)
E = html.escape
ICON = {"supported": "✅", "partly": "🟡", "not found": "❌", "pending": "⏳", "creator-stated": "🙋"}
claims = D.get("claims", [])
ok = sum(c["result"] == "supported" for c in claims)
v = D.get("video", {})
yt = D.get("youtube_check")
yt_pass = yt and yt.get("result") == "pass"
studio = v.get("studio_claims")

rows = "".join(
    f'<tr><td class="num">{c["n"]}</td><td><b>{E(c["claim"])}</b><small>{E(c.get("detail", ""))}</small></td><td class="mono">{E(c.get("scenes", ""))}</td>'
    f'<td>{ICON.get(c["result"], "•")} {E(c["result"])}</td><td>' + " · ".join(f'<a href="{E(u)}" target="_blank" rel="noopener">{E(n)}</a>' for n, u in c.get("sources", [])) + "</td></tr>"
    for c in claims) or '<tr><td colspan="5" class="muted">No claims logged yet.</td></tr>'
yt_card = (f"""<div class="card {"pass" if yt_pass else "warn"}"><h2>{"✅" if yt_pass else "⚠️"} YouTube copyright claims: {"PASS" if yt_pass else E(yt.get("result", "not checked").upper())}</h2>
<ul>{"".join(f"<li>{E(x)}</li>" for x in yt.get("studio_says", []))}</ul>
<p class="note">Checked {E(yt.get("checked_at", "").replace("T", " ").replace("Z", " UTC"))}. {E(yt.get("how", ""))}</p>
<p style="margin-top:10px"><a class="btn" href="{E(studio)}" target="_blank" rel="noopener">Open the claims page in YouTube Studio ↗</a> {f'<a class="btn ghost" href="{E(v["url"])}" target="_blank" rel="noopener">Watch on YouTube ↗</a>' if v.get("url") else ""}</p></div>"""
           if yt else (f'<div class="card warn"><h2>⏳ YouTube copyright claims: not checked yet</h2><p class="note">Check after the private upload: '
                       f'{f"<a href={chr(34)}{E(studio)}{chr(34)}>{E(studio)}</a>" if studio else "Studio → Content → the video → Copyright"}.</p></div>'))
left = "".join(f"<li>{E(x)}</li>" for x in D.get("left_out", []))

page = f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>🔎 Claims · {E(TITLE)}</title>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@500;600&family=Outfit:wght@700;800&display=swap" rel="stylesheet">
<style>
:root{{--bg:#070b14;--panel:#0e1626;--line:rgba(255,255,255,.1);--ink:#eaf2f5;--muted:#8fa3b0;--teal:#0bb5a4;--orange:#e5470e;--border:rgba(11,181,164,.25)}}
*{{box-sizing:border-box;margin:0;padding:0}}
body{{background:var(--bg);color:var(--ink);font-family:Inter,system-ui,sans-serif;line-height:1.45}}
header{{display:flex;justify-content:space-between;align-items:center;gap:12px;padding:10px 20px;background:rgba(14,22,38,.92);border-bottom:1px solid var(--border);flex-wrap:wrap}}
.brand{{font:800 16px Outfit,sans-serif}}
.links{{display:flex;gap:8px;flex-wrap:wrap}}
.links a{{color:var(--ink);text-decoration:none;font:500 12px 'JetBrains Mono',monospace;padding:6px 12px;border-radius:8px;border:1px solid rgba(255,255,255,.12);background:rgba(255,255,255,.04)}}
.links a.on{{border-color:var(--teal)}}
main{{max-width:1080px;margin:0 auto;padding:24px 20px 60px;display:flex;flex-direction:column;gap:20px}}
h1{{font:800 30px Outfit,sans-serif}} h2{{font:700 18px Outfit,sans-serif;margin-bottom:10px}}
.lead{{color:var(--muted);font-size:15px}}
.card{{background:var(--panel);border:1px solid var(--line);border-radius:14px;padding:18px 20px}}
.card.pass{{border-color:var(--teal);box-shadow:0 0 0 1px var(--teal)}} .card.warn{{border-color:var(--orange)}}
.card ul{{margin-left:18px;font-size:14px}}
.btn{{display:inline-block;color:#070b14;background:var(--teal);text-decoration:none;font:600 12px 'JetBrains Mono',monospace;padding:8px 14px;border-radius:8px;margin-right:6px}}
.btn.ghost{{background:transparent;color:var(--ink);border:1px solid rgba(255,255,255,.2)}}
.tiles{{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:12px}}
.tile .k{{font:600 11px 'JetBrains Mono',monospace;color:var(--muted);letter-spacing:.08em}} .tile .v{{font:800 32px Outfit,sans-serif;margin-top:4px}} .tile .s{{font-size:13px;color:var(--muted)}}
table{{width:100%;border-collapse:collapse;font-size:13px}} th,td{{text-align:left;padding:8px;border-bottom:1px solid var(--line);vertical-align:top}}
th{{font:600 11px 'JetBrains Mono',monospace;color:var(--muted);letter-spacing:.06em}} td.num{{font-family:'JetBrains Mono',monospace;color:var(--muted)}}
td small{{display:block;color:var(--muted);font-size:12px;margin-top:3px}} td.mono{{font:500 12px 'JetBrains Mono',monospace;color:var(--muted);white-space:nowrap}}
td a{{color:var(--teal)}} .note{{font-size:12px;color:var(--muted)}} .muted{{color:var(--muted)}}
@media (max-width:700px){{td.mono{{display:none}}}}
</style></head><body>
<header><div class="brand">🔎 Claims · {E(TITLE)}</div>
<div class="links"><a href="review.html">📝 Review</a><a href="player.html">▶️ Player</a><a href="script.html">🎙️ Script</a><a href="ai-studio-feedback.html">🎬 AI Studio</a><a href="broll.html">🎞️ B-roll</a><a href="prerequisites.html">✅ Prereqs</a><a href="comment.html">📌 Comment</a><a href="pipeline.html">🛤️ Pipeline</a><a class="on" href="claims.html">🔎 Claims</a><a href="sanity.html">🩺 Sanity</a><a href="cost.html">💸 Cost</a><a href="SPEC.md" target="_blank">📐 Spec</a></div></header>
<main>
<div><h1>Claims: what the video says, and the proof</h1>
<p class="lead">Every factual claim checked against its source before upload, and the YouTube copyright check after it. A claim without a primary source is reworded or left out.</p></div>
<div class="tiles">
 <div class="card tile"><div class="k">CONTENT CLAIMS</div><div class="v">{ok} / {len(claims)}</div><div class="s">supported · checked {E(D.get("content_checked_at", "–"))}</div></div>
 <div class="card tile"><div class="k">YOUTUBE COPYRIGHT</div><div class="v">{"PASS" if yt_pass else ("–" if not yt else E(yt.get("result", "").upper()))}</div><div class="s">{"no claims found" if yt_pass else "see below"}</div></div>
 <div class="card tile"><div class="k">LEFT OUT</div><div class="v">{len(D.get("left_out", []))}</div><div class="s">unverifiable or garbled</div></div>
</div>
{yt_card}
<div class="card"><h2>Content claims</h2><table><thead><tr><th>#</th><th>CLAIM</th><th>SCENES</th><th>RESULT</th><th>SOURCES</th></tr></thead><tbody>{rows}</tbody></table></div>
<div class="card"><h2>Left out of the video</h2><ul>{left or "<li>nothing</li>"}</ul></div>
<p class="note">Generated by scripts/make_claims.py from perf/claims.json · raw data: <a href="claims.json" style="color:var(--muted)">claims.json</a></p>
</main></body></html>"""
(root / "claims.html").write_text(page)
print(f"claims.html · {ok}/{len(claims)} supported · YouTube: {(yt or {}).get('result', 'not checked')}")
