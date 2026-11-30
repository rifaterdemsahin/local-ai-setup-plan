"""Pipeline page: every step from research to the A/B test, what is done and what remains, with links.
Status comes from the files each step produces (so it can't drift), plus perf/pipeline_status.json for the Studio-only steps.

  python3 scripts/make_pipeline.py    # → pipeline.html (generated; never hand-edit). build_composition.py runs it too.
"""
import datetime, glob, html, json, pathlib

root = pathlib.Path(__file__).resolve().parent.parent
load = lambda p, d=None: json.load(open(root / p)) if (root / p).exists() else (d if d is not None else {})
ex = lambda p: bool(glob.glob(str(root / p)))
E = html.escape
CFG, VERS, ST = load("perf/cost_config.json"), load("versions.json"), load("perf/stages.json")
CLAIMS, AB, MAN = load("perf/claims.json"), load("perf/ab.json"), load("perf/pipeline_status.json")
COST = load("cost.json")
TITLE = CFG.get("title", root.name)
repo = ST.get("origin", {}).get("repo")
ups = [json.loads(l) for l in (root / "perf/youtube_uploads.jsonl").read_text().splitlines() if l.strip()] if ex("perf/youtube_uploads.jsonl") else []
up = next((u for u in reversed(ups) if u.get("video_id") and "deleted_at" not in u), None)
vid = up["video_id"] if up else None
pub = (up or {}).get("publish_at")
now = datetime.datetime.now(datetime.timezone.utc)
is_public = bool(pub) and now >= datetime.datetime.fromisoformat(pub.replace("Z", "+00:00"))
vers = {v["id"]: v for v in VERS.get("versions", [])}
yt = CLAIMS.get("youtube_check", {})
ncl = len(CLAIMS.get("claims", [])); okcl = sum(c["result"] == "supported" for c in CLAIMS.get("claims", []))
transcript = next(iter(sorted(glob.glob(str(root / "transcripts/*.txt")))), None)
studio = f"https://studio.youtube.com/video/{vid}/edit" if vid else None
L = lambda name, url: (name, url)

# (phase, icon, title, detail, status: done | scheduled | todo | unknown, links [(name, url)], images [url], who)
S = [
 ("Research", "🔭", "Research · reverse response marketing",
  next((x.get("what") for x in ST.get("stages", []) if x.get("n") == 0), None) or "Find videos in my field with outsized audience response; watch them and pick one I can use.",
  "unknown", [tuple(l) for l in next((x.get("links", []) for x in ST.get("stages", []) if x.get("n") == 0), [])], [], "creator"),
 ("Phase 1 · free", "📁", "Repo + brief", "GitHub repo created; the goal written in the README.", "done" if repo else "todo", [L("GitHub", f"https://github.com/{repo}")] if repo else [], [], "creator"),
 ("Phase 1 · free", "🎧", "Ingest: download + transcribe", "yt-dlp + whisper → word-level transcript.", "done" if transcript else "todo",
  [L("Transcript", "transcripts/" + pathlib.Path(transcript).name)] if transcript else [], [], "agent"),
 ("Phase 1 · free", "🔎", "Reverse-engineer + verify claims", f"Thesis, claims and numbers checked against primary sources; ASR fixes; caveats kept. {okcl}/{ncl} supported.",
  "done" if ncl else "todo", [L("Claims", "claims.html"), L("Spec", "SPEC.md")], [], "agent"),
 ("Phase 1 · free", "✍️", "Script", "vo.json: 16 scenes, 35–60 words each, hook ≤ 12 s, rules, interrupts, recap, CTA.", "done" if ex("scripts/vo.json") else "todo", [L("Script", "FINAL_SCRIPT.md")], [], "agent"),
 ("Phase 1 · free", "🎞️", "Draft rounds (Kokoro voice)", "Compose → QA gate → render → deploy → your notes (where your core message and own learning points come in) → next draft.", "done" if "draft-v2" in vers else ("done" if "draft-v1" in vers else "todo"),
  [L(k, v["mp4"]) for k, v in vers.items() if k.startswith("draft-v") and k in ("draft-v1", "draft-v2")] + [L("Review tool", "review.html")], [], "agent + creator"),
 ("Gate", "💳", "Spend gate", f"Cap approved: ${CFG.get('cap', 0):.0f}; live prices checked; estimate given." if CFG.get("cap") else "Waiting for a budget and a key.",
  "done" if CFG.get("cap") else "todo", [L("Cost", "cost.html")], [], "creator"),
 ("Phase 2 · paid", "🎙️", "ElevenLabs voice + word timings", "One pass, exact word cues.", "done" if ex("assets/vo-*.words.json") else "todo", [], [], "agent"),
 ("Phase 2 · paid", "🖼️", "Keyframe stills (locked before video)", "nano-banana-2, checked before any Kling call.", "done" if ex("assets/media/*.png") else "todo", [],
  [f"assets/media/{pathlib.Path(p).name}" for p in sorted(glob.glob(str(root / "assets/media/s*.png")))], "agent"),
 ("Phase 2 · paid", "🎬", "Motion clips", "Kling 5 s on the scenes that benefit, free extension; one clip reused.", "done" if ex("assets/media/*.kling.mp4") else "todo",
  [L(pathlib.Path(p).stem, f"assets/media/{pathlib.Path(p).name}") for p in sorted(glob.glob(str(root / "assets/media/s??.mp4")))], [], "agent"),
 ("Phase 2 · paid", "🎵", "Music", "One track sized to the edit.", "done" if ex("assets/music.mp3") else "todo", [L("music.mp3", "assets/music.mp3")] if ex("assets/music.mp3") else [], [], "agent"),
 ("Phase 2 · paid", "🧪", "Paid draft + polish review", "Render, QA, your polish notes.", "done" if "draft-v3" in vers else "todo", [L("draft-v3", vers["draft-v3"]["mp4"])] if "draft-v3" in vers else [], [], "agent + creator"),
 ("Delivery", "📦", "Delivery render", "1080p, H.264 + AAC, ≈ −22 dB.", "done" if ex("renders/final.mp4") else "todo", [L("final.mp4", "renders/final.mp4")] if ex("renders/final.mp4") else [], [], "agent"),
 ("Delivery", "💬", "Captions + thumbnail + metadata", "Captions from word timings; free thumbnail; title, chapters, sources, credits, AI disclosure.",
  "done" if ex("captions/en.srt") and ex("youtube.json") else "todo", [L("Captions", "captions/en.srt"), L("Thumbnail", "renders/thumb.png")], [], "agent"),
 ("Release", "📺", "YouTube upload (private)" + (", scheduled" if pub else ""), (f"Goes public {pub.replace('T', ' ').replace('Z', ' UTC')}." if pub else "Uploaded private."),
  "done" if vid else "todo", [L("YouTube", f"https://youtu.be/{vid}"), L("Studio", studio)] if vid else [], [], "agent"),
 ("Release", "©️", "YouTube copyright claims check", "; ".join(yt.get("studio_says", [])[:1]) or "Check Studio → Claims after upload.",
  "done" if yt.get("result") == "pass" else "todo", [L("Claims page", "claims.html")] + ([L("Studio claims", f"https://studio.youtube.com/video/{vid}/claims")] if vid else []), [], "agent"),
 ("Release", "🤖", "Tick “Altered or synthetic content”", ("Studio shows “AI use: Yes” (label added)." if MAN.get("synthetic_content_ticked") else "The API doesn't confirm it: set Yes in Studio → Details → Show more → AI use."), "done" if MAN.get("synthetic_content_ticked") else "todo",
  [L("Studio", studio)] if studio else [], [], "creator"),
 ("Release", "📌", "Pinned comment ready (+ Paste & Pin on YouTube)", ("Pinned on YouTube." if MAN.get("pinned_comment_done") else "3 ready-to-copy variants on /comment.html (Skool link + 4 rules question). YouTube API blocks pinning/private comments: click Copy & Open YouTube → Paste → ⋮ → Pin."),
  "done" if ex("comment.html") else "todo", [L("Pinned Comment Kit", "comment.html")] + ([L("Watch Page", f"https://youtu.be/{vid}")] if vid else []), [], "agent + creator"),
 ("A/B test", "🧪", "A/B kit ready: 3 thumbnails + 3 titles", "1280×720 JPGs under 2 MB, free (keyframes already paid for).", "done" if ex("renders/ab/thumb-C.jpg") and AB else "todo",
  [L("A/B guide", "docs/AB_TEST.md")], [f"renders/ab/thumb-{t['id']}.jpg" for t in AB.get("thumbnails", [])], "agent"),
 ("A/B test", "📤", "Upload the variants to Test & Compare",
  ("Needs a fix: " + "; ".join(MAN["ab_issues"]) + ". " if MAN.get("ab_issues") else ("Uploaded in Studio. " if MAN.get("ab_test_started") else "Studio → Details → Thumbnail → Test & Compare (and Title) → upload A, B, C. "))
  + (f"Studio says: Ineligible ({MAN['ab_eligibility']}), so it starts when the video goes public. " if MAN.get("ab_eligibility") else "")
  + (f"Checked {MAN['ab_checked_at'].replace('T', ' ').replace('Z', ' UTC')} (scripts/check_ab.py)." if MAN.get("ab_checked_at") else "No API: a Studio step."),
  "warn" if MAN.get("ab_issues") else ("done" if MAN.get("ab_test_started") else "todo"), [L("Studio", studio), L("A/B guide", "docs/AB_TEST.md")] if studio else [], [], "creator"),
 ("Launch", "🚀", "Goes public", f"Scheduled for {pub.replace('T', ' ').replace('Z', ' UTC')}." if pub else "Not scheduled.", "done" if is_public else ("scheduled" if pub else "todo"),
  [L("YouTube", f"https://youtu.be/{vid}")] if vid else [], [], "YouTube"),
 ("After launch", "🏆", "Apply the A/B winner + log it", "After YouTube picks a winner (days to ~2 weeks): keep it, log it in FEEDBACK.md, reuse the angle next video.",
  "done" if MAN.get("ab_winner_applied") else "todo", [L("Feedback log", "FEEDBACK.md")], [], "creator"),
]
done = sum(s[4] in ("done", "unknown") for s in S); total = len(S)
ICO = {"done": "✓", "scheduled": "◷", "todo": "○", "unknown": "?", "warn": "!"}
nodes, phase = [], None
for i, (ph, ic, t, d, st, links, imgs, who) in enumerate(S):
    if ph != phase:
        nodes.append(f'<div class="phase">{E(ph)}</div>'); phase = ph
    lk = "".join(f'<a href="{E(u)}" target="_blank" rel="noopener">{E(n)}</a>' for n, u in links if u)
    im = "".join(f'<a href="{E(u)}" target="_blank"><img src="{E(u)}" alt="" loading="lazy"></a>' for u in imgs)
    tag = {"done": "DONE", "scheduled": "SCHEDULED", "todo": "REMAINING", "unknown": "NOT LOGGED", "warn": "NEEDS FIX"}[st]
    nodes.append(f'<div class="node {st}"><div class="dot">{ICO[st]}</div><div class="body"><div class="top"><span class="ic">{ic}</span><b>{E(t)}</b>'
                 f'<span class="tag">{tag}</span><span class="who">{E(who)}</span></div><p>{E(d)}</p>'
                 + (f'<div class="imgs">{im}</div>' if im else "") + (f'<div class="lk">{lk}</div>' if lk else "") + "</div></div>")
short = {"Research · reverse response marketing": "Research", "Reverse-engineer + verify claims": "Verify claims", "Ingest: download + transcribe": "Ingest",
         "Draft rounds (Kokoro voice)": "Drafts", "ElevenLabs voice + word timings": "Voice", "Keyframe stills (locked before video)": "Stills",
         "Paid draft + polish review": "Paid draft", "Captions + thumbnail + metadata": "Captions + meta", "Tick “Altered or synthetic content”": "AI label",
         "A/B kit ready: 3 thumbnails + 3 titles": "A/B kit", "Upload the variants to Test & Compare": "A/B upload", "YouTube copyright claims check": "Copyright",
         "Apply the A/B winner + log it": "A/B winner", "Delivery render": "Final render", "Motion clips": "Clips"}
groups, cur = [], None
for ph, ic, t, d, st, links, imgs, who in S:
    if ph != cur:
        groups.append((ph, [])); cur = ph
    t2 = short.get(t, t.split(" (")[0].split(":")[0])
    href = next((u for n, u in links if u), None)
    inner = f'<span class="cdot">{ICO[st]}</span><span class="cic">{ic}</span><span class="ct">{E(t2)}</span>'
    groups[-1][1].append(f'<a class="cnode {st}" title="{E(t)}: {E(d)}"' + (f' href="{E(href)}" target="_blank" rel="noopener"' if href else "") + f'>{inner}</a>')
compact = "".join(f'<div class="cgrp"><div class="cph">{E(ph)}</div><div class="crow">{"".join(items)}</div></div>' for ph, items in groups)
ab = ""
if AB:
    th = "".join(f'<figure><img src="{E(t["file"])}" alt="Thumbnail {E(t["id"])}"><figcaption><b>{E(t["id"])}{" · default" if t.get("default") else ""}</b> {E(t["angle"])}<small>{E(t["hypothesis"])}</small>'
                 f'<a href="{E(t["file"])}?dl=thumb-{E(t["id"])}.jpg">⬇ Download</a></figcaption></figure>' for t in AB.get("thumbnails", []))
    ti = "".join(f'<li><span>{E(t["title"])}</span>{" <em>current</em>" if t.get("current") else ""}<button data-t="{E(t["title"])}">📋 Copy</button></li>' for t in AB.get("titles", []))
    ab = (f'<div class="card" id="ab"><h2>🧪 A/B test kit: {"started" if MAN.get("ab_test_started") else "ready to upload"}</h2><div class="thumbs">{th}</div>'
          f'<h3>Alternative titles</h3><ol class="titles">{ti}</ol><p class="note">{E(AB.get("pairings", ""))}</p><p class="note">{E(AB.get("how", ""))}</p>'
          + (f'<p style="margin-top:10px"><a class="btn" href="{E(studio)}" target="_blank" rel="noopener">Open the video in YouTube Studio ↗</a></p>' if studio else "") + "</div>")

page = f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>🛤️ Pipeline · {E(TITLE)}</title>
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
main{{max-width:1000px;margin:0 auto;padding:24px 20px 60px;display:flex;flex-direction:column;gap:20px}}
h1{{font:800 30px Outfit,sans-serif}} h2{{font:700 18px Outfit,sans-serif;margin-bottom:12px}} h3{{font:700 15px Outfit,sans-serif;margin:16px 0 8px}}
.lead{{color:var(--muted);font-size:15px}}
.card{{background:var(--panel);border:1px solid var(--line);border-radius:14px;padding:18px 20px}}
.prog{{display:flex;align-items:center;gap:14px}} .prog .bar{{flex:1;height:12px;border-radius:6px;background:rgba(255,255,255,.08);overflow:hidden}}
.prog .bar span{{display:block;height:100%;background:var(--teal)}} .prog b{{font:800 22px Outfit,sans-serif}}
.legend{{display:flex;gap:16px;flex-wrap:wrap;font-size:12px;color:var(--muted);margin-top:10px}}
.pipe{{position:relative;padding-left:8px}}
.phase{{font:600 11px 'JetBrains Mono',monospace;letter-spacing:.1em;color:var(--muted);text-transform:uppercase;margin:18px 0 6px 52px}}
.node{{position:relative;display:flex;gap:16px;padding:0 0 12px}}
.node::before{{content:"";position:absolute;left:17px;top:36px;bottom:-4px;width:2px;background:var(--line)}}
.node.done::before{{background:var(--teal)}}
.dot{{flex:0 0 36px;height:36px;border-radius:50%;display:flex;align-items:center;justify-content:center;font:700 16px Inter,sans-serif;border:2px solid var(--line);background:var(--bg);z-index:1}}
.done .dot{{background:var(--teal);border-color:var(--teal);color:#070b14}}
.scheduled .dot{{border-color:var(--amber);color:var(--amber)}}
.todo .dot{{border-color:var(--orange);color:var(--orange)}}
.unknown .dot{{border-style:dashed;color:var(--muted)}}
.body{{flex:1;background:var(--panel);border:1px solid var(--line);border-radius:12px;padding:10px 14px}}
.warn .dot{{background:var(--orange);border-color:var(--orange);color:#070b14}} .warn .body{{border-color:var(--orange);box-shadow:0 0 0 1px var(--orange)}} .warn .tag{{color:#070b14;background:var(--orange);border-color:var(--orange)}}
.viewbar{{display:flex;gap:8px;align-items:center;font:600 11px 'JetBrains Mono',monospace;color:var(--muted)}}
.viewbar button{{font:600 12px 'JetBrains Mono',monospace;background:rgba(255,255,255,.05);color:var(--ink);border:1px solid rgba(255,255,255,.14);border-radius:8px;padding:6px 12px;cursor:pointer}}
.viewbar button.on{{background:var(--teal);color:#070b14;border-color:var(--teal)}}
.compact{{display:flex;flex-wrap:wrap;gap:10px;padding:4px 2px 14px}}
.compact[hidden]{{display:none}} .pipe[hidden]{{display:none}}
.cgrp{{flex:0 0 auto;background:var(--panel);border:1px solid var(--line);border-radius:12px;padding:10px 12px}}
.cph{{font:600 10px 'JetBrains Mono',monospace;letter-spacing:.08em;color:var(--muted);text-transform:uppercase;margin-bottom:8px;white-space:nowrap}}
.crow{{display:flex;align-items:flex-start;gap:0}}
.cnode{{position:relative;display:flex;flex-direction:column;align-items:center;gap:4px;width:84px;text-decoration:none;color:var(--ink)}}
.cnode+.cnode::before{{content:"";position:absolute;top:14px;right:calc(50% + 15px);width:calc(100% - 30px);height:2px;background:var(--line)}}
.cnode.done+.cnode::before,.cnode.done+.cnode.done::before{{background:var(--teal)}}
.cdot{{width:28px;height:28px;border-radius:50%;display:flex;align-items:center;justify-content:center;font:700 13px Inter,sans-serif;border:2px solid var(--line);background:var(--bg);z-index:1}}
.cnode.done .cdot{{background:var(--teal);border-color:var(--teal);color:#070b14}} .cnode.todo .cdot{{border-color:var(--orange);color:var(--orange)}}
.cnode.warn .cdot{{background:var(--orange);border-color:var(--orange);color:#070b14}} .cnode.scheduled .cdot{{border-color:var(--amber);color:var(--amber)}} .cnode.unknown .cdot{{border-style:dashed;color:var(--muted)}}
.cic{{font-size:15px;line-height:1}} .ct{{font:600 11px Inter,sans-serif;text-align:center;line-height:1.2}}
.cnode.todo .ct,.cnode.warn .ct{{color:var(--orange)}} .cnode:hover .ct{{text-decoration:underline}}
.todo .body{{border-color:rgba(229,71,14,.55)}} .scheduled .body{{border-color:rgba(242,193,78,.5)}}
.top{{display:flex;align-items:center;gap:8px;flex-wrap:wrap}} .top b{{font:700 15px Outfit,sans-serif}}
.tag{{font:600 10px 'JetBrains Mono',monospace;padding:1px 8px;border-radius:999px;border:1px solid var(--line);color:var(--muted)}}
.done .tag{{color:#070b14;background:var(--teal);border-color:var(--teal)}} .todo .tag{{color:var(--orange);border-color:var(--orange)}} .scheduled .tag{{color:var(--amber);border-color:var(--amber)}}
.who{{margin-left:auto;font:500 11px 'JetBrains Mono',monospace;color:var(--muted)}}
.body p{{font-size:13px;color:var(--muted);margin-top:3px}}
.lk{{display:flex;gap:6px;flex-wrap:wrap;margin-top:8px}} .lk a{{font:500 11px 'JetBrains Mono',monospace;color:var(--teal);text-decoration:none;border:1px solid var(--border);border-radius:6px;padding:2px 8px}}
.imgs{{display:flex;gap:8px;margin-top:8px;flex-wrap:wrap}} .imgs img{{height:72px;border-radius:6px;border:1px solid var(--line)}}
.thumbs{{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:14px}}
figure img{{width:100%;border-radius:10px;border:1px solid var(--line);display:block}}
figcaption{{font-size:13px;margin-top:6px}} figcaption small{{display:block;color:var(--muted)}} figcaption a{{font:500 11px 'JetBrains Mono',monospace;color:var(--teal)}}
ol.titles{{margin-left:20px;display:flex;flex-direction:column;gap:6px}} ol.titles li span{{font-weight:600}} ol.titles em{{font-size:11px;color:var(--teal);margin-left:6px;font-style:normal}}
ol.titles button{{margin-left:8px;font:600 11px 'JetBrains Mono',monospace;background:rgba(255,255,255,.06);color:var(--ink);border:1px solid rgba(255,255,255,.14);border-radius:6px;padding:2px 8px;cursor:pointer}}
.btn{{display:inline-block;color:#070b14;background:var(--teal);text-decoration:none;font:600 12px 'JetBrains Mono',monospace;padding:8px 14px;border-radius:8px}}
.note{{font-size:12px;color:var(--muted);margin-top:8px}}
</style></head><body>
<header><div class="brand">🛤️ Pipeline · {E(TITLE)}</div>
<div class="links"><a href="review.html">📝 Review</a><a href="player.html">▶️ Player</a><a href="script.html">🎙️ Script</a><a href="ai-studio-feedback.html">🎬 AI Studio</a><a href="broll.html">🎞️ B-roll</a><a href="prerequisites.html">✅ Prereqs</a><a href="comment.html">📌 Comment</a><a class="on" href="pipeline.html">🛤️ Pipeline</a><a href="claims.html">🔎 Claims</a><a href="sanity.html">🩺 Sanity</a><a href="cost.html">💸 Cost</a><a href="SPEC.md" target="_blank">📐 Spec</a></div></header>
<main>
<div><h1>From research to A/B test: what's done, what's left</h1>
<p class="lead">Each step's status comes from the files it produces, so it can't drift; the Studio-only steps are ticked in perf/pipeline_status.json.{f' Spend so far ${COST.get("total", 0):.2f}.' if COST else ''}</p></div>
<div class="card"><div class="prog"><b>{done} / {total}</b><div class="bar"><span style="width:{done / total * 100:.0f}%"></span></div><span class="note" style="margin:0">steps done</span></div>
<div class="legend"><span>✓ done</span><span>◷ scheduled</span><span>○ remaining</span><span>! needs fix</span><span>? not logged (research before the repo)</span></div></div>
<div class="viewbar"><span>View</span><button id="vV" class="on">↕ Vertical · detailed</button><button id="vH">↔ Horizontal · compact</button></div>
<div class="pipe" id="pipeV">{"".join(nodes)}</div>
<div class="compact" id="pipeH" hidden>{compact}</div>
{ab}
<p class="note">Generated {now.strftime('%Y-%m-%d %H:%M UTC')} by scripts/make_pipeline.py (the build runs it).</p>
</main>
<script>
const setView = h => {{ document.getElementById("pipeV").hidden = h; document.getElementById("pipeH").hidden = !h;
  document.getElementById("vV").classList.toggle("on", !h); document.getElementById("vH").classList.toggle("on", h); localStorage.setItem("pipelineView", h ? "h" : "v"); }};
document.getElementById("vV").onclick = () => setView(false); document.getElementById("vH").onclick = () => setView(true);
setView(new URLSearchParams(location.search).get("view") === "compact" || localStorage.getItem("pipelineView") === "h");
document.querySelectorAll("ol.titles button").forEach(b => b.onclick = async () => {{ try {{ await navigator.clipboard.writeText(b.dataset.t); b.textContent = "✓ Copied"; }} catch {{ b.textContent = "Copy failed"; }} }});</script>
</body></html>"""
(root / "pipeline.html").write_text(page)
print(f"pipeline.html · {done}/{total} done · needs fix: " + (", ".join(s[2] for s in S if s[4] == "warn") or "none") + " · remaining: " + ", ".join(s[2] for s in S if s[4] in ("todo", "scheduled")))
