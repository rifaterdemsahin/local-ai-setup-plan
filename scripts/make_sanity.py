"""Sanity check page (/sanity.html): automated checks on everything that can quietly drift between rounds
(script rules, runtime cap, voice vs script sync, cues, build freshness, render, loudness, facts, money, secrets,
delivery), plus ranked recommendations. Built on every build (build_composition.py runs it); linked from every menu.

  python3 scripts/make_sanity.py      # → sanity.html + sanity.json (generated; never hand-edit)

Inputs: scripts/vo.json, scripts/scenes.py, assets/vo.durations.json, scenes.json, versions.json, renders/,
perf/{claims,cost_config,stages}.json, perf/recommendations.json ([{title, why, do, priority: must|should|nice, scenes}]),
perf/sanity_config.json ({"max_runtime": 300, "min_runtime": 240, "words": [35, 60], "scenes": [12, 20]}).
Exit code 0 always (it reports; the QA gate in MASTER_SPEC §8 decides).
"""
import glob, html, json, os, pathlib, re, subprocess, sys, time

root = pathlib.Path(__file__).resolve().parent.parent
load = lambda p, d=None: json.load(open(root / p)) if (root / p).exists() else d
E = html.escape
CFG = load("perf/cost_config.json", {}) or {}
TITLE = CFG.get("title", root.name)
SC = {"max_runtime": 300, "min_runtime": 0, "words": [35, 60], "scenes": [12, 20], **(load("perf/sanity_config.json", {}) or {})}
vo = load("scripts/vo.json", []) or []
VO = {s["id"]: s for s in vo}
dur = load("assets/vo.durations.json", {}) or {}
vers = load("versions.json", {"versions": [], "current": ""}) or {}
claims = load("perf/claims.json", {"claims": []}) or {}
stages = load("perf/stages.json", {}) or {}
recs = load("perf/recommendations.json", []) or []
norm = lambda w: re.sub(r"[^a-z0-9]", "", w.lower())

checks = []  # (group, name, status pass|warn|fail|info, detail, fix)
def add(group, name, status, detail="", fix=""):
    checks.append({"group": group, "name": name, "status": status, "detail": detail, "fix": fix})

# ── the last version that was actually voiced + rendered (not a script-only proposal)
voiced = next((v for v in vers.get("versions", []) if "not voiced" not in str(v.get("runtime", ""))), None)
voiced_vo = {}
if voiced and voiced.get("vo"):
    p = root / voiced["vo"].lstrip("/")
    if p.exists():
        voiced_vo = {s["id"]: s for s in json.load(open(p))}
proposal = vers.get("current") and voiced and vers["current"] != voiced["id"]

# ── 0 · Source gate (MASTER_SPEC §0b stage 0): views ≥ 20× subscribers, checked before anything else
src_g = load("perf/source.json", None)
if src_g:
    f = src_g.get("outlier_factor")
    add("Source", f"Outlier gate: views ≥ {src_g.get('min_factor', 20):g}× subscribers", "pass" if src_g.get("pass") else "fail",
        f"{src_g.get('views', 0):,} views ÷ {src_g.get('subscribers', 0):,} subs = {f}× · checked {src_g.get('checked_at', '?')}",
        "Stop: pick a video that outperformed its channel (youtube-research Outlier Scout).")
else:
    add("Source", "Outlier gate: views ≥ 20× subscribers", "fail", "not checked: no perf/source.json",
        "python3 -I scripts/check_outlier.py <url> before starting.")

# ── 1 · Script rules (MASTER_SPEC §4)
n = len(vo)
lo, hi = SC["scenes"]
_yt = (root / "youtube.json")
if _yt.exists():
    _d = json.load(open(_yt)).get("description", "")
    _need = ["⏱️ Chapters", "📚 Sources (figures as published by the source", "🎬 Credit:", "🖼️ Image credits", "🤖 Made with AI:", "🔁 Version:"]
    _miss = [h for h in _need if h not in _d]
    _cur = json.load(open(root / "versions.json")).get("current", "") if (root / "versions.json").exists() else ""
    if _cur and f"Version: {_cur}," not in _d: _miss.append(f"version line for {_cur}")
    add("Delivery", "YouTube description blocks (MASTER_SPEC §18.1)", "pass" if not _miss else "warn",
        "missing: " + ", ".join(_miss) if _miss else "chapters · sources · credit · image credits · made with AI · version (" + _cur + ")",
        "Run make_youtube_meta.py, then publish_youtube.py update <id> --go.")
add("Script", f"Scene count {lo}–{hi}", "pass" if lo <= n <= hi else "warn", f"{n} scenes", "Merge or split scenes (§4 rule 1).")
wl, wh = SC["words"]
odd = [f'{s["id"]} ({len(s["text"].split())}w)' for s in vo if not wl <= len(s["text"].split()) <= wh]
odd_ok = [x for x in odd if x.split()[0] in ("s08", vo[-1]["id"] if vo else "")]   # pattern interrupt + CTA may be short
odd = [x for x in odd if x not in odd_ok]
add("Script", f"{wl}–{wh} words per scene", "pass" if not odd else "warn", ", ".join(odd) or f"all inside (short by design: {', '.join(odd_ok) or 'none'})", "Trim or expand those lines (§4 rule 2).")
digits = [f'{s["id"]}: “{m}”' for s in vo for m in re.findall(r"[^\s]*\d[^\s]*", s["text"]) if not re.search(r"[A-Za-z]{2,}-?[A-Za-z]*\d|\d[A-Za-z]{1,3}\b", m)]  # product names (EVO-X2, 3995WX) are fine
add("Script", "Numbers written as words (TTS)", "pass" if not digits else "fail", "; ".join(digits[:6]) or "no digits in narration", "Spell numbers out in vo.json (§4 rule 7).")
core = lambda t: "build with it" in t.lower() and "fix it" in t.lower()
ids = [s["id"] for s in vo]
need = [i for i in ([ids[1], ids[-2], ids[-1]] if len(ids) >= 3 else []) ]
miss = [i for i in need if not (core(VO[i]["text"]) or (i == ids[-1] and "build and fix" in VO[i]["text"].lower()))]
add("Script", "Core message in scene 2, recap and CTA", "pass" if not miss else "fail", "missing in " + ", ".join(miss) if miss else "s02 · recap · CTA all carry it", "Add “build with it and learn to fix it” (§0, §4 rule 10).")
intro = next((s for s in vo if "Şahin" in s["text"]), None)
add("Script", "Creator intro after the hook (Şahin with cedilla)", "pass" if intro and ids.index(intro["id"]) <= 3 else "fail", intro["id"] if intro else "no intro line", "Add the intro scene (§4 rule 10).")
last = vo[-1]["text"].lower() if vo else ""
add("Script", "Last scene is the Skool CTA", "pass" if "skool" in last else "fail", "mentions Skool" if "skool" in last else "no Skool in the last line", "CTA → Delivery Pilot on Skool (§4 rule 10).")
add("Script", "Recap asks for comments", "pass" if len(vo) > 1 and "comment" in vo[-2]["text"].lower() else "warn", "", "End the recap with a comment question.")

# ── 2 · Runtime
spw = (sum(dur.get(i, 0) for i in voiced_vo) / max(1, sum(len(voiced_vo[i]["text"].split()) for i in voiced_vo if i in dur))) if voiced_vo else 0.4
est = 0.0
for s in vo:
    same = s["id"] in voiced_vo and voiced_vo[s["id"]]["text"] == s["text"] and s["id"] in dur
    est += (dur[s["id"]] if same else len(s["text"].split()) * spw) + 1.4
est += 3.0
mx = SC["max_runtime"]
add("Runtime", f"Estimated runtime ≤ {mx // 60}:{mx % 60:02d}", "pass" if est <= mx else "fail", f"≈ {int(est // 60)}:{est % 60:04.1f} ({'estimated from words for unvoiced lines' if proposal else 'from measured voice'})", "Cut words: about 2.5 words = 1 s.")
if est > mx - 15 and est <= mx:
    add("Runtime", "Headroom under the cap", "warn", f"only {mx - est:.0f} s left", "Any new line needs a cut elsewhere.")

# ── 3 · Voice vs script sync
changed = [s["id"] for s in vo if voiced_vo and (s["id"] not in voiced_vo or voiced_vo[s["id"]]["text"] != s["text"])]
nodur = [s["id"] for s in vo if s["id"] not in dur]
add("Sync", "Every scene has a voice line", "pass" if not nodur else "fail", ", ".join(nodur) or f"{len(dur)} WAV durations", "python3 scripts/make_vo.py --only sNN")
if changed:
    add("Sync", f"Script changed since the last voiced version ({voiced['id'] if voiced else '?'})",
        "info" if proposal else "warn", f"needs re-voice: {', '.join(changed)}" + (" · expected while the script proposal awaits approval" if proposal else ""),
        "After approval: make_vo.py --only each scene → build → render.")
else:
    add("Sync", "Voice matches the script", "pass", "no unvoiced changes")
try:
    sys.path.insert(0, str(root / "scripts"))
    from scenes import S  # noqa: E402
    bad = [f'{s["id"]} {a[2]}' for s in S for a in s["anims"] if isinstance(a[2], str) and a[2].startswith("w:")
           and norm(a[2][2:].split("#")[0]) not in [norm(w) for w in VO.get(s["id"], {}).get("text", "").split()]]
    add("Sync", "Every word cue (w:…) is spoken in its scene", "pass" if not bad else "fail", ", ".join(bad) or f"{sum(isinstance(a[2], str) for s in S for a in s['anims'])} word cues resolve", "Cue on a word that is in the line (§6.3).")
    late = []
    for s in S:
        toks = [norm(w) for w in VO.get(s["id"], {}).get("text", "").split()]
        for a in s["anims"]:
            if isinstance(a[2], str) and a[2].startswith("w:") and toks:
                k = [i for i, w in enumerate(toks) if w == norm(a[2][2:].split("#")[0])]
                if k and k[0] / len(toks) > 0.9 and a[1] in ("count", "pop", "rise", "riseX"):
                    late.append(f'{s["id"]} {a[0]} ({a[2]})')
    add("Sync", "No reveal cued on the last 10% of a line", "pass" if not late else "warn", ", ".join(late) or "none", "Cue on an earlier word (lesson: local-ai-vs-claude).")
    sids = [s["id"] for s in S]
    add("Sync", "scenes.py and vo.json have the same scenes", "pass" if sids == ids else "fail", "" if sids == ids else f"scenes.py {sids} vs vo.json {ids}")
except Exception as e:  # noqa: BLE001
    add("Sync", "scenes.py loads", "fail", str(e))

# ── 4 · Build + render
mt = lambda p: (root / p).stat().st_mtime if (root / p).exists() else 0
src = max(mt("scripts/scenes.py"), mt("scripts/composition.css"), mt("assets/vo.durations.json"))
add("Build", "index.html rebuilt after the last scene/CSS/voice change", "pass" if mt("index.html") >= src else ("info" if proposal else "warn"),
    "fresh" if mt("index.html") >= src else "index.html is older than its sources", "python3 scripts/build_composition.py")
mp4s = sorted(glob.glob(str(root / "renders/*.mp4")), key=os.path.getmtime)
if mp4s:
    m = pathlib.Path(mp4s[-1])
    try:
        d = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(m)], capture_output=True, text=True).stdout)
        total = (load("scenes.json", {}) or {}).get("total", 0)
        add("Build", f"Latest render {m.name} matches the composition length", "pass" if abs(d - total) < 0.6 else ("info" if proposal else "warn"), f"MP4 {d:.1f} s · composition {total:.1f} s")
        if d <= SC["max_runtime"]:
            add("Build", f"Latest render ≤ {mx // 60}:{mx % 60:02d}", "pass", f"{int(d // 60)}:{d % 60:04.1f}")
        else:
            add("Build", f"Latest render ≤ {mx // 60}:{mx % 60:02d}", "fail", f"{d:.1f} s")
        cache = root / "renders" / f".{m.stem}.loud.json"
        if cache.exists() and json.load(open(cache)).get("mtime") == m.stat().st_mtime:
            mean = json.load(open(cache))["mean"]
        else:
            out = subprocess.run(["ffmpeg", "-i", str(m), "-af", "volumedetect", "-vn", "-f", "null", "-"], capture_output=True, text=True).stderr
            mean = float(re.search(r"mean_volume: (-?[\d.]+)", out).group(1))
            cache.write_text(json.dumps({"mtime": m.stat().st_mtime, "mean": mean}))
        add("Build", "Loudness ≈ −22 dB mean", "pass" if -24 <= mean <= -20 else "warn", f"{mean:.1f} dB", "VO_VOL in build_composition.py (§5).")
    except Exception as e:  # noqa: BLE001
        add("Build", "Latest render readable", "fail", str(e))
else:
    add("Build", "A draft render exists", "fail", "renders/ has no MP4", "hyperframes render -q draft")
rep = sorted(glob.glob(str(root / ".hyperframes/artifacts/checks/*.json")), key=os.path.getmtime)
if rep:
    txt = open(rep[-1]).read()
    errs = sum(int(x) for x in re.findall(r'"errors"\s*:\s*(\d+)', txt)) if '"errors"' in txt else None
    age = (time.time() - os.path.getmtime(rep[-1])) / 3600
    add("Build", "Last hyperframes check", "pass" if (errs in (None, 0)) and age < 24 else "warn",
        f"{'0 errors' if not errs else str(errs) + ' errors'} · {age:.1f} h ago", "node ~/.claude/skills/hyperframes/scripts/plugin-cli.mjs check")

# ── 5 · Facts
cl = claims.get("claims", [])
pend = [c for c in cl if c.get("result") != "supported"]
add("Facts", "Every claim checked against a source", "pass" if not pend else "warn", f"{len(cl) - len(pend)}/{len(cl)} supported · pending: " + ", ".join(f"#{c['n']}" for c in pend) if pend else f"{len(cl)}/{len(cl)} supported", "Re-check before the spend gate (§9b step 0).")
add("Facts", "Conflicts and cuts logged (left_out)", "pass" if claims.get("left_out") else "info", f"{len(claims.get('left_out', []))} entries")

# ── 6 · Money + process
stage = vers.get("stage", 1)
add("Money", "No spend cap before the spend gate", "pass" if stage >= 2 or CFG.get("cap") in (None, "") else "fail", f"stage {stage} · cap {CFG.get('cap')}", "Keep \"cap\": null in Phase 1 (§8.5).")
calls = (root / "perf/fal_calls.jsonl").read_text().strip().splitlines() if (root / "perf/fal_calls.jsonl").exists() else []
add("Money", "No paid calls in Phase 1", "pass" if stage >= 2 or not calls else "fail", f"{len(calls)} fal calls logged")
rounds = sum(len(s.get("rounds", [])) for s in stages.get("stages", []))
add("Process", "Telemetry logged (perf/stages.json)", "pass" if rounds and stages.get("origin", {}).get("repo_created") else "warn", f"{rounds} rounds logged", "Append each round (§0b).")

# ── 7 · Secrets (never in the repo)
PAT = [r"[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}:[0-9a-f]{32}", r"sk-[A-Za-z0-9_-]{20,}", r"AIza[0-9A-Za-z_-]{35}",
       r"ghp_[A-Za-z0-9]{36}", r"\"refresh_token\"\s*:\s*\"1//", r"-----BEGIN [A-Z ]*PRIVATE KEY-----"]
hits = []
for p in root.rglob("*"):
    if any(x in p.parts for x in (".git", "node_modules", ".hyperframes", "renders", "assets", "transcripts")) or not p.is_file() or p.stat().st_size > 2_000_000:
        continue
    try:
        t = p.read_text(errors="ignore")
    except Exception:  # noqa: BLE001
        continue
    if any(re.search(x, t) for x in PAT):
        hits.append(str(p.relative_to(root)))
add("Secrets", "No API keys or tokens in the repo", "pass" if not hits else "fail", ", ".join(hits) or "scanned text files: fal, OpenAI-style, Google, GitHub, OAuth refresh, private keys", "Remove, rotate the key, rewrite history.")

# ── 8 · Delivery
pages = ["review.html", "player.html", "script.html", "claims.html", "cost.html", "pipeline.html", "comment.html", "ai-studio-feedback.html", "broll.html", "prerequisites.html", "sanity.html", "stages.html", "spec.html"]
missing = [p for p in pages[:-1] if not (root / p).exists()]
add("Delivery", "Every page is built", "pass" if not missing else "warn", ", ".join(missing) or ", ".join(pages))
absl = [p for p in pages if (root / p).exists() and re.search(r'(href|src)="/(?!/)|fetch\("/', (root / p).read_text())]
add("Delivery", "Pages work under a sub-path (GitHub Pages /…/video/)", "pass" if not absl else "warn",
    ("root-absolute links in: " + ", ".join(absl)) if absl else "relative links only", "Use relative links so the site works on Fly (/) and on Pages (/<repo>/video/).")
dock = (root / "Dockerfile").read_text() if (root / "Dockerfile").exists() else ""
gone = []
for line in dock.splitlines():
    if line.startswith("COPY ") and "--from" not in line:
        for tok in re.findall(r'"[^"]+"|\S+', line[5:])[:-1]:
            tok = tok.strip('"')
            if not glob.glob(str(root / tok)):
                gone.append(tok)
add("Delivery", "Dockerfile copies only files that exist", "pass" if not gone else "warn", ", ".join(gone) or "all COPY sources exist", "A missing COPY source fails fly deploy.")
try:
    remote = subprocess.run(["git", "remote", "-v"], cwd=root, capture_output=True, text=True).stdout.split()
    dirty = subprocess.run(["git", "status", "--porcelain"], cwd=root, capture_output=True, text=True).stdout.strip().splitlines()
    add("Delivery", "Git remote set", "pass" if remote else "warn", remote[1] if remote else "no remote: local only", "Create the repo or push into the plan repo (§0b rule 2).")
    add("Delivery", "Working tree committed", "pass" if not dirty else "info", f"{len(dirty)} uncommitted paths" if dirty else "clean")
except Exception:  # noqa: BLE001
    pass

# ── page
ICON = {"pass": "✅", "warn": "🟡", "fail": "❌", "info": "ℹ️"}
cnt = {k: sum(c["status"] == k for c in checks) for k in ICON}
verdict = "FAIL" if cnt["fail"] else ("CHECK" if cnt["warn"] else "PASS")
groups = []
for g in dict.fromkeys(c["group"] for c in checks):
    rows = "".join(f'<tr class="{c["status"]}"><td>{ICON[c["status"]]}</td><td><b>{E(c["name"])}</b><small>{E(c["detail"])}</small></td>'
                   f'<td class="fix">{E(c["fix"]) if c["status"] != "pass" else ""}</td></tr>' for c in checks if c["group"] == g)
    groups.append(f'<div class="card"><h2>{E(g)}</h2><table><thead><tr><th></th><th>CHECK</th><th>HOW TO FIX</th></tr></thead><tbody>{rows}</tbody></table></div>')
PR = {"must": ("MUST", "#e5470e"), "should": ("SHOULD", "#f2c14e"), "nice": ("NICE", "#0bb5a4"), "done": ("✅ DONE", "#8fa3b0")}
rec_html = "".join(f'<li><span class="pr" style="border-color:{PR.get(r.get("priority"), PR["nice"])[1]};color:{PR.get(r.get("priority"), PR["nice"])[1]}">{PR.get(r.get("priority"), PR["nice"])[0]}</span>'
                   f'<b>{E(r["title"])}</b>{" <span class=sc>" + E(r["scenes"]) + "</span>" if r.get("scenes") else ""}<p>{E(r.get("why", ""))}</p><p class="do">→ {E(r.get("do", ""))}</p></li>' for r in recs)
page = f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>🩺 Sanity · {E(TITLE)}</title>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@500;600&family=Outfit:wght@700;800&display=swap" rel="stylesheet">
<style>
:root{{--bg:#070b14;--panel:#0e1626;--line:rgba(255,255,255,.1);--ink:#eaf2f5;--muted:#8fa3b0;--teal:#0bb5a4;--orange:#e5470e;--amber:#f2c14e;--border:rgba(11,181,164,.25)}}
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
.card.pass{{border-color:var(--teal);box-shadow:0 0 0 1px var(--teal)}} .card.warn{{border-color:var(--amber)}} .card.fail{{border-color:var(--orange);box-shadow:0 0 0 1px var(--orange)}}
.tiles{{display:grid;grid-template-columns:repeat(auto-fit,minmax(160px,1fr));gap:12px}}
.tile .k{{font:600 11px 'JetBrains Mono',monospace;color:var(--muted);letter-spacing:.08em}} .tile .v{{font:800 32px Outfit,sans-serif;margin-top:4px}} .tile .s{{font-size:13px;color:var(--muted)}}
table{{width:100%;border-collapse:collapse;font-size:13px}} th,td{{text-align:left;padding:8px;border-bottom:1px solid var(--line);vertical-align:top}}
th{{font:600 11px 'JetBrains Mono',monospace;color:var(--muted);letter-spacing:.06em}}
td small{{display:block;color:var(--muted);font-size:12px;margin-top:3px}} td.fix{{color:var(--muted);font-size:12px;width:34%}}
tr.fail td b{{color:var(--orange)}} tr.warn td b{{color:var(--amber)}}
.recs{{list-style:none;display:flex;flex-direction:column;gap:12px}}
.recs li{{background:#121c30;border:1px solid var(--line);border-radius:10px;padding:12px 14px}}
.recs b{{font:700 15px Outfit,sans-serif}} .recs p{{font-size:13px;color:var(--muted);margin-top:4px}} .recs p.do{{color:var(--ink)}}
.pr{{font:700 10px 'JetBrains Mono',monospace;border:1px solid;border-radius:999px;padding:2px 8px;margin-right:8px}}
.sc{{font:600 11px 'JetBrains Mono',monospace;color:var(--muted);margin-left:6px}}
.note{{font-size:12px;color:var(--muted)}}
</style></head><body>
<header><div class="brand">🩺 Sanity · {E(TITLE)}</div>
<div class="links"><a href="review.html">📝 Review</a><a href="player.html">▶️ Player</a><a href="script.html">🎙️ Script</a><a href="ai-studio-feedback.html">🎬 AI Studio</a><a href="broll.html">🎞️ B-roll</a><a href="prerequisites.html">✅ Prereqs</a><a href="comment.html">📌 Comment</a><a href="pipeline.html">🛤️ Pipeline</a><a href="claims.html">🔎 Claims</a><a class="on" href="sanity.html">🩺 Sanity</a><a href="cost.html">💸 Cost</a><a href="SPEC.md" target="_blank">📐 Spec</a></div></header>
<main>
<div><h1>Sanity check: is this round safe to ship?</h1>
<p class="lead">Automated checks on what quietly drifts between rounds: script rules, the runtime cap, voice vs script, cues, build and render, loudness, facts, money, secrets and delivery. Then ranked recommendations. Rebuilt on every build.</p></div>
<div class="tiles">
 <div class="card tile {verdict.lower() if verdict != "CHECK" else "warn"}"><div class="k">VERDICT</div><div class="v">{verdict}</div><div class="s">{E(vers.get("current", ""))}{" · script proposal" if proposal else ""}</div></div>
 <div class="card tile"><div class="k">PASS</div><div class="v">{cnt["pass"]}</div><div class="s">of {len(checks)} checks</div></div>
 <div class="card tile"><div class="k">WARN</div><div class="v">{cnt["warn"]}</div><div class="s">look before shipping</div></div>
 <div class="card tile"><div class="k">FAIL</div><div class="v">{cnt["fail"]}</div><div class="s">fix before shipping</div></div>
 <div class="card tile"><div class="k">RUNTIME</div><div class="v">{int(est // 60)}:{int(est % 60):02d}</div><div class="s">cap {mx // 60}:{mx % 60:02d}</div></div>
</div>
<div class="card"><h2>💡 Recommendations ({len(recs)})</h2><ul class="recs">{rec_html or "<li>None yet.</li>"}</ul></div>
{"".join(groups)}
<p class="note">Generated by scripts/make_sanity.py · {time.strftime("%Y-%m-%d %H:%M")} · raw data: <a href="sanity.json" style="color:var(--muted)">sanity.json</a> · recommendations: perf/recommendations.json</p>
</main></body></html>"""
(root / "sanity.html").write_text(page)
(root / "sanity.json").write_text(json.dumps({"verdict": verdict, "counts": cnt, "estimated_runtime": round(est, 1), "proposal": bool(proposal),
                                              "checks": checks, "recommendations": recs}, indent=1, ensure_ascii=False))
print(f"sanity.html · {verdict} · {cnt['pass']} pass · {cnt['warn']} warn · {cnt['fail']} fail · ≈{est:.0f}s")
