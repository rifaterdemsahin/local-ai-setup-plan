"""Spec page (/spec.html): MASTER_SPEC.md (the house style + process) and SPEC.md (this video) as one readable page,
with a contents sidebar, search box and a reading width tuned for long text.

  python3 scripts/make_spec.py   # needs pandoc (brew install pandoc); falls back to <pre> if missing
"""
import html, json, pathlib, shutil, subprocess

root = pathlib.Path(__file__).resolve().parent.parent
E = html.escape
CFG = json.load(open(root / "perf/cost_config.json")) if (root / "perf/cost_config.json").exists() else {}
TITLE = CFG.get("title", root.name)

def render(md, prefix):
    if not md.exists():
        return "", ""
    if shutil.which("pandoc"):
        body = subprocess.run(["pandoc", "-f", "gfm", "-t", "html", "--id-prefix", prefix, str(md)], capture_output=True, text=True).stdout
        toc = subprocess.run(["pandoc", "-f", "gfm", "-t", "html", "--toc", "--toc-depth=2", "-s", "--id-prefix", prefix, "--template", str(tpl), str(md)],
                             capture_output=True, text=True).stdout
        return body, toc
    return f"<pre>{E(md.read_text())}</pre>", ""

tpl = root / ".hyperframes/spec-toc.tpl"
tpl.parent.mkdir(exist_ok=True)
tpl.write_text("$toc$")
master, mtoc = render(root / "MASTER_SPEC.md", "m-")
video, vtoc = render(root / "SPEC.md", "v-")

# HyperFrames treats any .html containing the composition attribute as a second root: escape the hyphen (renders the same).
master, video = (x.replace("data-composition-id", "data&#45;composition&#45;id") for x in (master, video))
page = f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>📐 Spec · {E(TITLE)}</title>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@500;600&family=Outfit:wght@700;800&display=swap" rel="stylesheet">
<style>
:root{{--bg:#F6F3EC;--paper:#FFFFFF;--ink:#14202B;--muted:#5F6A7D;--line:rgba(14,22,38,.12);--teal:#08897C;--orange:#C2410C;--dark:#0e1626}}
*{{box-sizing:border-box}}
body{{margin:0;background:var(--bg);color:var(--ink);font:400 18px/1.7 Inter,system-ui,sans-serif}}
header{{display:flex;justify-content:space-between;align-items:center;gap:12px;padding:10px 20px;background:rgba(14,22,38,.96);color:#eaf2f5;border-bottom:1px solid rgba(11,181,164,.25);flex-wrap:wrap;position:sticky;top:0;z-index:5}}
.brand{{font:800 16px Outfit,sans-serif}}
.links{{display:flex;gap:6px;flex-wrap:wrap}}
.links a{{color:#eaf2f5;text-decoration:none;font:500 12px 'JetBrains Mono',monospace;padding:6px 10px;border-radius:8px;border:1px solid rgba(255,255,255,.12);background:rgba(255,255,255,.04)}}
.links a.on{{border-color:#0bb5a4;background:rgba(11,181,164,.18)}}
.wrap{{display:grid;grid-template-columns:300px minmax(0,1fr);gap:32px;max-width:1240px;margin:0 auto;padding:24px 20px 80px}}
aside{{position:sticky;top:70px;align-self:start;max-height:calc(100vh - 90px);overflow:auto;font-size:14px;line-height:1.45}}
aside input{{width:100%;padding:8px 12px;border:1px solid var(--line);border-radius:10px;font:inherit;margin-bottom:12px;background:var(--paper)}}
.tabs{{display:flex;gap:6px;margin-bottom:12px}}
.tabs button{{flex:1;padding:8px;border-radius:10px;border:1px solid var(--line);background:var(--paper);font:600 13px Inter,sans-serif;cursor:pointer}}
.tabs button.on{{background:var(--teal);color:#fff;border-color:var(--teal)}}
aside ul{{list-style:none;margin:0;padding-left:0}} aside ul ul{{padding-left:14px;border-left:2px solid var(--line);margin:4px 0 8px 4px}}
aside li{{margin:3px 0}} aside a{{color:var(--ink);text-decoration:none}} aside a:hover,aside a.cur{{color:var(--teal);font-weight:600}}
article{{background:var(--paper);border:1px solid var(--line);border-radius:18px;padding:40px 56px;max-width:860px}}
article h1{{font:800 38px/1.2 Outfit,sans-serif;margin:0 0 20px}}
article h2{{font:800 28px/1.25 Outfit,sans-serif;margin:48px 0 12px;padding-top:20px;border-top:2px solid var(--line)}}
article h3{{font:700 21px/1.3 Outfit,sans-serif;margin:30px 0 8px;color:var(--teal)}}
article h4{{font:700 18px Inter,sans-serif;margin:22px 0 6px}}
article p,article li{{max-width:72ch}}
article ul,article ol{{padding-left:24px}} article li{{margin:4px 0}}
article code{{font:500 .86em 'JetBrains Mono',monospace;background:#F1EEE6;padding:1px 6px;border-radius:6px}}
article pre{{background:var(--dark);color:#eaf2f5;border-radius:12px;padding:16px 18px;overflow:auto;font-size:14px;line-height:1.5}}
article pre code{{background:none;padding:0;color:inherit}}
article table{{border-collapse:collapse;width:100%;font-size:15px;margin:14px 0;display:block;overflow:auto}}
article th,article td{{border:1px solid var(--line);padding:8px 10px;text-align:left;vertical-align:top}} article th{{background:#F1EEE6}}
article blockquote{{margin:16px 0;padding:10px 18px;border-left:4px solid var(--orange);background:#FFF6EF;border-radius:0 10px 10px 0}}
article a{{color:var(--teal)}}
.hit{{background:#FFE58A}}
.top{{position:fixed;right:20px;bottom:20px;background:var(--teal);color:#fff;border-radius:999px;padding:10px 16px;text-decoration:none;font-weight:700}}
[hidden]{{display:none!important}}
@media (max-width:900px){{.wrap{{grid-template-columns:1fr}} aside{{position:static;max-height:none}} article{{padding:24px 20px}}}}
</style></head><body>
<header><div class="brand">📐 Spec · {E(TITLE)}</div><div class="links"></div></header>
<div class="wrap">
<aside>
  <div class="tabs"><button class="on" data-t="m">🧭 Master spec</button><button data-t="v">🎬 This video</button></div>
  <input id="q" placeholder="🔍 Search the spec…" autocomplete="off">
  <nav id="toc-m">{mtoc}</nav><nav id="toc-v" hidden>{vtoc}</nav>
  <p style="color:var(--muted);font-size:12px;margin-top:16px">Source: <a href="MASTER_SPEC.md">MASTER_SPEC.md</a> · <a href="SPEC.md">SPEC.md</a><br>Generated by scripts/make_spec.py</p>
</aside>
<main><article id="doc-m">{master}</article><article id="doc-v" hidden>{video}</article></main>
</div>
<a class="top" href="#">↑ Top</a>
<script>
const tabs = document.querySelectorAll(".tabs button");
function show(t) {{
  tabs.forEach(b => b.classList.toggle("on", b.dataset.t === t));
  ["m", "v"].forEach(k => {{ document.getElementById("doc-" + k).hidden = k !== t; document.getElementById("toc-" + k).hidden = k !== t; }});
}}
tabs.forEach(b => b.onclick = () => {{ show(b.dataset.t); history.replaceState(null, "", b.dataset.t === "v" ? "#video" : "#"); }});
if (location.hash === "#video" || location.hash.startsWith("#v-")) show("v");
const q = document.getElementById("q");
q.oninput = () => {{
  const term = q.value.trim().toLowerCase();
  document.querySelectorAll("article:not([hidden]) > *").forEach(el => {{
    el.classList.toggle("hit", !!term && el.textContent.toLowerCase().includes(term));
  }});
  const first = document.querySelector("article:not([hidden]) .hit"); if (first) first.scrollIntoView({{block: "center"}});
}};
const heads = [...document.querySelectorAll("article h2, article h3")];
addEventListener("scroll", () => {{
  let cur = null; for (const h of heads) {{ if (h.offsetParent && h.getBoundingClientRect().top < 120) cur = h.id; }}
  document.querySelectorAll("aside a").forEach(a => a.classList.toggle("cur", a.getAttribute("href") === "#" + cur));
}}, {{passive: true}});
</script></body></html>"""
(root / "spec.html").write_text(page)
print(f"spec.html · master {len(master)//1000} kB · video {len(video)//1000} kB")
