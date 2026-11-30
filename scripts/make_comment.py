"""Pinned comment page (/comment.html): generates ready-to-paste YouTube pinned comment variants
(engagement question + 4 rules summary + Skool community invite + chapters), attempts to post the top-level
comment via the YouTube Data API v3 (`commentThreads.insert`), and provides a 1-click Copy & Open YouTube
button so the creator can click "Pin" in the YouTube UI (YouTube Data API v3 has no pin endpoint).

  python3 scripts/make_comment.py          # → comment.html + perf/comment.json (build_composition.py runs it too)
  python3 -I scripts/make_comment.py --post # also post the primary comment via YouTube Data API v3
"""
import datetime, glob, html, json, os, pathlib, subprocess, sys, urllib.error, urllib.request

root = pathlib.Path(__file__).resolve().parent.parent
load = lambda p, d=None: json.load(open(root / p)) if (root / p).exists() else (d if d is not None else {})
E = html.escape

CFG = load("perf/cost_config.json", {})
VERS = load("versions.json", {"current": "final"})
YT = load("youtube.json", {})
SC = load("scenes.json", {"scenes": []})
ST = load("perf/stages.json", {})
TITLE = YT.get("title") or CFG.get("title", root.name)
VERSION = VERS.get("current", "final")

ups = [json.loads(l) for l in (root / "perf/youtube_uploads.jsonl").read_text().splitlines() if l.strip()] if (root / "perf/youtube_uploads.jsonl").exists() else []
up = next((u for u in reversed(ups) if u.get("video_id") and "deleted_at" not in u), None)
vid = up["video_id"] if up else None
pub = (up or {}).get("publish_at")

WatchURL = f"https://youtu.be/{vid}" if vid else None
StudioCommentsURL = f"https://studio.youtube.com/video/{vid}/comments" if vid else None
StudioEditURL = f"https://studio.youtube.com/video/{vid}/edit" if vid else None

VARIANTS = [
    {
        "id": "A",
        "name": "Question + 4 Rules + Skool Invite (Recommended Default)",
        "angle": "Drives immediate comment replies by asking viewers to pick 1 of the 4 rules, while placing the free student Skool link right at the top.",
        "text": """💬 Which of the 4 rules are you focusing on before 2027?

1️⃣ Master the Acceleration — ride the $1T+ AI wave instead of fighting it
2️⃣ Build Agency, Not Credentials — shipped agents & real code beat static 4-year degrees
3️⃣ Retool Before the Shock — automate your daily workflow before restructuring hits
4️⃣ Learn to Build & Fix What Breaks — system architecture, debugging & reliability are the moat

🧑‍✈️ Train as a Delivery Pilot (free for students):
👉 Hands-on courses & community on Skool: https://www.skool.com/delivery-pilot-8938
👉 Delivery Pilot blueprints: https://deliverypilot.net

Reply with 1, 2, 3, or 4 below — I read every comment! 👇"""
    },
    {
        "id": "B",
        "name": "Short Punchy Question + Skool Link (Mobile-First)",
        "angle": "Fits above the 'Read more' fold on mobile YouTube apps so the Skool link is clickable without expanding the comment.",
        "text": """⚡ AI is moving fast and raising the bar for everyone: we need to build with AI and learn to fix it when it breaks.

🧑‍✈️ Join our free student courses & community on Skool:
👉 https://www.skool.com/delivery-pilot-8938

💬 Which rule matters most for your career right now — 1 (Acceleration), 2 (Agency), 3 (Retool Early), or 4 (Fix What Breaks)? Tell me below! 👇"""
    },
    {
        "id": "C",
        "name": "Builder Challenge + Core Thesis + Skool",
        "angle": "Targets hands-on builders and engineers who want to transition from surface prompting to system architecture.",
        "text": """🛠️ Surface prompting is a commodity. The highest-paid builders of 2027 will be the ones who design agentic workflows and fix them when they hallucinate or break in production.

🎓 Build real production AI projects with us on Skool (free for students):
👉 https://www.skool.com/delivery-pilot-8938

💬 What is the #1 workflow you are automating this month? Drop it below! 👇"""
    }
]

cfile = root / "perf/comment.json"
cdata = load("perf/comment.json", {})
cdata.update({
    "video_id": vid,
    "watch_url": WatchURL,
    "studio_comments_url": StudioCommentsURL,
    "variants": VARIANTS,
})

if "--post" in sys.argv and vid:
    KV = os.environ.get("KEYVAULT", "dp-kv-deliverypilot")
    TOKEN_SECRET = os.environ.get("YT_TOKEN_SECRET", "youtube-token-rifaterdemsahin")
    r = subprocess.run(["az", "keyvault", "secret", "show", "--vault-name", KV, "--name", TOKEN_SECRET, "--query", "value", "-o", "tsv"], capture_output=True, text=True)
    if r.returncode == 0 and r.stdout.strip():
        j = json.loads(r.stdout.strip())
        form = urllib.parse.urlencode({"client_id": j["client_id"], "client_secret": j["client_secret"], "refresh_token": j["refresh_token"], "grant_type": "refresh_token"}).encode()
        tok_res = json.loads(urllib.request.urlopen(urllib.request.Request(j.get("token_uri", "https://oauth2.googleapis.com/token"), data=form, headers={"Content-Type": "application/x-www-form-urlencoded"})).read())
        access_token = tok_res["access_token"]
        payload = {
            "snippet": {
                "videoId": vid,
                "topLevelComment": {
                    "snippet": {
                        "textOriginal": VARIANTS[0]["text"]
                    }
                }
            }
        }
        try:
            req = urllib.request.Request(
                "https://www.googleapis.com/youtube/v3/commentThreads?part=snippet",
                data=json.dumps(payload).encode(),
                headers={"Authorization": f"Bearer {access_token}", "Content-Type": "application/json"},
                method="POST"
            )
            res = json.loads(urllib.request.urlopen(req, timeout=60).read())
            cid = res.get("id")
            cdata["api_post"] = {
                "status": "posted",
                "comment_id": cid,
                "posted_at": datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds"),
                "variant": "A",
                "note": "Comment posted via YouTube Data API v3. Note: YouTube Data API has no endpoint to pin a comment; click the 3-dot menu (⋮) → Pin on the watch page or in Studio."
            }
            print(f"Posted top-level comment {cid} on {vid}")
        except urllib.error.HTTPError as e:
            err_body = e.read().decode(errors="replace")[:400]
            cdata["api_post"] = {
                "status": "manual_needed",
                "http_code": e.code,
                "checked_at": datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds"),
                "note": f"YouTube API returned HTTP {e.code} (private/scheduled videos often block API commentThreads.insert until public or require manual posting in Studio/Watch page). Use the 1-click Copy button below and paste + pin directly on YouTube.",
                "raw": err_body
            }
            print(f"API comment post returned HTTP {e.code}: {err_body[:160]}")

cfile.parent.mkdir(exist_ok=True)
cfile.write_text(json.dumps(cdata, indent=1, ensure_ascii=False))

api_info = cdata.get("api_post", {})
if api_info.get("status") == "posted":
    status_banner = f"""<div class="card pass">
      <h2>✅ Top-Level Comment Posted via API (ID: <code>{E(api_info.get("comment_id", ""))}</code>) — Ready to Pin!</h2>
      <p>Variant A was automatically posted to <a href="{E(WatchURL)}" target="_blank" rel="noopener">{E(WatchURL)}</a> at {E(api_info.get("posted_at", ""))}.</p>
      <p class="note" style="margin-top:6px">⚠️ <b>Why 1 click is still needed to Pin:</b> The official YouTube Data API v3 does not expose a <code>comments.pin</code> endpoint. Open the video below, click the <b>⋮ (three dots)</b> next to the comment, and select <b>📌 Pin</b>.</p>
      <div class="act-row" style="margin-top:12px">
        <a class="btn primary" href="{E(WatchURL)}" target="_blank" rel="noopener">1. Open Video on YouTube &amp; Click 📌 Pin ↗</a>
        <a class="btn" href="{E(StudioCommentsURL)}" target="_blank" rel="noopener">Open Studio Comments ↗</a>
      </div>
    </div>"""
else:
    reason = api_info.get("note") or "YouTube Data API v3 does not have a pin-comment endpoint (and restricts API comment insertion on private/scheduled videos)."
    status_banner = f"""<div class="card warn">
      <h2>📌 1-Click Copy → Paste &amp; Pin on YouTube</h2>
      <p>{E(reason)}</p>
      <div class="act-row" style="margin-top:12px">
        <button class="btn primary" id="copyOpenBtn">📋 Copy Default Comment &amp; Open YouTube ↗</button>
        {f'<a class="btn" href="{E(WatchURL)}" target="_blank" rel="noopener">Open Watch Page ({E(vid)}) ↗</a>' if WatchURL else ''}
        {f'<a class="btn" href="{E(StudioCommentsURL)}" target="_blank" rel="noopener">Open Studio Comments ↗</a>' if StudioCommentsURL else ''}
      </div>
    </div>"""

cards_html = "".join(f"""<div class="card vcard {'def' if v['id'] == 'A' else ''}" id="var-{v['id']}">
  <div class="vtop">
    <span class="vbadge">VARIANT {E(v['id'])}{' · ★ DEFAULT' if v['id'] == 'A' else ''}</span>
    <b>{E(v['name'])}</b>
    <div class="vbtns">
      <button class="btn primary copy-btn" data-id="{E(v['id'])}">📋 Copy Comment {E(v['id'])}</button>
      {f'<button class="btn copy-open-btn" data-id="{E(v["id"])}">📋 Copy &amp; Open YouTube ↗</button>' if WatchURL else ''}
    </div>
  </div>
  <p class="angle">{E(v['angle'])}</p>
  <textarea class="cbox" id="txt-{E(v['id'])}" rows="{len(v['text'].splitlines()) + 1}">{E(v['text'])}</textarea>
  <div class="vfoot">
    <span>{len(v['text'])} chars · {len(v['text'].split())} words</span>
    <span>Editable before copying · includes <code>https://www.skool.com/delivery-pilot-8938</code></span>
  </div>
</div>""" for v in VARIANTS)

page = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>📌 Pinned Comment · {E(TITLE)}</title>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@500;600&family=Outfit:wght@700;800&display=swap" rel="stylesheet">
<style>
  :root{{--bg:#070b14;--panel:#0e1626;--panel2:#121c30;--line:rgba(255,255,255,.1);--ink:#eaf2f5;--muted:#8fa3b0;--teal:#0bb5a4;--orange:#e5470e;--amber:#f2c14e;--border:rgba(11,181,164,.25)}}
  *{{box-sizing:border-box;margin:0;padding:0}}
  body{{background:var(--bg);color:var(--ink);font-family:Inter,system-ui,sans-serif;line-height:1.5}}
  header{{display:flex;justify-content:space-between;align-items:center;gap:12px;padding:10px 20px;background:rgba(14,22,38,.92);border-bottom:1px solid var(--border);flex-wrap:wrap}}
  .brand{{font:800 16px Outfit,sans-serif}}
  .links{{display:flex;gap:8px;flex-wrap:wrap}}
  .links a{{color:var(--ink);text-decoration:none;font:500 12px 'JetBrains Mono',monospace;padding:6px 12px;border-radius:8px;border:1px solid rgba(255,255,255,.12);background:rgba(255,255,255,.04)}}
  .links a:hover{{border-color:var(--teal)}}
  .links a.on{{border-color:var(--teal);background:rgba(11,181,164,.12)}}
  main{{max-width:1040px;margin:0 auto;padding:24px 20px 60px;display:flex;flex-direction:column;gap:18px}}
  h1{{font:800 30px Outfit,sans-serif}} h2{{font:700 18px Outfit,sans-serif;margin-bottom:8px}}
  .lead{{color:var(--muted);font-size:15px}}
  .card{{background:var(--panel);border:1px solid var(--line);border-radius:14px;padding:18px 20px}}
  .card.pass{{border-color:var(--teal);box-shadow:0 0 0 1px var(--teal)}}
  .card.warn{{border-color:var(--amber)}}
  .card.def{{border-left:4px solid var(--teal)}}
  .card a{{color:var(--teal)}}
  .act-row{{display:flex;gap:10px;flex-wrap:wrap;align-items:center}}
  .btn{{background:rgba(255,255,255,.06);border:1px solid rgba(255,255,255,.14);border-radius:8px;padding:8px 14px;font:600 12px 'JetBrains Mono',monospace;color:var(--ink);cursor:pointer;text-decoration:none;display:inline-flex;align-items:center;gap:6px}}
  .btn:hover{{border-color:var(--teal)}}
  .btn.primary{{background:var(--teal);color:#070b14;border-color:var(--teal);font-weight:700}}
  .vtop{{display:flex;align-items:center;gap:10px;flex-wrap:wrap}}
  .vtop b{{font:700 16px Outfit,sans-serif}}
  .vbadge{{font:600 11px 'JetBrains Mono',monospace;padding:3px 9px;border-radius:999px;background:rgba(11,181,164,.15);color:var(--teal);border:1px solid var(--border)}}
  .vbtns{{margin-left:auto;display:flex;gap:8px;flex-wrap:wrap}}
  .angle{{font-size:13px;color:var(--muted);margin:8px 0 10px}}
  .cbox{{width:100%;background:var(--panel2);color:var(--ink);border:1px solid var(--line);border-radius:10px;padding:14px;font:500 14px/1.55 Inter,sans-serif;resize:vertical}}
  .cbox:focus{{outline:2px solid var(--teal)}}
  .vfoot{{display:flex;justify-content:space-between;font:500 11px 'JetBrains Mono',monospace;color:var(--muted);margin-top:8px;flex-wrap:wrap;gap:8px}}
  .steps{{margin-left:20px;font-size:14px;color:var(--ink);display:flex;flex-direction:column;gap:6px}}
  .note{{font-size:12px;color:var(--muted)}}
  code{{font-family:'JetBrains Mono',monospace;font-size:12px;color:var(--teal)}}
  .toast{{position:fixed;bottom:24px;left:50%;transform:translateX(-50%);background:var(--teal);color:#070b14;font:600 13px 'JetBrains Mono',monospace;padding:10px 16px;border-radius:8px;opacity:0;transition:opacity .2s;pointer-events:none;z-index:100}}
  .toast.show{{opacity:1}}
</style>
</head>
<body>
<header>
  <div class="brand">📌 Pinned Comment · {E(TITLE)}</div>
  <div class="links">
    <a href="review.html">📝 Review</a>
    <a href="player.html">▶️ Player</a>
    <a href="script.html">🎙️ Script</a><a href="ai-studio-feedback.html">🎬 AI Studio</a><a href="broll.html">🎞️ B-roll</a><a href="prerequisites.html">✅ Prereqs</a>
    <a class="on" href="comment.html">📌 Comment</a>
    <a href="pipeline.html">🛤️ Pipeline</a>
    <a href="claims.html">🔎 Claims</a><a href="sanity.html">🩺 Sanity</a>
    <a href="cost.html">💸 Cost</a>
    <a href="SPEC.md" target="_blank">📐 Spec</a>
  </div>
</header>
<main>
  <div>
    <h1>📌 Pinned Comment Kit (Skool CTA + 4 Rules Question)</h1>
    <p class="lead">Every video ships with a pinned comment that repeats the 4 rules, asks an engagement question, and puts the Delivery Pilot Skool link right under the player. Edit any variant below or copy it with one click.</p>
  </div>

  {status_banner}

  <div class="card">
    <h2>How to Pin in 10 Seconds</h2>
    <ol class="steps">
      <li>Click <b>📋 Copy &amp; Open YouTube ↗</b> on Variant A below (or open <a href="{E(WatchURL or '#')}" target="_blank" rel="noopener">{E(WatchURL or 'the YouTube watch page')}</a> while signed into your channel).</li>
      <li>If the comment is already posted at the top, click the <b>⋮ (three dots)</b> next to it → <b>📌 Pin</b>.</li>
      <li>If not yet posted (e.g. while private), paste (<b>⌘V</b>) into the top comment box → click <b>Comment</b> → click <b>⋮ → 📌 Pin</b>.</li>
    </ol>
  </div>

  {cards_html}

  <p class="note">Generated by <code>scripts/make_comment.py</code> (auto-run by <code>build_composition.py</code>) · state saved in <code>perf/comment.json</code>.</p>
</main>
<div class="toast" id="toast"></div>
<script>
const WATCH_URL = {json.dumps(WatchURL)};
const toast = m => {{ const el = document.getElementById("toast"); el.textContent = m; el.classList.add("show"); clearTimeout(toast.t); toast.t = setTimeout(() => el.classList.remove("show"), 1800); }};
async function copyVariant(id, openYt = false) {{
  const el = document.getElementById("txt-" + id);
  const txt = el ? el.value : "";
  try {{ await navigator.clipboard.writeText(txt); }}
  catch {{ if (el) {{ el.select(); document.execCommand("copy"); }} }}
  toast("Copied Variant " + id + (openYt ? " · opening YouTube..." : " to clipboard"));
  if (openYt && WATCH_URL) window.open(WATCH_URL, "_blank");
}}
document.querySelectorAll(".copy-btn").forEach(b => b.onclick = () => copyVariant(b.dataset.id, false));
document.querySelectorAll(".copy-open-btn").forEach(b => b.onclick = () => copyVariant(b.dataset.id, true));
const co = document.getElementById("copyOpenBtn");
if (co) co.onclick = () => copyVariant("A", true);
</script>
</body>
</html>
"""
(root / "comment.html").write_text(page)
print(f"comment.html · video={vid} · {len(VARIANTS)} variants · api={(cdata.get('api_post') or {}).get('status', 'not_posted')}")
