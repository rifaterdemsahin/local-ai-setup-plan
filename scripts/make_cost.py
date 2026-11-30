"""Cost page, built for EVERY video from stage 1 on: time and money per stage, every fal.ai call, spend vs cap.

  python3 scripts/make_cost.py        # → cost.json + cost.html (generated; never hand-edit). build_composition.py runs it too.

Inputs (all optional, so it works from the first draft):
  perf/fal_calls.jsonl   every paid call (scripts/fal_client.py writes it)
  perf/stages.json       per stage: rounds with start/end (agent time) and machine seconds of the long jobs; review waits
  perf/cost_config.json  {"title", "cap", "previous": {category: usd}, "previous_label", "savings": [[title, detail, usd]]}
  versions.json          current version
Prices are fal's live unit prices (GET https://api.fal.ai/v1/models/pricing?endpoint_id=…, checked 2026-11-29).
"""
import datetime, html, json, pathlib

root = pathlib.Path(__file__).resolve().parent.parent
load = lambda p, d: json.load(open(root / p)) if (root / p).exists() else d
CFG = load("perf/cost_config.json", {})
TITLE = CFG.get("title", root.name)
CAP = CFG.get("cap")                                   # None until the spend gate
VERSION = load("versions.json", {}).get("current", "draft")
PREVIOUS, PREV_LABEL = CFG.get("previous", {}), CFG.get("previous_label", "previous video")
SAVINGS = CFG.get("savings", [])
STAGES = load("perf/stages.json", {}).get("stages", [])
WAITS = load("perf/stages.json", {}).get("review_waits", [])
ORIGIN = load("perf/stages.json", {}).get("origin", {})        # clock zero = the GitHub repo creation
STAGE_NAMES = ["Research · reverse response marketing", "Draft rounds", "Spend gate", "Paid build", "Polish review", "Delivery render", "YouTube (private)"]
PRICE = {  # endpoint: (unit price USD, unit, short name, category)
    "fal-ai/elevenlabs/tts/multilingual-v2": (0.10, "1k characters", "ElevenLabs voice", "Voice"),
    "fal-ai/nano-banana-2": (0.08, "image", "Nano Banana 2 stills", "Stills"),
    "fal-ai/nano-banana-2/edit": (0.08, "image", "Nano Banana 2 edits", "Stills"),
    "fal-ai/kling-video/v2.5-turbo/pro/image-to-video": (0.07, "second", "Kling 2.5 turbo pro video", "Video"),
    "fal-ai/kling-video/v2.1/standard/image-to-video": (0.056, "second", "Kling 2.1 standard video", "Video"),
    "cassetteai/music-generator": (0.02, "minute", "CassetteAI music", "Music"),
    "fal-ai/elevenlabs/sound-effects/v2": (0.002, "second", "ElevenLabs SFX", "SFX"),
}

def units(c, unit):
    if unit == "1k characters":
        return (c.get("chars") or 0) / 1000
    if unit == "minute":
        return float(c.get("duration") or 0) / 60
    if unit == "second":
        return float(c.get("duration") or 0)
    return 1.0

calls = []
logf = root / "perf/fal_calls.jsonl"
for line in (logf.read_text().splitlines() if logf.exists() else []):
    c = json.loads(line)
    p, unit, name, cat = PRICE.get(c["endpoint"], (0, "call", c["endpoint"], "Other"))
    u = units(c, unit)
    calls.append({"at": c["at"], "endpoint": c["endpoint"], "name": name, "step": cat, "units": round(u, 3), "unit": unit,
                  "unit_price": p, "cost": round(u * p, 4), "seconds": c.get("seconds")})

by_cat = {}
for c in calls:
    s = by_cat.setdefault(c["step"], {"step": c["step"], "name": c["name"], "calls": 0, "units": 0.0, "unit": c["unit"], "unit_price": c["unit_price"], "cost": 0.0})
    s["calls"] += 1; s["units"] += c["units"]; s["cost"] += c["cost"]
cats = sorted(by_cat.values(), key=lambda s: -s["cost"])
total = round(sum(c["cost"] for c in calls), 2)
runtime = load("scenes.json", {}).get("total", 0) or 1

# ── per stage: agent minutes (start→end of each round), machine seconds, money (fal calls inside the window)
ts = lambda s: datetime.datetime.fromisoformat(s)
stage_rows = []
t0 = ts(ORIGIN["repo_created"]) if ORIGIN.get("repo_created") else None
for n, nm in enumerate(STAGE_NAMES):
    st = next((s for s in STAGES if s["n"] == n), None)
    rounds = st["rounds"] if st else []
    agent = sum((ts(r["end"]) - ts(r["start"])).total_seconds() for r in rounds) / 60
    machine = sum(v for r in rounds for v in r.get("machine", {}).values() if v) / 60
    money = sum(c["cost"] for c in calls for r in rounds if ts(r["start"]) <= ts(c["at"]) <= ts(r["end"]))
    elapsed = (max(ts(r["end"]) for r in rounds) - t0).total_seconds() / 60 if rounds and t0 else None
    stage_rows.append({"n": n, "stage": st["name"] if st else nm, "rounds": [r["id"] for r in rounds], "agent_min": round(agent, 1),
                       "machine_min": round(machine, 1), "usd": round(money, 2), "done": bool(rounds), "unknown": n == 0,
                       "elapsed_min": round(elapsed, 1) if elapsed is not None else None,
                       "what": (st or {}).get("what") or " · ".join(r.get("what", "") for r in rounds)})
agent_total = sum(r["agent_min"] for r in stage_rows)
wait_total = sum(w["minutes"] for w in WAITS)
data = {"title": TITLE, "version": VERSION, "cap": CAP, "total": total, "calls": len(calls), "per_minute": round(total / (runtime / 60), 3),
        "origin": ORIGIN, "elapsed_from_repo_min": max([r["elapsed_min"] or 0 for r in stage_rows] + [0]),
        "runtime_s": runtime, "by_category": cats, "stages": stage_rows, "agent_minutes": round(agent_total, 1),
        "review_wait_minutes": wait_total, "previous": PREVIOUS, "previous_total": round(sum(PREVIOUS.values()), 2),
        "savings": SAVINGS, "log": calls, "generated": datetime.date.today().isoformat()}
(root / "cost.json").write_text(json.dumps(data, indent=1))

E = html.escape
usd = lambda v: f"${v:,.2f}"
mins = lambda m: f"{int(m // 60)} h {int(m % 60):02d} min" if m >= 60 else f"{m:.0f} min"
amx = max([r["agent_min"] for r in stage_rows] + [1e-9])
def _cells(r):
    if r["unknown"]:
        return '<td class="barcell"></td><td class="num">unknown</td><td class="num">–</td><td class="num">before repo</td><td class="num">$0 (not logged)</td>'
    if not r["done"]:
        return '<td class="barcell"></td><td class="num">–</td><td class="num">–</td><td class="num">–</td><td class="num">–</td>'
    return (f'<td class="barcell" title="{r["agent_min"]:.1f} min agent time"><span class="bar a" style="width:{r["agent_min"] / amx * 100:.1f}%"></span></td>'
            f'<td class="num">{mins(r["agent_min"])}</td><td class="num">{mins(r["machine_min"])}</td>'
            f'<td class="num">{"+" + mins(r["elapsed_min"]) if r["elapsed_min"] is not None else "–"}</td><td class="num">{usd(r["usd"])}</td>')
st_rows = "".join(
    f'<tr class="{"unk" if r["unknown"] else ("" if r["done"] else "todo")}"><td><b>{r["n"]}. {E(r["stage"])}</b><small>{E(r["what"]) or "not reached yet"}</small></td>'
    + _cells(r) + '</tr>' for r in stage_rows)
el_total = data["elapsed_from_repo_min"]
created = ORIGIN.get("repo_created", "")[:16].replace("T", " ")
pub = ORIGIN.get("public_release", "")[:16].replace("T", " ")
mx = max([s["cost"] for s in cats] + [1e-9])
cat_rows = "".join(
    f'<div class="brow" title="{E(s["name"])}: {s["calls"]} calls, {s["units"]:.2f} {E(s["unit"])} × {usd(s["unit_price"])} = {usd(s["cost"])}">'
    f'<span class="lab">{E(s["step"])}<small>{E(s["name"])}</small></span><span class="track"><span class="bar a" style="width:{s["cost"] / mx * 100:.1f}%"></span></span>'
    f'<span class="val">{usd(s["cost"])}</span></div>' for s in cats) or '<p class="note">No paid calls yet: drafts use the free local voice.</p>'
cmp_card = ""
if PREVIOUS:
    now = {k: sum(s["cost"] for s in cats if (s["step"] == k or (k == "Music + other" and s["step"] not in ("Video", "Stills", "Voice")))) for k in PREVIOUS}
    cmx = max(list(now.values()) + list(PREVIOUS.values()) + [1e-9])
    rows = "".join(
        f'<div class="cgroup"><div class="clab">{E(k)}</div>'
        f'<div class="brow tight" title="This video · {E(k)}: {usd(now[k])}"><span class="track"><span class="bar a" style="width:{now[k] / cmx * 100:.1f}%"></span></span><span class="val">{usd(now[k])}</span></div>'
        f'<div class="brow tight" title="{E(PREV_LABEL)} · {E(k)}: about {usd(v)}"><span class="track"><span class="bar b" style="width:{v / cmx * 100:.1f}%"></span></span><span class="val muted">≈ {usd(v)}</span></div></div>'
        for k, v in PREVIOUS.items())
    cmp_card = (f'<div class="card"><h2>This video vs the previous one</h2><div class="legend"><span><i style="background:var(--a)"></i>This video ({E(VERSION)})</span>'
                f'<span><i style="background:var(--b)"></i>{E(PREV_LABEL)}</span></div>{rows}</div>')
sav_card = ("" if not SAVINGS else '<div class="card"><h2>What kept it down</h2><ul class="sav">' +
            "".join(f'<li><b>{E(t)}</b>{f" <span class=tag>saved ≈ {usd(v)}</span>" if v else ""}<br><span>{E(d)}</span></li>' for t, d, v in SAVINGS) + "</ul></div>")
log_rows = "".join(f'<tr><td>{E(c["at"].replace("T", " "))}</td><td>{E(c["name"])}</td><td class="num">{c["units"]:.2f} {E(c["unit"])}</td><td class="num">{usd(c["unit_price"])}</td><td class="num">{usd(c["cost"])}</td></tr>' for c in calls)
tbl_rows = "".join(f'<tr><td>{E(s["step"])}</td><td>{E(s["name"])}</td><td class="num">{s["calls"]}</td><td class="num">{s["units"]:.2f} {E(s["unit"])}</td><td class="num">{usd(s["unit_price"])}</td><td class="num">{usd(s["cost"])}</td></tr>' for s in cats)
pct = min(total / CAP * 100, 100) if CAP else 0
cap_tile = (f'<div class="v">{usd(total)}</div><div class="s">of {usd(CAP)} · {pct:.0f}% used · {usd(CAP - total)} left</div><div class="capbar" title="{usd(total)} of {usd(CAP)}"><span style="width:{pct:.1f}%"></span></div>'
            if CAP else f'<div class="v">{usd(total)}</div><div class="s">no cap yet: the spend gate (stage 2) sets it</div>')
prev_tile = (f'<div class="card tile"><div class="k">VS PREVIOUS VIDEO</div><div class="v">{"−" if total <= data["previous_total"] else "+"}{abs(1 - total / data["previous_total"]) * 100:.0f}%</div><div class="s">≈ {usd(data["previous_total"])}</div></div>'
             if PREVIOUS else "")

page = f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>💸 Cost · {E(TITLE)} · {E(VERSION)}</title>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@500;600&family=Outfit:wght@700;800&display=swap" rel="stylesheet">
<style>
:root{{--bg:#070b14;--panel:#0e1626;--line:rgba(255,255,255,.1);--ink:#eaf2f5;--muted:#8fa3b0;--a:#14A394;--b:#8A7FD6;--border:rgba(11,181,164,.25)}}
*{{box-sizing:border-box;margin:0;padding:0}}
body{{background:var(--bg);color:var(--ink);font-family:Inter,system-ui,sans-serif;line-height:1.45}}
header{{display:flex;justify-content:space-between;align-items:center;gap:12px;padding:10px 20px;background:rgba(14,22,38,.92);border-bottom:1px solid var(--border);flex-wrap:wrap}}
.brand{{font:800 16px Outfit,sans-serif}}
.links{{display:flex;gap:8px;flex-wrap:wrap}}
.links a{{color:var(--ink);text-decoration:none;font:500 12px 'JetBrains Mono',monospace;padding:6px 12px;border-radius:8px;border:1px solid rgba(255,255,255,.12);background:rgba(255,255,255,.04)}}
main{{max-width:1080px;margin:0 auto;padding:24px 20px 60px;display:flex;flex-direction:column;gap:20px}}
h1{{font:800 30px Outfit,sans-serif}} h2{{font:700 18px Outfit,sans-serif;margin-bottom:12px}}
.lead{{color:var(--muted);font-size:15px}}
.card{{background:var(--panel);border:1px solid var(--line);border-radius:14px;padding:18px 20px}}
.tiles{{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:12px}}
.tile .k{{font:600 11px 'JetBrains Mono',monospace;color:var(--muted);letter-spacing:.08em}}
.tile .v{{font:800 34px Outfit,sans-serif;margin-top:4px}}
.tile .s{{font-size:13px;color:var(--muted)}}
.capbar{{height:10px;border-radius:5px;background:rgba(255,255,255,.08);margin-top:10px;overflow:hidden}}
.capbar span{{display:block;height:100%;background:var(--a);border-radius:5px}}
.brow{{display:grid;grid-template-columns:220px 1fr 80px;align-items:center;gap:12px;padding:6px 0}}
.brow.tight{{grid-template-columns:1fr 80px;padding:2px 0}}
.lab{{font-weight:600;font-size:14px}} .lab small{{display:block;font-weight:400;color:var(--muted);font-size:12px}}
.track{{height:18px;position:relative}}
.bar{{position:absolute;left:0;top:0;bottom:0;border-radius:0 4px 4px 0;min-width:2px}}
.bar.a{{background:var(--a)}} .bar.b{{background:var(--b)}}
.brow:hover .bar,tr:hover .bar{{filter:brightness(1.2)}}
.val{{font:600 13px 'JetBrains Mono',monospace;text-align:right}} .muted{{color:var(--muted)}}
.cgroup{{display:grid;grid-template-columns:140px 1fr;column-gap:12px;align-items:center;padding:6px 0;border-bottom:1px solid var(--line)}}
.cgroup .clab{{grid-row:span 2;font-weight:600;font-size:14px}}
.legend{{display:flex;gap:18px;font-size:13px;color:var(--muted);margin-bottom:8px;flex-wrap:wrap}}
.legend i{{display:inline-block;width:12px;height:12px;border-radius:3px;margin-right:6px;vertical-align:-1px}}
ul.sav{{list-style:none;display:flex;flex-direction:column;gap:10px}} ul.sav li span{{color:var(--muted);font-size:14px}}
.tag{{font:600 11px 'JetBrains Mono',monospace;color:#070b14;background:var(--a);border-radius:999px;padding:1px 8px;margin-left:6px}}
table{{width:100%;border-collapse:collapse;font-size:13px}} th,td{{text-align:left;padding:7px 8px;border-bottom:1px solid var(--line);vertical-align:top}}
th{{font:600 11px 'JetBrains Mono',monospace;color:var(--muted);letter-spacing:.06em}} td.num,th.num{{text-align:right;font-family:'JetBrains Mono',monospace;white-space:nowrap}}
td small{{display:block;color:var(--muted);font-size:12px;margin-top:2px}}
td.barcell{{width:22%;position:relative}} td.barcell .bar{{top:10px;bottom:auto;height:14px}}
tr.todo td,tr.unk td{{color:var(--muted)}} tr.unk td b{{color:var(--ink)}}
tfoot td{{font-weight:700;border-bottom:none}}
details summary{{cursor:pointer;font:700 16px Outfit,sans-serif}}
.note{{font-size:12px;color:var(--muted)}}
@media (max-width:640px){{.brow{{grid-template-columns:110px 1fr 64px}} td.barcell{{display:none}}}}
</style></head><body>
<header><div class="brand">💸 Cost · {E(TITLE)} · {E(VERSION)}</div>
<div class="links"><a href="review.html">📝 Review</a><a href="player.html">▶️ Player</a><a href="script.html">🎙️ Script</a><a href="ai-studio-feedback.html">🎬 AI Studio</a><a href="broll.html">🎞️ B-roll</a><a href="prerequisites.html">✅ Prereqs</a><a href="comment.html">📌 Comment</a><a href="pipeline.html">🛤️ Pipeline</a><a href="claims.html">🔎 Claims</a><a href="sanity.html">🩺 Sanity</a><a href="SPEC.md" target="_blank">📐 Spec</a><a href="cost.json" target="_blank">🧾 cost.json</a></div></header>
<main>
<div><h1>What this video cost: time and money</h1>
<p class="lead">Every stage, from the research before the repo (time unknown) through the first free draft to the YouTube upload. Money is every fal.ai call priced from its logged characters, seconds or images at fal's live unit prices; time is the agent's working time per stage (from your message to the shipped commit), with the long machine jobs inside it.</p></div>
<div class="tiles">
 <div class="card tile"><div class="k">SPENT{" / CAP" if CAP else ""}</div>{cap_tile}</div>
 <div class="card tile"><div class="k">REPO → YOUTUBE</div><div class="v">{mins(el_total)}</div><div class="s">from repo creation{(" (" + E(created) + " UTC)") if created else ""} to the last stage{("; public " + E(pub) + " UTC") if pub else ""} · research before it: unknown</div></div>
 <div class="card tile"><div class="k">AGENT TIME</div><div class="v">{mins(agent_total)}</div><div class="s">across {sum(len(r["rounds"]) for r in stage_rows)} rounds · your review time {mins(wait_total)}</div></div>
 <div class="card tile"><div class="k">PER FINISHED MINUTE</div><div class="v">{usd(total / (runtime / 60))}</div><div class="s">{runtime / 60:.1f} min video · {len(calls)} fal calls</div></div>
 {prev_tile}
</div>
<div class="card"><h2>Time and money per stage</h2>
<p class="note" style="margin:-4px 0 10px">Clock starts when the GitHub repo was created{(" (" + E(created) + " UTC)") if created else ""}. ELAPSED = time from repo creation to the end of that stage.</p>
<table><thead><tr><th>STAGE</th><th>AGENT TIME</th><th class="num"></th><th class="num">MACHINE</th><th class="num">ELAPSED</th><th class="num">MONEY</th></tr></thead>
<tbody>{st_rows}</tbody>
<tfoot><tr><td>Total (+ unknown research)</td><td></td><td class="num">{mins(agent_total)}</td><td class="num">{mins(sum(r["machine_min"] for r in stage_rows))}</td><td class="num">+{mins(el_total)}</td><td class="num">{usd(sum(r["usd"] for r in stage_rows))}</td></tr></tfoot></table>
<p class="note" style="margin-top:8px">Machine = renders, voice, image and video generation, uploads (part of the agent time). Your review waits between rounds: {", ".join(f'{mins(w["minutes"])} after {E(w["after"])}' + (f' ({E(w["note"])})' if w.get("note") else "") for w in WAITS) or "none yet"}. Hosting on Fly.io auto-stops when idle: ≈ $0.</p></div>
<div class="card"><h2>Where the money went</h2>{cat_rows}</div>
{cmp_card}
{sav_card}
<div class="card"><details><summary>By model (table)</summary><table style="margin-top:10px"><tr><th>CATEGORY</th><th>MODEL</th><th class="num">CALLS</th><th class="num">UNITS</th><th class="num">UNIT PRICE</th><th class="num">COST</th></tr>{tbl_rows}
<tr><td colspan="5"><b>Total</b></td><td class="num"><b>{usd(total)}</b></td></tr></table></details></div>
<div class="card"><details><summary>Every call ({len(calls)})</summary><table style="margin-top:10px"><tr><th>WHEN (UTC)</th><th>MODEL</th><th class="num">UNITS</th><th class="num">UNIT PRICE</th><th class="num">COST</th></tr>{log_rows}</table></details></div>
<p class="note">Generated {data['generated']} by scripts/make_cost.py from perf/fal_calls.jsonl, perf/stages.json and perf/cost_config.json. Prices: fal pricing API, 2026-11-29. Reconcile with the fal.ai dashboard (UTC days).</p>
</main></body></html>"""
(root / "cost.html").write_text(page)
print(f"cost.html · {len(calls)} calls · {usd(total)}" + (f" of {usd(CAP)}" if CAP else "") + f" · agent {mins(agent_total)}")
