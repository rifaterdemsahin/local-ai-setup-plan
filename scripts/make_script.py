"""Script review page (/script.html): interactive read-through + scene-by-scene shooting script,
always showing the updated version, what changed, scene-level diff against the previous version,
and an interactive feedback panel (shared with review.html via localStorage) to leave script/voice/fact/general notes.

  python3 scripts/make_script.py      # → script.html (generated; never hand-edit). build_composition.py runs it too.
"""
import html, json, pathlib, re

root = pathlib.Path(__file__).resolve().parent.parent
load = lambda p, d=None: json.load(open(root / p)) if (root / p).exists() else (d if d is not None else {})
E = html.escape

CFG = load("perf/cost_config.json", {})
VERS = load("versions.json", {"current": "draft-v1", "versions": []})
TITLE = CFG.get("title", root.name)
VERSION = VERS.get("current", "draft-v1")
vo = load("scripts/vo.json", [])
sc = load("scenes.json", {"total": 0, "scenes": []})
dur = load("assets/vo.durations.json", {})
eng_info = load("assets/vo.engine.json", {"engine": "kokoro", "voice": "bm_george"})
idx_html = (root / "index.html").read_text() if (root / "index.html").exists() else ""

def tc(t):
    return f"{int(t // 60):02d}:{t % 60:04.1f}"

def strip(s):
    return html.unescape(re.sub(r"<[^>]+>", "", s)).strip()

start_map = {s["id"]: s["start"] for s in sc.get("scenes", [])}
total_words = sum(len(v["text"].split()) for v in vo)

# Enrich current scenes with on-screen headline & kicker from index.html
scenes_data = []
for i, v in enumerate(vo, 1):
    sid = v["id"]
    m = re.search(rf'<section id="{sid}"[^>]*>(.*?)</section>', idx_html, re.S)
    body = m.group(1) if m else ""
    kick = strip(re.search(r'class="kick">(.*?)</div>', body, re.S).group(1)) if 'class="kick"' in body else ""
    head = strip(re.search(r'class="h[^"]*"[^>]*>(.*?)</div>', body, re.S).group(1)) if 'class="h' in body else ""
    if not head and 'class="rule-banner"' in body:
        head = strip(re.search(r'class="rule-banner">(.*?)</div>', body, re.S).group(1))
    dark = f'id="{sid}" class="scene clip dark"' in idx_html
    t0 = start_map.get(sid, 0.0)
    d = dur.get(sid, 0.0)
    scenes_data.append({
        "n": i,
        "id": sid,
        "label": v["label"],
        "visual": v.get("visual", ""),
        "text": v["text"],
        "words": len(v["text"].split()),
        "start": round(t0, 2),
        "end": round(t0 + 0.4 + d, 2),
        "dur": round(d, 1),
        "kick": kick,
        "head": head,
        "dark": dark
    })

page = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>🎙️ Script · {E(TITLE)}</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@500;600&family=Outfit:wght@700;800&family=Courier+Prime:wght@400;700&display=swap" rel="stylesheet">
<style>
  :root{{--bg:#070b14;--panel:#0e1626;--panel2:#121c30;--border:rgba(11,181,164,.25);--teal:#0bb5a4;--orange:#e5470e;--amber:#f2c14e;--ink:#eaf2f5;--muted:#8fa3b0;--line:rgba(255,255,255,.1)}}
  *{{box-sizing:border-box;margin:0;padding:0}}
  html,body{{height:100%;background:var(--bg);color:var(--ink);font-family:Inter,system-ui,sans-serif;line-height:1.5}}
  body{{display:flex;flex-direction:column;height:100vh;overflow:hidden}}
  header{{display:flex;align-items:center;justify-content:space-between;gap:12px;padding:10px 20px;background:rgba(14,22,38,.92);border-bottom:1px solid var(--border);flex-shrink:0;flex-wrap:wrap}}
  .brand{{font:800 16px Outfit,sans-serif;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}}
  .links{{display:flex;gap:8px;flex-wrap:wrap;align-items:center}}
  .links a,.links select{{color:var(--ink);text-decoration:none;font:500 12px 'JetBrains Mono',monospace;padding:6px 12px;border-radius:8px;border:1px solid rgba(255,255,255,.12);background:rgba(255,255,255,.04)}}
  .links a:hover,.links select:hover{{border-color:var(--teal)}}
  .links a.on{{border-color:var(--teal);background:rgba(11,181,164,.12)}}
  main{{flex:1;display:grid;grid-template-columns:minmax(0,1fr) 420px;min-height:0}}
  .left{{display:flex;flex-direction:column;min-height:0;padding:20px 24px 60px;gap:16px;overflow:auto}}
  .top-card{{background:var(--panel);border:1px solid var(--border);border-radius:14px;padding:16px 20px;display:flex;flex-direction:column;gap:10px}}
  .top-row{{display:flex;justify-content:space-between;align-items:center;gap:12px;flex-wrap:wrap}}
  .top-row h1{{font:800 24px Outfit,sans-serif}}
  .meta-pills{{display:flex;gap:8px;flex-wrap:wrap}}
  .pill{{font:600 11px 'JetBrains Mono',monospace;padding:4px 10px;border-radius:999px;background:rgba(255,255,255,.06);border:1px solid var(--line);color:var(--muted)}}
  .pill.tl{{background:rgba(11,181,164,.14);border-color:var(--teal);color:var(--teal)}}
  .pill.or{{background:rgba(229,71,14,.14);border-color:var(--orange);color:var(--orange)}}
  .chg-box{{background:var(--panel2);border-left:4px solid var(--teal);border-radius:10px;padding:10px 14px;font-size:13px}}
  .chg-box b{{color:var(--teal);font-family:'JetBrains Mono',monospace;font-size:12px}}
  .chg-box ul{{margin:6px 0 0 18px;color:var(--ink)}}
  .toolbar{{display:flex;justify-content:space-between;align-items:center;gap:10px;flex-wrap:wrap}}
  .tabs{{display:flex;gap:8px;flex-wrap:wrap}}
  .tab{{font:600 12px 'JetBrains Mono',monospace;padding:7px 14px;border-radius:8px;border:1px solid var(--line);background:var(--panel);color:var(--ink);cursor:pointer}}
  .tab.on{{background:var(--teal);color:#070b14;border-color:var(--teal)}}
  .read-box{{background:var(--panel);border:1px solid var(--line);border-radius:14px;padding:22px 26px;display:flex;flex-direction:column;gap:14px}}
  .read-p{{padding:10px 14px;border-radius:10px;border:1px solid transparent;cursor:pointer;transition:background .15s,border-color .15s;font-size:16px;line-height:1.65}}
  .read-p:hover{{background:var(--panel2);border-color:var(--border)}}
  .read-p.changed{{border-left:4px solid var(--amber);background:rgba(242,193,78,.05)}}
  .read-p .r-head{{display:flex;justify-content:space-between;align-items:center;font:600 11px 'JetBrains Mono',monospace;color:var(--muted);margin-bottom:4px}}
  .read-p .r-head b{{color:var(--teal)}}
  .scenes-box{{display:flex;flex-direction:column;gap:12px}}
  .sc-card{{background:var(--panel);border:1px solid var(--line);border-radius:14px;padding:16px 20px;display:flex;flex-direction:column;gap:10px;transition:border-color .15s}}
  .sc-card:hover{{border-color:var(--border)}}
  .sc-card.changed{{border-left:4px solid var(--amber)}}
  .sc-card.active{{box-shadow:0 0 0 2px var(--teal)}}
  .sc-top{{display:flex;align-items:center;gap:10px;flex-wrap:wrap}}
  .sc-id{{font:700 13px 'JetBrains Mono',monospace;color:#070b14;background:var(--teal);padding:2px 8px;border-radius:6px}}
  .sc-title{{font:700 17px Outfit,sans-serif}}
  .sc-tc{{font:500 12px 'JetBrains Mono',monospace;color:var(--muted)}}
  .sc-tag{{font:600 10px 'JetBrains Mono',monospace;padding:2px 8px;border-radius:999px;border:1px solid var(--line);color:var(--muted)}}
  .sc-tag.chg{{border-color:var(--amber);color:var(--amber);background:rgba(242,193,78,.1)}}
  .sc-acts{{margin-left:auto;display:flex;gap:6px}}
  .btn{{background:rgba(255,255,255,.06);border:1px solid rgba(255,255,255,.14);border-radius:8px;padding:6px 11px;font:600 12px 'JetBrains Mono',monospace;color:var(--ink);cursor:pointer;text-decoration:none;display:inline-flex;align-items:center;gap:4px}}
  .btn:hover{{border-color:var(--teal)}}
  .btn.primary{{background:var(--teal);color:#070b14;border-color:var(--teal)}}
  .btn.danger:hover{{border-color:var(--orange);color:var(--orange)}}
  .sc-onscreen{{font-size:13px;color:var(--muted);background:var(--panel2);padding:8px 12px;border-radius:8px;border:1px solid var(--line)}}
  .sc-onscreen b{{color:var(--ink);font-family:'JetBrains Mono',monospace;font-size:11px}}
  .sc-vo{{font-size:16px;line-height:1.6;color:var(--ink);padding:4px 0}}
  .sc-diff{{font-size:13px;background:rgba(242,193,78,.08);border:1px dashed rgba(242,193,78,.4);border-radius:8px;padding:8px 12px;color:var(--muted)}}
  .sc-diff del{{color:#ff7a7a;text-decoration:line-through}}
  .sc-diff ins{{color:var(--teal);text-decoration:none;font-weight:600}}
  .sc-notes{{display:flex;flex-direction:column;gap:6px;margin-top:4px}}
  .sc-note-chip{{font-size:12px;background:rgba(11,181,164,.1);border:1px solid var(--border);border-radius:8px;padding:6px 10px;display:flex;justify-content:space-between;align-items:center;gap:8px}}
  /* Feedback sidebar */
  aside{{background:var(--panel);border-left:1px solid var(--border);display:flex;flex-direction:column;min-height:0}}
  .form{{padding:16px;border-bottom:1px solid var(--line);display:flex;flex-direction:column;gap:10px}}
  .form-top{{display:flex;gap:8px;align-items:center;flex-wrap:wrap}}
  .stamp{{font:600 13px 'JetBrains Mono',monospace;color:#070b14;background:var(--teal);border-radius:6px;padding:4px 8px;white-space:nowrap}}
  .stamp.indep{{background:rgba(255,255,255,.12);color:var(--ink);border:1px dashed var(--teal)}}
  .indep-lbl{{display:inline-flex;align-items:center;gap:5px;font:600 12px 'JetBrains Mono',monospace;color:var(--muted);cursor:pointer;user-select:none;padding:4px 8px;border-radius:6px;border:1px solid var(--line);background:var(--panel2)}}
  select,textarea{{font:inherit;color:var(--ink);background:var(--panel2);border:1px solid var(--line);border-radius:8px;padding:6px 8px;font-size:13px}}
  textarea{{padding:10px;font-size:14px;line-height:1.45;resize:vertical;min-height:92px}}
  textarea:focus,select:focus{{outline:2px solid var(--teal);outline-offset:-1px}}
  .row{{display:flex;gap:8px;flex-wrap:wrap;align-items:center}}
  .list-head{{display:flex;justify-content:space-between;align-items:center;padding:12px 16px 6px;font:600 12px 'JetBrains Mono',monospace;color:var(--muted);letter-spacing:.08em}}
  .list{{flex:1;overflow:auto;padding:4px 12px 12px;display:flex;flex-direction:column;gap:8px}}
  .note{{background:var(--panel2);border:1px solid var(--line);border-left:4px solid var(--teal);border-radius:10px;padding:10px 12px;cursor:pointer}}
  .note:hover{{border-color:var(--teal)}}
  .note .meta{{display:flex;gap:8px;align-items:center;font:600 12px 'JetBrains Mono',monospace;color:var(--muted);margin-bottom:6px}}
  .note .meta .t{{color:var(--teal)}}
  .note .meta .cat{{border:1px solid var(--line);border-radius:999px;padding:1px 8px;font-size:11px}}
  .note .meta .x{{margin-left:auto;display:flex;gap:4px}}
  .note .meta .x button{{background:none;border:none;color:var(--muted);cursor:pointer;font-size:13px;padding:0 4px}}
  .note .txt{{font-size:14px;line-height:1.45;white-space:pre-wrap}}
  .c-visual{{border-left-color:#0bb5a4}}.c-voice{{border-left-color:#7aa2ff}}.c-script{{border-left-color:#f2c14e}}.c-timing{{border-left-color:#e5470e}}.c-fact{{border-left-color:#ff7ab6}}.c-other{{border-left-color:#8fa3b0}}
  .empty{{color:var(--muted);font-size:13px;text-align:center;padding:24px 10px;line-height:1.6}}
  .foot{{padding:12px 16px;border-top:1px solid var(--line);display:flex;gap:8px;flex-wrap:wrap}}
  .toast{{position:fixed;bottom:24px;left:50%;transform:translateX(-50%);background:var(--teal);color:#070b14;font:600 13px 'JetBrains Mono',monospace;padding:10px 16px;border-radius:8px;opacity:0;transition:opacity .2s;pointer-events:none;z-index:100}}
  .toast.show{{opacity:1}}
  details.hist{{background:var(--panel);border:1px solid var(--line);border-radius:12px;padding:10px 14px}}
  details.hist summary{{cursor:pointer;font:700 14px Outfit,sans-serif}}
  details.hist .v{{margin-top:8px;padding-top:8px;border-top:1px solid var(--line);font-size:13px}}
  details.hist .v ul{{margin:4px 0 0 18px}}
  [hidden]{{display:none!important}}
  /* Scene navigation (▲/▼ + arrow keys) */
  .left{{scroll-behavior:smooth}}
  .left:focus{{outline:none}}
  .scnav{{position:fixed;right:440px;bottom:24px;display:flex;flex-direction:column;align-items:center;gap:8px;z-index:50}}
  .scnav button{{width:52px;height:52px;border-radius:50%;border:1px solid var(--teal);background:rgba(14,22,38,.95);color:var(--teal);font-size:20px;cursor:pointer;box-shadow:0 8px 24px rgba(0,0,0,.45);transition:background .15s,transform .1s}}
  .scnav button:hover{{background:var(--teal);color:#070b14}}
  .scnav button:active{{transform:scale(.94)}}
  .scnav button:disabled{{opacity:.3;cursor:default;background:rgba(14,22,38,.95);color:var(--teal)}}
  .scnav .pos{{font:700 12px 'JetBrains Mono',monospace;color:var(--ink);background:rgba(14,22,38,.95);border:1px solid var(--line);border-radius:999px;padding:4px 10px;white-space:nowrap}}
  .scnav .hint{{font:500 10px 'JetBrains Mono',monospace;color:var(--muted)}}
  .read-p.active,.sp-scene.active{{box-shadow:0 0 0 2px var(--teal)}}
  /* Screenplay (classic format: Courier 12pt, sluglines, centred character cues, indented dialogue) */
  .sp-wrap{{display:flex;flex-direction:column;align-items:center;gap:18px}}
  .sp-tools{{display:flex;gap:8px;align-self:stretch;justify-content:flex-end}}
  .sp-page{{background:#fdfcf8;color:#111;width:100%;max-width:816px;padding:72px 72px 72px 108px;border-radius:4px;box-shadow:0 20px 50px rgba(0,0,0,.5);font:16px/1.5 'Courier Prime','Courier New',Courier,monospace}}
  .sp-title{{text-align:center;padding:120px 0 140px}}
  .sp-title h2{{font:700 20px 'Courier Prime','Courier New',monospace;text-transform:uppercase;text-decoration:underline;margin-bottom:28px}}
  .sp-title p{{margin:6px 0}}
  .sp-title .contact{{text-align:left;margin-top:120px;font-size:14px}}
  .sp-scene{{position:relative;padding:4px 8px;margin:0 -8px 8px;border-radius:4px;cursor:pointer}}
  .sp-scene:hover{{background:rgba(11,181,164,.07)}}
  .sp-slug{{font-weight:700;text-transform:uppercase;margin-top:24px;display:flex;justify-content:space-between}}
  .sp-slug .no{{color:#555}}
  .sp-action{{margin-top:16px}}
  .sp-super{{margin-top:16px}}
  .sp-char{{margin-top:16px;margin-left:2.2in;text-transform:uppercase}}
  .sp-paren{{margin-left:1.6in;max-width:2in}}
  .sp-dlg{{margin-left:1in;max-width:3.5in}}
  .sp-trans{{text-align:right;text-transform:uppercase;margin-top:16px}}
  .sp-rev{{position:absolute;right:-40px;top:24px;font-weight:700;color:#b45309}}
  .sp-scene.changed .sp-dlg{{background:rgba(242,193,78,.18)}}
  @media print{{
    header,aside,.top-card,.hist,.toolbar,.scnav,.sp-tools,.toast{{display:none!important}}
    html,body{{height:auto;overflow:visible;background:#fff}} body{{display:block}}
    main{{display:block}} .left{{overflow:visible;padding:0}}
    .sp-page{{box-shadow:none;max-width:none;padding:0}} .sp-title{{page-break-after:always}}
    .sp-scene.active{{box-shadow:none}} .sp-scene.changed .sp-dlg{{background:none}}
  }}
  @media (max-width:980px){{.scnav{{right:16px}}}}
  @media (max-width:980px){{main{{grid-template-columns:1fr;overflow:auto}}aside{{border-left:none;border-top:1px solid var(--border);min-height:60vh}}body{{overflow:auto;height:auto}}}}
</style>
</head>
<body>
<header>
  <div class="brand">🎙️ Script &amp; Changes · {E(TITLE)}</div>
  <div class="links">
    <select id="vsel" title="Switch version"></select>
    <a href="review.html">📝 Review</a>
    <a href="player.html">▶️ Player</a>
    <a class="on" href="script.html">🎙️ Script</a><a href="ai-studio-feedback.html">🎬 AI Studio</a><a href="broll.html">🎞️ B-roll</a><a href="prerequisites.html">✅ Prereqs</a>
    <a href="comment.html">📌 Comment</a>
    <a href="pipeline.html">🛤️ Pipeline</a>
    <a href="claims.html">🔎 Claims</a><a href="sanity.html">🩺 Sanity</a>
    <a href="cost.html">💸 Cost</a>
    <a href="SPEC.md" target="_blank">📐 Spec</a>
    <a href="FINAL_SCRIPT.md" target="_blank">📄 Raw .md</a>
  </div>
</header>

<main>
  <section class="left" id="leftPane" tabindex="-1">
    <div class="top-card">
      <div class="top-row">
        <h1 id="verTitle">🎙️ Script · {E(VERSION)}</h1>
        <div class="meta-pills">
          <span class="pill tl" id="metaVer">★ {E(VERSION)} (latest)</span>
          <span class="pill" id="metaDur">⏱️ {tc(sc.get("total", 0))}</span>
          <span class="pill" id="metaWords">✍️ {total_words} words ({len(vo)} scenes)</span>
          <span class="pill" id="metaEng">🗣️ {E(eng_info.get("engine", "kokoro"))} · {E(eng_info.get("voice", "bm_george"))}</span>
          <span class="pill or" id="metaDiffCount" hidden>0 scenes changed</span>
        </div>
      </div>
      <div class="chg-box" id="chgBox"></div>
    </div>

    <details class="hist" id="histBox"><summary>🕘 Version history &amp; all changes across drafts</summary><div id="hist"></div></details>

    <div class="toolbar">
      <div class="tabs">
        <button class="tab on" id="tabScenes">🎬 Shooting Script (Scene by Scene)</button>
        <button class="tab" id="tabRead">📖 Clean Read-Through (Narration Only)</button>
        <button class="tab" id="tabPlay">🎞️ Screenplay (Script Only)</button>
        <button class="tab" id="tabChanged" hidden>⚡ Changed Scenes Only</button>
      </div>
      <label class="indep-lbl"><input type="checkbox" id="showDiff" checked> Show word diff vs previous version</label>
    </div>

    <div class="scenes-box" id="scenesView"></div>
    <div class="read-box" id="readView" hidden></div>
    <div class="sp-wrap" id="playView" hidden></div>
  </section>
  <div class="scnav" id="scnav">
    <button id="navUp" title="Previous scene (↑ or K)">▲</button>
    <span class="pos" id="navPos">S01 / 15</span>
    <button id="navDown" title="Next scene (↓ or J)">▼</button>
    <span class="hint">↑ ↓ keys</span>
  </div>

  <aside>
    <div class="form">
      <div class="form-top">
        <span class="stamp" id="formTc">S01 · 00:00.0</span>
        <select id="scenePick" title="Target scene for feedback"></select>
        <label class="indep-lbl" title="Timecode-independent general note"><input type="checkbox" id="noTc"> 🌐 General</label>
      </div>
      <div class="form-top">
        <select id="cat">
          <option value="script" selected>✍️ Script</option>
          <option value="voice">🎙️ Voice</option>
          <option value="visual">🎨 Visual</option>
          <option value="fact">🔎 Fact</option>
          <option value="timing">⏱️ Timing</option>
          <option value="other">💬 Other</option>
        </select>
        <select id="prio">
          <option value="must">Must fix</option>
          <option value="should" selected>Should</option>
          <option value="nice">Nice to have</option>
        </select>
      </div>
      <textarea id="txt" placeholder="Click any scene (or '+ Feedback on SNN') to comment on its narration, visual note, or facts..."></textarea>
      <div class="row">
        <button class="btn primary" id="saveBtn">＋ Add script feedback</button>
        <button class="btn" id="cancelBtn" hidden>Cancel edit</button>
      </div>
    </div>
    <div class="list-head"><span id="count">0 NOTES</span><span>shared with 📝 Review</span></div>
    <div class="list" id="list"></div>
    <div class="foot">
      <button class="btn primary" id="copyBtn">📋 Copy for Claude</button>
      <button class="btn" id="copyPromptBtn" title="Copy full stage prompt with these notes">🗺️ Copy Stage Prompt</button>
      <button class="btn" id="dlBtn">⬇ JSON</button>
      <button class="btn danger" id="clearBtn">Clear</button>
    </div>
  </aside>
</main>
<div class="toast" id="toast"></div>

<script>
const DEFAULT_SCENES = {json.dumps(scenes_data, ensure_ascii=False)};
let VERSION = new URLSearchParams(location.search).get("v") || "{E(VERSION)}";
let V = null, KEY = "", notes = [], curScenes = DEFAULT_SCENES, prevVoMap = {{}};
let editingId = null, selectedSid = "s01", viewMode = "scenes";
const $ = id => document.getElementById(id);
const esc = s => String(s || "").replace(/[&<>"]/g, c => ({{"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}}[c]));
const fmt = t => {{ t = Math.max(0, t || 0); const m = Math.floor(t / 60), s = t - m * 60; return String(m).padStart(2, "0") + ":" + s.toFixed(1).padStart(4, "0"); }};
const toast = m => {{ const el = $("toast"); el.textContent = m; el.classList.add("show"); clearTimeout(toast.t); toast.t = setTimeout(() => el.classList.remove("show"), 1700); }};
const catIcon = {{visual:"🎨", voice:"🎙️", script:"✍️", timing:"⏱️", fact:"🔎", other:"💬"}};
const prioLabel = {{must:"MUST", should:"SHOULD", nice:"NICE"}};

// Simple word-level diff highlighter
function diffText(oldStr, newStr) {{
  if (!oldStr || oldStr === newStr) return "";
  const a = oldStr.split(/(\\s+)/), b = newStr.split(/(\\s+)/);
  if (a.join("") === b.join("")) return "";
  return `<div class="sc-diff"><b>Previous version narration:</b><br><del>${{esc(oldStr)}}</del><br><b>Updated to:</b><br><ins>${{esc(newStr)}}</ins></div>`;
}}

fetch("versions.json").then(r => r.json()).then(async d => {{
  V = d;
  if (!d.versions.some(v => v.id === VERSION)) VERSION = d.current;
  $("vsel").innerHTML = d.versions.map(v => `<option value="${{v.id}}">${{v.id === d.current ? "★ " : ""}}${{v.id}} · ${{v.runtime}}</option>`).join("");
  $("vsel").value = VERSION;
  $("vsel").onchange = e => {{ location.search = "?v=" + e.target.value; }};
  $("hist").innerHTML = d.versions.map(v => `<div class="v"><b>${{esc(v.id)}}${{v.id === d.current ? " (latest)" : ""}}</b> · ${{esc(v.date)}} · ${{esc(v.runtime)}} · <a href="?v=${{encodeURIComponent(v.id)}}" style="color:var(--teal)">open</a><ul>${{v.changes.map(c => `<li>${{esc(c)}}</li>`).join("")}}</ul></div>`).join("");
  await loadVersion();
}}).catch(() => {{
  initScenePicker();
  renderScript();
  renderList();
}});

async function loadVersion() {{
  const idx = V.versions.findIndex(x => x.id === VERSION);
  const v = V.versions[idx] || V.versions[0];
  const prevV = V.versions[idx + 1] || null;
  KEY = "remixEngineReview:" + VERSION;
  notes = JSON.parse(localStorage.getItem(KEY) || "[]");
  $("verTitle").textContent = "🎙️ Script · " + VERSION;
  $("metaVer").textContent = (VERSION === V.current ? "★ " : "") + VERSION + (VERSION === V.current ? " (latest)" : " (older version)");
  $("metaDur").textContent = "⏱️ " + (v.runtime || "");
  $("chgBox").innerHTML = `<b>What changed in ${{esc(VERSION)}} (${{esc(v.date)}}):</b><ul>${{(v.changes || []).map(c => `<li>${{esc(c)}}</li>`).join("")}}</ul>`;

  // Load version's vo & scenes if viewing a specific version
  try {{
    const [scData, voData] = await Promise.all([
      fetch(String(v.scenes).replace(/^\\//, "")).then(r => r.json()),
      fetch(String(v.vo).replace(/^\\//, "")).then(r => r.json())
    ]);
    const stMap = {{}}; (scData.scenes || []).forEach(s => stMap[s.id] = s.start);
    const defMap = {{}}; DEFAULT_SCENES.forEach(s => defMap[s.id] = s);
    curScenes = voData.map((item, i) => {{
      const df = defMap[item.id] || {{}};
      const t0 = stMap[item.id] ?? df.start ?? 0;
      const nx = (scData.scenes && scData.scenes[i + 1]) ? scData.scenes[i + 1].start : (scData.total || df.end || t0 + 20);
      return {{
        n: i + 1, id: item.id, label: item.label, visual: item.visual || df.visual || "",
        text: item.text, words: item.text.split(/\\s+/).filter(Boolean).length,
        start: +t0.toFixed(2), end: +nx.toFixed(2), dur: +(nx - t0).toFixed(1),
        kick: df.kick || "", head: df.head || "", dark: !!df.dark
      }};
    }});
    const wsum = curScenes.reduce((acc, s) => acc + s.words, 0);
    $("metaWords").textContent = `✍️ ${{wsum}} words (${{curScenes.length}} scenes)`;
  }} catch (_) {{
    curScenes = DEFAULT_SCENES;
  }}

  prevVoMap = {{}};
  if (prevV && prevV.vo) {{
    try {{
      const pvo = await fetch(String(prevV.vo).replace(/^\\//, "")).then(r => r.json());
      pvo.forEach(x => prevVoMap[x.id] = x);
    }} catch (_) {{}}
  }}
  const chgCount = curScenes.filter(s => prevVoMap[s.id] && (prevVoMap[s.id].text !== s.text || prevVoMap[s.id].visual !== s.visual)).length;
  if (chgCount > 0) {{
    $("metaDiffCount").hidden = false;
    $("metaDiffCount").textContent = `⚡ ${{chgCount}} scene${{chgCount === 1 ? "" : "s"}} updated vs ${{prevV.id}}`;
    $("tabChanged").hidden = false;
  }} else {{
    $("metaDiffCount").hidden = true;
    $("tabChanged").hidden = true;
  }}
  initScenePicker();
  renderScript();
  renderList();
}}

function initScenePicker() {{
  $("scenePick").innerHTML = curScenes.map(s => `<option value="${{s.id}}">${{s.id.toUpperCase()}} · ${{esc(s.label.slice(0, 36))}}</option>`).join("");
  $("scenePick").value = selectedSid;
  syncStamp();
}}

function syncStamp() {{
  const indep = $("noTc").checked;
  const s = curScenes.find(x => x.id === selectedSid) || curScenes[0] || {{id:"s01", start:0}};
  $("formTc").textContent = indep ? "🌐 GENERAL" : `${{s.id.toUpperCase()}} · ${{fmt(s.start)}}`;
  $("formTc").classList.toggle("indep", indep);
  $("scenePick").disabled = indep;
}}
$("noTc").onchange = syncStamp;
$("scenePick").onchange = e => {{ selectedSid = e.target.value; $("noTc").checked = false; syncStamp(); }};

function pickSceneForFeedback(sid) {{
  selectedSid = sid;
  $("noTc").checked = false;
  $("scenePick").value = sid;
  syncStamp();
  markActive();
  $("txt").focus();
}}

function renderScript() {{
  const showD = $("showDiff").checked;
  const list = viewMode === "changed"
    ? curScenes.filter(s => prevVoMap[s.id] && (prevVoMap[s.id].text !== s.text || prevVoMap[s.id].visual !== s.visual))
    : curScenes;

  $("scenesView").innerHTML = list.map(s => {{
    const pv = prevVoMap[s.id];
    const textChanged = pv && pv.text !== s.text;
    const visChanged = pv && pv.visual !== s.visual;
    const changed = textChanged || visChanged;
    const scNotes = notes.filter(n => !n.noTc && n.scene === s.id);
    return `<div class="sc-card ${{changed ? "changed" : ""}} ${{s.id === selectedSid ? "active" : ""}}" id="card-${{s.id}}" data-sid="${{s.id}}">
      <div class="sc-top">
        <span class="sc-id">${{s.id.toUpperCase()}}</span>
        <span class="sc-title">${{s.n.toString().padStart(2, "0")}} · ${{esc(s.label)}}</span>
        <span class="sc-tc">${{fmt(s.start)}} → ${{fmt(s.end)}} (${{s.dur}}s · ${{s.words}} words)</span>
        <span class="sc-tag">${{s.dark ? "🌑 Dark Cockpit" : "📄 Chart Paper"}}</span>
        ${{changed ? '<span class="sc-tag chg">⚡ UPDATED</span>' : ''}}
        <div class="sc-acts">
          <a class="btn" href="review.html?v=${{encodeURIComponent(VERSION)}}#${{s.id}}" onclick="localStorage.setItem('seekTo','${{s.start}}')" title="Open at this timecode in Review">▶ Review</a>
          <button class="btn primary" data-feed="${{s.id}}">＋ Feedback on ${{s.id.toUpperCase()}}</button>
        </div>
      </div>
      <div class="sc-onscreen">
        ${{s.kick || s.head ? `<div><b>ON SCREEN:</b> ${{esc(s.kick)}} ${{s.head ? "· <em>" + esc(s.head) + "</em>" : ""}}</div>` : ""}}
        ${{s.visual ? `<div style="margin-top:4px"><b>VISUAL NOTE:</b> ${{esc(s.visual)}}</div>` : ""}}
      </div>
      <div class="sc-vo">“${{esc(s.text)}}”</div>
      ${{showD && textChanged ? diffText(pv.text, s.text) : ""}}
      ${{showD && visChanged && !textChanged ? `<div class="sc-diff"><b>Visual updated from:</b> <del>${{esc(pv.visual)}}</del></div>` : ""}}
      ${{scNotes.length ? `<div class="sc-notes">${{scNotes.map(n => `<div class="sc-note-chip"><span><b>${{catIcon[n.cat] || ""}} ${{n.cat.toUpperCase()}} (${{prioLabel[n.prio]}}):</b> ${{esc(n.text)}}</span></div>`).join("")}}</div>` : ""}}
    </div>`;
  }}).join("");

  $("readView").innerHTML = curScenes.map(s => {{
    const pv = prevVoMap[s.id];
    const changed = pv && pv.text !== s.text;
    return `<div class="read-p ${{changed ? "changed" : ""}}" data-sid="${{s.id}}" title="Click to leave feedback on ${{s.id.toUpperCase()}}">
      <div class="r-head"><span><b>${{s.id.toUpperCase()}} · ${{esc(s.label)}}</b> (${{fmt(s.start)}} · ${{s.words}}w)</span><span>${{changed ? "⚡ UPDATED · " : ""}}＋ Click to comment</span></div>
      <div>${{esc(s.text)}}</div>
    </div>`;
  }}).join("");

  renderPlay();
  $("scenesView").querySelectorAll("[data-feed]").forEach(b => b.onclick = e => {{ e.stopPropagation(); pickSceneForFeedback(b.dataset.feed); }});
  $("scenesView").querySelectorAll(".sc-card").forEach(c => c.onclick = e => {{ if (!e.target.closest("a,button")) selectScene(c.dataset.sid, false); }});
  $("readView").querySelectorAll(".read-p").forEach(p => p.onclick = () => pickSceneForFeedback(p.dataset.sid));
  $("playView").querySelectorAll(".sp-scene").forEach(p => p.onclick = () => pickSceneForFeedback(p.dataset.sid));
  markActive();
}}

// ── Screenplay view: classic format (sluglines, SUPER, centred V.O. cue, indented dialogue, transitions)
const SP_TITLE = {json.dumps(TITLE, ensure_ascii=False)};
function spSlug(s) {{ return `INT. ${{s.dark ? "DARK COCKPIT" : "CHART-PAPER STUDIO"}} — ${{s.dark ? "NIGHT" : "DAY"}} (${{s.label}})`; }}
function renderPlay() {{
  const v = (V && V.versions.find(x => x.id === VERSION)) || {{}};
  const body = curScenes.map((s, i) => {{
    const pv = prevVoMap[s.id];
    const changed = pv && (pv.text !== s.text || pv.visual !== s.visual);
    const last = i === curScenes.length - 1;
    return `<div class="sp-scene ${{changed ? "changed" : ""}}" data-sid="${{s.id}}" title="Click to leave feedback on ${{s.id.toUpperCase()}}">
      ${{changed ? '<span class="sp-rev" title="Revised in this version">*</span>' : ""}}
      <div class="sp-slug"><span>${{s.n}}. ${{esc(spSlug(s))}}</span><span class="no">${{s.n}}.</span></div>
      ${{s.visual ? `<div class="sp-action">${{esc(s.visual)}}</div>` : ""}}
      ${{s.head ? `<div class="sp-super">SUPER: “${{esc(s.head)}}”</div>` : ""}}
      <div class="sp-char">NARRATOR (V.O.)</div>
      <div class="sp-paren">(${{fmt(s.start)}})</div>
      <div class="sp-dlg">${{esc(s.text)}}</div>
      <div class="sp-trans">${{last ? "FADE OUT." : "WIPE TO:"}}</div>
    </div>`;
  }}).join("");
  $("playView").innerHTML = `<div class="sp-tools">
      <button class="btn" id="spPrint">🖨️ Print / PDF</button>
      <button class="btn" id="spFountain">⬇ .fountain</button>
      <button class="btn" id="spCopy">📋 Copy text</button>
    </div>
    <div class="sp-page">
      <div class="sp-title">
        <h2>${{esc(SP_TITLE)}}</h2>
        <p>Written by</p><p>Rifat Erdem Şahin</p>
        <p style="margin-top:28px">Based on “How Close Is Local AI To Claude?” by Locally</p>
        <p style="margin-top:28px">${{esc(VERSION)}} · ${{esc(v.date || "")}}</p>
        <div class="contact">Delivery Pilot<br>skool.com/delivery-pilot-8938</div>
      </div>
      <div class="sp-action" style="margin-top:0">FADE IN:</div>
      ${{body}}
      <div style="text-align:center;margin-top:48px">THE END</div>
    </div>`;
  $("spPrint").onclick = e => {{ e.stopPropagation(); window.print(); }};
  $("spCopy").onclick = e => {{ e.stopPropagation(); copyText(toFountain(), "Screenplay copied"); }};
  $("spFountain").onclick = e => {{
    e.stopPropagation();
    const a = document.createElement("a");
    a.href = URL.createObjectURL(new Blob([toFountain()], {{type: "text/plain"}}));
    a.download = `script-${{VERSION}}.fountain`; a.click(); URL.revokeObjectURL(a.href);
  }};
}}
function toFountain() {{
  const out = [`Title: ${{SP_TITLE}}`, "Credit: Written by", "Author: Rifat Erdem Şahin", "Source: Based on “How Close Is Local AI To Claude?” by Locally", `Draft date: ${{VERSION}}`, "", "FADE IN:", ""];
  curScenes.forEach((s, i) => {{
    out.push(`.${{spSlug(s).toUpperCase()}} #${{s.n}}#`, "");
    if (s.visual) out.push(s.visual, "");
    if (s.head) out.push(`SUPER: “${{s.head}}”`, "");
    out.push("NARRATOR (V.O.)", `(${{fmt(s.start)}})`, s.text, "", i === curScenes.length - 1 ? "> FADE OUT." : "WIPE TO:", "");
  }});
  out.push("> THE END <");
  return out.join("\\n");
}}

// ── Scene navigation: ▲/▼ buttons + ↑/↓ (or K/J) keys, works in every view
function curIndex() {{ return Math.max(0, curScenes.findIndex(s => s.id === selectedSid)); }}
function viewEl(sid) {{
  if (viewMode === "read") return $("readView").querySelector(`[data-sid="${{sid}}"]`);
  if (viewMode === "play") return $("playView").querySelector(`[data-sid="${{sid}}"]`);
  return document.getElementById("card-" + sid);
}}
function markActive() {{
  document.querySelectorAll(".sc-card,.read-p,.sp-scene").forEach(el => el.classList.toggle("active", el.dataset.sid === selectedSid));
  const visible = viewMode === "changed" ? curScenes.filter(s => viewEl(s.id)) : curScenes;
  const i = visible.findIndex(s => s.id === selectedSid);
  $("navPos").textContent = `${{selectedSid.toUpperCase()}} / ${{visible.length}}`;
  $("navUp").disabled = i <= 0;
  $("navDown").disabled = i >= visible.length - 1;
}}
function selectScene(sid, scroll = true) {{
  selectedSid = sid; $("noTc").checked = false; $("scenePick").value = sid; syncStamp(); markActive();
  const el = viewEl(sid);
  if (scroll && el) el.scrollIntoView({{behavior: "smooth", block: "center"}});
}}
function step(d) {{
  const visible = curScenes.filter(s => viewEl(s.id));
  if (!visible.length) return;
  let i = visible.findIndex(s => s.id === selectedSid);
  i = i < 0 ? 0 : Math.min(visible.length - 1, Math.max(0, i + d));
  selectScene(visible[i].id);
}}
$("navUp").onclick = () => step(-1);
$("navDown").onclick = () => step(1);
document.addEventListener("keydown", e => {{
  const t = e.target;
  if (t && (t.tagName === "TEXTAREA" || t.tagName === "INPUT" || t.tagName === "SELECT" || t.isContentEditable)) return;
  if (e.metaKey || e.ctrlKey || e.altKey) return;
  if (e.key === "ArrowDown" || e.key === "j" || e.key === "J") {{ e.preventDefault(); step(1); }}
  else if (e.key === "ArrowUp" || e.key === "k" || e.key === "K") {{ e.preventDefault(); step(-1); }}
  else if (e.key === "Home") {{ e.preventDefault(); const v = curScenes.filter(s => viewEl(s.id)); if (v.length) selectScene(v[0].id); }}
  else if (e.key === "End") {{ e.preventDefault(); const v = curScenes.filter(s => viewEl(s.id)); if (v.length) selectScene(v[v.length - 1].id); }}
  else if (e.key === "Enter") {{ e.preventDefault(); pickSceneForFeedback(selectedSid); }}
}});

// ── Tabs (remembered in the URL: ?view=play)
function setView(mode, jump = true) {{
  viewMode = mode;
  [["scenes", "tabScenes"], ["read", "tabRead"], ["play", "tabPlay"], ["changed", "tabChanged"]].forEach(([m, id]) => $(id).classList.toggle("on", m === mode));
  $("scenesView").hidden = !(mode === "scenes" || mode === "changed");
  $("readView").hidden = mode !== "read";
  $("playView").hidden = mode !== "play";
  $("showDiff").parentElement.style.visibility = mode === "play" ? "hidden" : "visible";
  const u = new URL(location.href); u.searchParams.set("view", mode); history.replaceState(null, "", u);
  renderScript();
  if (jump) {{ const el = viewEl(selectedSid); if (el) el.scrollIntoView({{block: "center"}}); }} else $("leftPane").scrollTop = 0;
}}
$("showDiff").onchange = renderScript;
$("tabScenes").onclick = () => setView("scenes");
$("tabRead").onclick = () => setView("read");
$("tabPlay").onclick = () => setView("play");
$("tabChanged").onclick = () => setView("changed");
{{ const m = new URLSearchParams(location.search).get("view"); if (["read", "play", "changed"].includes(m)) setTimeout(() => setView(m, false), 0); }}

function save() {{ localStorage.setItem(KEY, JSON.stringify(notes)); }}
function saveNote() {{
  const text = $("txt").value.trim();
  if (!text) {{ $("txt").focus(); return; }}
  const noTc = $("noTc").checked;
  const s = curScenes.find(x => x.id === selectedSid) || curScenes[0] || {{id:"s01", label:"", start:0}};
  const entry = {{
    noTc,
    t: noTc ? null : +s.start.toFixed(2),
    scene: noTc ? "all" : s.id,
    sceneLabel: noTc ? "General (timecode-independent)" : s.label,
    cat: $("cat").value,
    prio: $("prio").value,
    text
  }};
  if (editingId) {{
    const n = notes.find(x => x.id === editingId);
    if (n) Object.assign(n, entry);
    editingId = null; $("cancelBtn").hidden = true; $("saveBtn").textContent = "＋ Add script feedback";
    toast("Feedback updated");
  }} else {{
    notes.push(Object.assign({{id: Date.now().toString(36), created: new Date().toISOString()}}, entry));
    toast(noTc ? "General feedback added" : `Feedback added on ${{s.id.toUpperCase()}}`);
  }}
  $("txt").value = ""; $("noTc").checked = false; save(); renderList(); renderScript(); syncStamp();
}}
$("saveBtn").onclick = saveNote;
$("cancelBtn").onclick = () => {{ editingId = null; $("txt").value = ""; $("noTc").checked = false; $("cancelBtn").hidden = true; $("saveBtn").textContent = "＋ Add script feedback"; syncStamp(); }};
$("txt").addEventListener("keydown", e => {{ if (e.key === "Enter" && (e.metaKey || e.ctrlKey)) {{ e.preventDefault(); saveNote(); }} }});

function renderList() {{
  notes.sort((a, b) => (a.noTc ? -1 : (a.t || 0)) - (b.noTc ? -1 : (b.t || 0)));
  $("count").textContent = notes.length + (notes.length === 1 ? " NOTE" : " NOTES");
  const list = $("list");
  if (!notes.length) {{
    list.innerHTML = '<div class="empty">No feedback notes yet.<br>Click <b>＋ Feedback on SNN</b> on any scene (or tick <b>🌐 General</b>), type your script or visual change, and press <b>⌘/Ctrl+Enter</b>.<br><br>Notes sync automatically with the <b>📝 Review</b> player.</div>';
    return;
  }}
  list.innerHTML = notes.map(n => `<div class="note c-${{n.cat}}" data-id="${{n.id}}">
    <div class="meta"><span class="t">${{n.noTc ? "🌐 GENERAL" : fmt(n.t)}}</span><span>${{(n.scene || "ALL").toUpperCase()}}</span><span class="cat">${{catIcon[n.cat] || ""}} ${{n.cat}}</span><span class="cat">${{prioLabel[n.prio] || ""}}</span>
    <span class="x"><button data-act="edit" title="Edit">✎</button><button data-act="del" title="Delete">✕</button></span></div>
    <div class="txt">${{esc(n.text)}}</div></div>`).join("");
}}

$("list").addEventListener("click", e => {{
  const card = e.target.closest(".note"); if (!card) return;
  const n = notes.find(x => x.id === card.dataset.id); if (!n) return;
  const act = e.target.dataset.act;
  if (act === "del") {{ notes = notes.filter(x => x !== n); save(); renderList(); renderScript(); toast("Deleted"); return; }}
  if (act === "edit") {{
    editingId = n.id; $("noTc").checked = !!n.noTc; if (!n.noTc && n.scene) selectedSid = n.scene;
    $("scenePick").value = selectedSid; syncStamp(); $("cat").value = n.cat; $("prio").value = n.prio; $("txt").value = n.text;
    $("cancelBtn").hidden = false; $("saveBtn").textContent = "✔ Update feedback"; $("txt").focus(); return;
  }}
  if (!n.noTc && n.scene) {{
    const el = document.getElementById("card-" + n.scene);
    if (el) el.scrollIntoView({{behavior: "smooth", block: "center"}});
    pickSceneForFeedback(n.scene);
  }}
}});

function toMarkdown() {{
  const linesMap = {{}}; curScenes.forEach(s => linesMap[s.id] = s.text);
  const out = [`## Feedback on ${{VERSION}} (${{notes.length}} notes)`, ""];
  notes.forEach((n, i) => {{
    const loc = n.noTc ? `[GENERAL] ALL` : `[${{fmt(n.t)}}] ${{(n.scene || "?").toUpperCase()}}`;
    out.push(`${{i + 1}}. **${{loc}} · ${{n.cat}} · ${{prioLabel[n.prio]}}**: ${{n.text.replace(/\\n+/g, " / ")}}`);
    if (!n.noTc) {{ const line = linesMap[n.scene]; if (line) out.push(`   > scene line: "${{line.slice(0, 140)}}${{line.length > 140 ? "…" : ""}}"`); }}
  }});
  return out.join("\\n");
}}

async function copyText(t, msg) {{
  try {{ await navigator.clipboard.writeText(t); }}
  catch {{ const ta = document.createElement("textarea"); ta.value = t; document.body.appendChild(ta); ta.select(); document.execCommand("copy"); ta.remove(); }}
  toast(msg);
}}
$("copyBtn").onclick = () => {{
  if (!notes.length) return toast("No notes yet");
  copyText(toMarkdown(), "Feedback copied: paste it in the chat");
}};
$("copyPromptBtn").onclick = () => {{
  if (!V || !V.stages) return copyText(toMarkdown(), "Copied");
  const s = V.stages.find(x => x.n === V.stage) || V.stages[0];
  const m = (V.current || "").match(/^(.*?)(\\d+)$/);
  const next = m ? m[1] + (+m[2] + 1) : V.current + "-next";
  const own = notes.length ? toMarkdown() : "[no notes]";
  const p = (s.prompt || "").replaceAll("{{current}}", V.current).replaceAll("{{next}}", next).replaceAll("{{site}}", V.site || location.origin + "/").replaceAll("{{notes}}", own);
  copyText(p, "Stage prompt + notes copied");
}};
$("dlBtn").onclick = () => {{
  const blob = new Blob([JSON.stringify({{version: VERSION, exported: new Date().toISOString(), notes}}, null, 2)], {{type: "application/json"}});
  const a = document.createElement("a"); a.href = URL.createObjectURL(blob); a.download = `script-feedback-${{VERSION}}.json`; a.click(); URL.revokeObjectURL(a.href);
}};
$("clearBtn").onclick = () => {{
  if (!notes.length) return;
  if ($("clearBtn").dataset.armed) {{ notes = []; save(); renderList(); renderScript(); delete $("clearBtn").dataset.armed; $("clearBtn").textContent = "Clear"; toast("Cleared"); }}
  else {{ $("clearBtn").dataset.armed = 1; $("clearBtn").textContent = "Confirm?"; setTimeout(() => {{ delete $("clearBtn").dataset.armed; $("clearBtn").textContent = "Clear"; }}, 2500); }}
}};
</script>
</body>
</html>
"""
(root / "script.html").write_text(page)
print(f"script.html · {VERSION} · {len(vo)} scenes · {total_words} words")
