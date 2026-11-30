"""Prerequisites page (/prerequisites.html): everything that must be installed or signed in before (and during) a video
round, with a live status checked on this machine at build time, and step-by-step instructions for the logins that
only the creator can do (Canva via /mcp, Azure, GitHub, Fly, YouTube).

  python3 scripts/make_prereqs.py     # → prerequisites.html + prerequisites.json (generated; build_composition.py runs it)

Never prints account names, emails or secret values: a check only says ✅ ready / ❌ missing / 🙋 manual.
"""
import html, json, os, pathlib, shutil, subprocess, time

root = pathlib.Path(__file__).resolve().parent.parent
E = html.escape
CFG = json.load(open(root / "perf/cost_config.json")) if (root / "perf/cost_config.json").exists() else {}
H = pathlib.Path.home()

def ok_cmd(*cmd, timeout=20):
    try:
        return subprocess.run(list(cmd), capture_output=True, text=True, timeout=timeout).returncode == 0
    except Exception:  # noqa: BLE001
        return False

def has(c):
    return shutil.which(c) is not None

def flux_cached():
    hub = H / ".cache/huggingface/hub"
    return any((hub / d).exists() for d in ("models--black-forest-labs--FLUX.2-klein-4B",))

# (group, emoji, name, why, status-check → True/False/None(manual), how, when)
ITEMS = [
 ("🔐 Logins (creator)", "🎨", "Canva connector (Canva Pro, info@pexabo.com)", "Design-led B-roll overlays and Canva Pro stock, exported as finished designs (§10a).", None,
  ["In Claude Code, type <code>/mcp</code> and press Enter.", "Pick <b>claude.ai Canva</b> from the list.", "Choose <b>Authenticate</b> (or <b>Reconnect</b>). A browser tab opens on Canva.",
   "Sign in with <b>info@pexabo.com</b> and click <b>Allow</b>.", "Back in Claude Code, <code>/mcp</code> shows <b>claude.ai Canva · connected</b>. Then ask: <i>“do the Canva B-roll round”</i>."],
  "before the Canva B-roll round"),
 ("🔐 Logins (creator)", "🗝️", "Azure CLI (Key Vault dp-kv-deliverypilot)", "Every API key (fal, Cloudflare, YouTube tokens) is read from the vault into a session-only env file (§1.4).",
  ok_cmd("az", "account", "show", "--query", "id", "-o", "tsv"), ["Run <code>! az login</code> in Claude Code (the <code>!</code> runs it in this session).", "Pick the Delivery Pilot account in the browser.",
   "Check: <code>az keyvault secret list --vault-name dp-kv-deliverypilot --query \"[].name\" -o tsv</code> lists names (never print values)."], "before any paid stage"),
 ("🔐 Logins (creator)", "🐙", "GitHub CLI", "Push the video into <code>rifaterdemsahin/local-ai-setup-plan</code> (GitHub Pages hosts /video/).", ok_cmd("gh", "auth", "status"),
  ["Run <code>! gh auth login</code> → GitHub.com → SSH → browser.", "Check: <code>gh auth status</code>."], "every round (push)"),
 ("🔐 Logins (creator)", "🪁", "Fly.io (optional)", "Only if the review site also runs on Fly (<code>fly deploy --ha=false</code>).", ok_cmd("fly", "auth", "whoami") if has("fly") else False,
  ["Run <code>! fly auth login</code>.", "First deploy: <code>fly apps create local-ai-vs-claude</code>."], "optional"),
 ("🔐 Logins (creator)", "📺", "YouTube channel token (rifaterdemsahin)", "Private upload at stage 6 (§9b). Token lives in the vault as <code>youtube-token-rifaterdemsahin</code>.", None,
  ["Already minted once per channel: nothing to do unless <code>python3 -I scripts/publish_youtube.py check</code> fails.", "If it fails: <code>uv run --with google-auth-oauthlib python3 scripts/youtube_auth.py</code> and consent as the channel owner."], "stage 6"),
 ("🔐 Logins (creator)", "🌐", "Chrome signed in (YouTube Studio checks)", "Read-only Studio checks (copyright claims, A/B test) run in your own Chrome with the Claude in Chrome extension.", None,
  ["Open Chrome, sign in to YouTube Studio with the channel account.", "Make sure the Claude in Chrome extension is enabled."], "stage 6"),
 ("🛠️ Tools (this machine)", "🎞️", "ffmpeg + ffprobe", "Audio/video conversion, loudness, frames, Ken Burns.", has("ffmpeg") and has("ffprobe"), ["<code>brew install ffmpeg</code>"], "always"),
 ("🛠️ Tools (this machine)", "⬇️", "yt-dlp", "Outlier gate metadata + source audio download.", has("yt-dlp"), ["<code>brew install yt-dlp</code>"], "stage 0–1"),
 ("🛠️ Tools (this machine)", "📝", "Whisper", "Transcribe the source.", has("whisper"), ["<code>brew install openai-whisper</code>"], "stage 1"),
 ("🛠️ Tools (this machine)", "🗣️", "Kokoro TTS venv", "Free draft voice (bm_george).", (H / ".venvs/kokoro/bin/python").exists(),
  ["<code>uv venv ~/.venvs/kokoro --python 3.12 && uv pip install --python ~/.venvs/kokoro/bin/python kokoro-onnx soundfile</code>"], "Phase 1"),
 ("🛠️ Tools (this machine)", "🧩", "HyperFrames skill launcher + Node", "Compose, check, snapshot, render.", has("node") and (H / ".claude/skills/hyperframes/scripts/plugin-cli.mjs").exists(),
  ["Install the HyperFrames skill in Claude Code; run via <code>node ~/.claude/skills/hyperframes/scripts/plugin-cli.mjs</code> (never bare <code>npx hyperframes</code>: it can hang on a prompt)."], "always"),
 ("🛠️ Tools (this machine)", "🖼️", "Local Flux (mflux + FLUX.2-klein-4B cached)", "Restyle licensed photos into original on-brand B-roll, free (§10a).", has("mflux-generate-flux2-edit") and flux_cached(),
  ["<code>uv tool install mflux</code>", "First run downloads FLUX.2-klein-4B (~30 GB) into ~/.cache/huggingface."], "B-roll rounds"),
 ("🛠️ Tools (this machine)", "🐍", "uv + Python 3", "Runs every script in scripts/.", has("uv") and has("python3"), ["<code>brew install uv</code>"], "always"),
 ("🛠️ Tools (this machine)", "🧭", "Google Chrome", "Your default for opening local pages; headless screenshots for QA and thumbnails.", pathlib.Path("/Applications/Google Chrome.app").exists(), ["Install Google Chrome."], "always"),
 ("📏 Gates (before you start)", "🚦", "Outlier gate passed (views ≥ 20× subscribers)", "First-principles check before reverse-engineering anything (§0b stage 0).",
  (json.load(open(root / "perf/source.json")).get("pass") if (root / "perf/source.json").exists() else False),
  ["<code>python3 -I scripts/check_outlier.py &lt;youtube-url&gt;</code> → exit 0 and <code>perf/source.json</code>."], "stage 0"),
 ("📏 Gates (before you start)", "💳", "Spend gate (paid stages only)", "Script, structure and layout locked; budget stated; key loaded from the vault into a session-only env file (§1.2).",
  None, ["Say <i>“go to fal”</i> with a cap, e.g. $4."], "before Phase 2"),
]
items = [dict(group=g, emoji=e, name=n, why=w, status=("manual" if s is None else ("ready" if s else "missing")), how=h, when=wh) for g, e, n, w, s, h, wh in ITEMS]
cnt = {k: sum(i["status"] == k for i in items) for k in ("ready", "missing", "manual")}
BADGE = {"ready": ("✅ READY", "#0bb5a4"), "missing": ("❌ MISSING", "#e5470e"), "manual": ("🙋 DO IT YOURSELF", "#f2c14e")}
groups = []
for g in dict.fromkeys(i["group"] for i in items):
    cards = "".join(f"""<div class="card it {i['status']}"><div class="ih"><span class="em">{i['emoji']}</span><h3>{E(i['name'])}</h3>
<span class="b" style="border-color:{BADGE[i['status']][1]};color:{BADGE[i['status']][1]}">{BADGE[i['status']][0]}</span></div>
<p class="why">{E(i['why'])} <span class="when">⏱️ {E(i['when'])}</span></p><ol>{"".join(f"<li>{s}</li>" for s in i['how'])}</ol></div>""" for i in items if i["group"] == g)
    groups.append(f"<h2>{E(g)}</h2>{cards}")
canva = items[0]
page = f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>✅ Prerequisites · {E(CFG.get("title", root.name))}</title>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@500;600&family=Outfit:wght@700;800&display=swap" rel="stylesheet">
<style>
:root{{--bg:#070b14;--panel:#0e1626;--panel2:#121c30;--line:rgba(255,255,255,.1);--ink:#eaf2f5;--muted:#8fa3b0;--teal:#0bb5a4;--orange:#e5470e;--amber:#f2c14e;--border:rgba(11,181,164,.25)}}
*{{box-sizing:border-box;margin:0;padding:0}} body{{background:var(--bg);color:var(--ink);font-family:Inter,system-ui,sans-serif;line-height:1.5}}
header{{display:flex;justify-content:space-between;align-items:center;gap:12px;padding:10px 20px;background:rgba(14,22,38,.92);border-bottom:1px solid var(--border);flex-wrap:wrap}}
.brand{{font:800 16px Outfit,sans-serif}} .links{{display:flex;gap:8px;flex-wrap:wrap}}
.links a{{color:var(--ink);text-decoration:none;font:500 12px 'JetBrains Mono',monospace;padding:6px 12px;border-radius:8px;border:1px solid rgba(255,255,255,.12);background:rgba(255,255,255,.04)}} .links a.on{{border-color:var(--teal)}}
main{{max-width:1000px;margin:0 auto;padding:24px 20px 60px;display:flex;flex-direction:column;gap:16px}}
h1{{font:800 30px Outfit,sans-serif}} h2{{font:700 20px Outfit,sans-serif;margin-top:12px}} h3{{font:700 17px Outfit,sans-serif}} .lead{{color:var(--muted)}}
.card{{background:var(--panel);border:1px solid var(--line);border-radius:14px;padding:16px 20px}}
.tiles{{display:grid;grid-template-columns:repeat(auto-fit,minmax(170px,1fr));gap:12px}} .tile .k{{font:600 11px 'JetBrains Mono',monospace;color:var(--muted)}} .tile .v{{font:800 30px Outfit,sans-serif}}
.ih{{display:flex;align-items:center;gap:10px;flex-wrap:wrap}} .em{{font-size:24px}}
.b{{margin-left:auto;font:700 11px 'JetBrains Mono',monospace;border:1px solid;border-radius:999px;padding:3px 10px}}
.it.missing{{border-color:var(--orange)}} .it.manual{{border-color:rgba(242,193,78,.5)}}
.why{{font-size:14px;color:var(--muted);margin:8px 0}} .when{{font:600 11px 'JetBrains Mono',monospace;margin-left:6px}}
ol{{margin-left:20px;font-size:14px}} ol li{{margin:4px 0}}
code{{font:500 13px 'JetBrains Mono',monospace;background:var(--panel2);border:1px solid var(--line);border-radius:6px;padding:1px 6px}}
.hero{{border:2px solid var(--amber);background:rgba(242,193,78,.06)}} .hero h2{{margin:0 0 8px}}
.term{{background:#03060d;border:1px solid var(--line);border-radius:10px;padding:14px 16px;font:500 14px/1.7 'JetBrains Mono',monospace;color:#cfe;margin-top:10px}}
.term .p{{color:var(--teal)}} .term .c{{color:var(--muted)}}
.note{{font-size:12px;color:var(--muted)}}
</style></head><body>
<header><div class="brand">✅ Prerequisites · {E(CFG.get("title", root.name))}</div>
<div class="links"><a href="review.html">📝 Review</a><a href="script.html">🎙️ Script</a><a href="ai-studio-feedback.html">🎬 AI Studio</a><a href="broll.html">🎞️ B-roll</a><a class="on" href="prerequisites.html">✅ Prereqs</a><a href="pipeline.html">🛤️ Pipeline</a><a href="claims.html">🔎 Claims</a><a href="sanity.html">🩺 Sanity</a><a href="cost.html">💸 Cost</a></div></header>
<main>
<div><h1>✅ Prerequisites: install, sign in, then start</h1>
<p class="lead">What has to be in place before (and during) a round. Tools are checked live on the build machine; logins only you can do are marked 🙋 with step-by-step instructions. No account names or secret values are shown.</p></div>
<div class="tiles">
 <div class="card tile"><div class="k">✅ READY</div><div class="v">{cnt["ready"]}</div></div>
 <div class="card tile"><div class="k">❌ MISSING</div><div class="v">{cnt["missing"]}</div></div>
 <div class="card tile"><div class="k">🙋 DO IT YOURSELF</div><div class="v">{cnt["manual"]}</div></div>
</div>
<div class="card hero"><h2>🎨 Next up: sign in to Canva with <code>/mcp</code></h2>
<p class="lead">The Canva B-roll round is blocked until the Canva connector is signed in. It takes about 30 seconds:</p>
<div class="term"><span class="p">&gt;</span> /mcp<br><span class="c">  ↳ select “claude.ai Canva” → Authenticate (or Reconnect)</span><br><span class="c">  ↳ browser: sign in with info@pexabo.com → Allow</span><br><span class="p">&gt;</span> /mcp<br><span class="c">  ↳ claude.ai Canva · ✔ connected</span><br><span class="p">&gt;</span> do the Canva B-roll round</div>
<ol style="margin-top:12px">{"".join(f"<li>{s}</li>" for s in canva["how"])}</ol>
<p class="note" style="margin-top:8px">Why /mcp: Claude can't open the sign-in for a claude.ai connector itself. The OAuth consent has to be yours. The Key Vault holds only the Canva app's client ID/secret, not a signed-in session.</p></div>
{"".join(groups)}
<p class="note">Generated by scripts/make_prereqs.py · checked {time.strftime("%Y-%m-%d %H:%M")} on the build machine · raw data: <a href="prerequisites.json" style="color:var(--muted)">prerequisites.json</a></p>
</main></body></html>"""
(root / "prerequisites.html").write_text(page)
(root / "prerequisites.json").write_text(json.dumps({"checked_at": time.strftime("%Y-%m-%dT%H:%M:%S"), "counts": cnt,
    "items": [{k: v for k, v in i.items() if k != "how"} for i in items]}, indent=1, ensure_ascii=False))
print(f"prerequisites.html · {cnt}")
