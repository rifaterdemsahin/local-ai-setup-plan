"""Build index.html (HyperFrames root composition) from scripts/vo.json + assets/vo.durations.json.

Each scene's reveals are cued as a fraction of its voiceover length (draft v1: no word-level timing yet).
Re-run after regenerating the voiceover:  python3 scripts/make_vo.py && python3 scripts/build_composition.py
"""
import json, pathlib, re

root = pathlib.Path(__file__).resolve().parent.parent
vo = {s["id"]: s for s in json.load(open(root / "scripts/vo.json"))}
dur = json.load(open(root / "assets/vo.durations.json"))

VO_LEAD = 0.4      # voice starts this long after the scene's cut
GAP = 0.75         # breath between voice lines (0.75 since draft-v10 to stay under the 5-min cap)
OVERLAP = 0.7      # wipe transition overlap
END_HOLD = 2.0
VO_VOL = 0.68 if (root / "assets/music.mp3").exists() else 0.63  # paid mix measured −19.6 dB at 0.9 → 0.68 (−2.4 dB) lands ≈ −22 dB  # Phase 2 with music bed uses 0.9; Phase 1 Kokoro solo uses 0.63 (≈ −22 dB)

# ---------------------------------------------------------------- scenes
# anims: (selector inside scene, kind, fraction of VO, extra)
#   kinds: rise | riseX | pop | fade | draw | grow | growX | count(extra=[to, prefix, suffix, decimals])
import sys
sys.path.insert(0, str(root / "scripts"))
from scenes import S  # noqa: E402

RULES = ["GAP", "SPEED", "BUDGET", "MY PLAN"]

def tracker(rule):
    if not rule:
        return ""
    pills = "".join(f'<span class="pill{" on" if rule == 5 or i + 1 == rule else (" done" if i + 1 < rule else "")}">{i + 1} {n}</span>' for i, n in enumerate(RULES))
    return f'<div class="tracker" data-layout-allow-overlap>{pills}</div>'

# ---------------------------------------------------------------- timing
T, N, D = {}, {}, {}
t = 0.0
for i, s in enumerate(S):
    n = dur[s["id"]]
    T[s["id"]] = round(t, 2)
    N[s["id"]] = n
    last = i == len(S) - 1
    D[s["id"]] = round(VO_LEAD + n + GAP + (END_HOLD if last else OVERLAP), 2)
    t += VO_LEAD + n + GAP
total = round(T[S[-1]["id"]] + D[S[-1]["id"]], 2)


import re as _re
WORDS = {}
for _s in S:
    _f = root / "assets" / f"vo-{_s['id'][1:]}.words.json"
    WORDS[_s["id"]] = json.load(open(_f)) if _f.exists() else []

def _norm(w):
    return _re.sub(r"[^a-z0-9]", "", w.lower())

def cue_time(sid, c):
    """c = fraction of the VO line (float) or 'w:word' / 'w:word#2' (n-th occurrence) → seconds in the scene."""
    if isinstance(c, str) and c.startswith("w:"):
        target, _, nth = c[2:].partition("#")
        nth = int(nth or 1)
        hits = [w for w in WORDS.get(sid, []) if _norm(w["w"]) == _norm(target)]
        if len(hits) >= nth:
            return round(VO_LEAD + hits[nth - 1]["start"], 2)
        if not WORDS.get(sid):   # phase 1 (Kokoro, no timings): estimate from the word's position in the line
            toks = vo[sid]["text"].split()
            idx = [k for k, w in enumerate(toks) if _norm(w) == _norm(target)]
            if len(idx) >= nth:
                return round(VO_LEAD + idx[nth - 1] / len(toks) * N[sid], 2)
        print(f"  ! cue word '{target}' not found in {sid}; using 0.5", flush=True)
        c = 0.5
    return round(VO_LEAD + float(c) * N[sid], 2)

# ---------------------------------------------------------------- html
for _s in S:   # real footage replaces its labelled placeholder
    if _s.get("media") and (root / f"assets/media/{_s['id']}.mp4").exists():
        _s["html"] = re.sub(r'<div class="broll[^"]*"[^>]*>.*?</div>\n?', "", _s["html"], flags=re.S)
        _s["anims"] = [a for a in _s["anims"] if not a[0].startswith(".broll")]
sections, audios = [], []
for i, s in enumerate(S):
    sid = s["id"]
    cls = "scene clip dark" if s["dark"] else "scene clip"
    sections.append(f'<section id="{sid}" class="{cls}" data-start="{T[sid]}" data-duration="{D[sid]}" data-track-index="{i % 2}" data-track-kind="graphics">\n'
                    f'<div class="kick">{s["kick"]}</div>{s["html"].strip()}{tracker(s.get("rule", 0))}\n</section>')
    audios.append(f'<audio id="vo{sid[1:]}" class="clip" src="assets/vo-{sid[1:]}.wav" data-start="{round(T[sid] + VO_LEAD, 2)}" '
                  f'data-duration="{N[sid]}" data-track-index="{20 + i % 2}" data-volume="{VO_VOL}"></audio>')

import subprocess as _sp2
def media_elems(s, i):
    """Root-level hero media for a scene (videos may not nest inside timed sections)."""
    m = s.get("media"); sid = s["id"]
    mp4 = root / f"assets/media/{sid}.mp4"
    if not m or not mp4.exists():
        return ""
    last = root / f"assets/media/{sid}.last.jpg"
    if not last.exists():
        _sp2.run(["ffmpeg", "-v", "error", "-y", "-sseof", "-0.1", "-i", str(mp4), "-frames:v", "1", "-q:v", "3", str(last)], check=True)
    vlen = round(float(_sp2.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(mp4)], capture_output=True, text=True).stdout) - 0.1, 2)
    if m["kind"] == "frame":
        x, y, w, h = m["rect"]
        if m.get("fit") == "contain":   # whole 16:9 frame shrunk into the rect (screen recordings)
            k = w / 1920
            clip = f"transform-origin:0 0;transform:translate({x}px,{y}px) scale({k:.5f});border-radius:{round(28 / k)}px"
        else:                           # full-frame clip shown through a window (abstract footage)
            clip = f"clip-path:inset({y}px {1920 - x - w}px {1080 - y - h}px {x}px round 28px)"
        t0 = round(T[sid] + .6, 2); end = T[sid] + D[sid] - OVERLAP
        vd = min(vlen, round(end - t0, 2))
        out = f'<video id="v{sid}" class="clip media" src="assets/media/{sid}.mp4" data-start="{t0}" data-duration="{vd}" data-track-index="{40 + i % 2}" muted playsinline style="{clip}"></video>'
        if end - (t0 + vd) > .05:
            out += f'\n<div id="h{sid}" class="clip mediahold" data-start="{round(t0 + vd, 2)}" data-duration="{round(end - t0 - vd, 2)}" data-track-index="{42 + i % 2}" style="background-image:url(assets/media/{sid}.last.jpg);{clip}"></div>'
        return out
    t0 = T[sid]; end = T[sid] + D[sid]
    vd = min(vlen, round(D[sid], 2))
    out = f'<video id="v{sid}" class="clip media" src="assets/media/{sid}.mp4" data-start="{t0}" data-duration="{vd}" data-track-index="{40 + i % 2}" muted playsinline></video>'
    if end - (t0 + vd) > .05:
        out += f'\n<div id="h{sid}" class="clip mediahold" data-start="{round(t0 + vd, 2)}" data-duration="{round(end - t0 - vd, 2)}" data-track-index="{42 + i % 2}" style="background-image:url(assets/media/{sid}.last.jpg)"></div>'
    return out

_ordered = []
for i, s in enumerate(S):
    m = media_elems(s, i)
    if m and s["media"]["kind"] == "bg":
        _ordered.insert(max(len(_ordered) - 1, 0), m)   # before the previous scene: hidden under it during the wipe
        _ordered.append(sections[i])
    elif m:
        _ordered.append(sections[i]); _ordered.append(m)  # framed: above its own scene
    else:
        _ordered.append(sections[i])
sections = _ordered

js = []
SFX_FOR = {"pop": ("thud", .32), "count": ("tick", .22), "grow": ("swell", .22), "growX": ("swell", .2), "drain": ("swell", .2)}
sfx_events = []  # (abs time, name, volume)
for i, s in enumerate(S):
    sid = s["id"]
    if i > 0:
        sfx_events.append((T[sid], "whoosh", .18))
    if 'class="rule-banner"' in s["html"] or "rule_banner" in s["html"]:
        sfx_events.append((T[sid] + .5, "chime", .3))
    if sid == S[-1]["id"]:
        sfx_events.append((T[sid] + .2, "rise", .22))
for s in S:
    sid = s["id"]
    js.append(f'tl=SC.{sid};')
    for sel, kind, frac, extra in s["anims"]:
        at = cue_time(sid, frac)
        full = f'#{sid} {sel}'
        snd = SFX_FOR.get(kind)
        if kind == "ride" and "plane" in sel:
            snd = ("jet", .28)
        if kind == "fade" and ".cmp .x" in sel:
            snd = ("marker", .3)
        if snd and not any(abs(e[0] - (T[sid] + at)) < .35 and e[1] == snd[0] for e in sfx_events):
            sfx_events.append((round(T[sid] + at, 2), snd[0], snd[1]))
        if kind == "count":
            to, pre, suf, dec = extra[:4]
            frm = extra[4] if len(extra) > 4 else 0
            js.append(f'count({json.dumps(full)},{at},1.6,{to},{json.dumps(pre)},{json.dumps(suf)},{dec},{frm});')
        elif kind == "draw":
            js.append(f'draw({json.dumps(full)},{at},{extra});')
        elif kind == "to":
            js.append(f'tl.to(q({json.dumps(full)}),{json.dumps(extra)},{at});')
        elif kind == "ride":
            path, secs = extra[:2]
            rot = extra[2] if len(extra) > 2 else "false"
            js.append(f'ride({json.dumps(full)},{json.dumps(path)},{at},{secs},{rot});')
        elif kind == "fade" and extra:
            js.append(f'fade({json.dumps(full)},{at},{extra});')
        else:
            js.append(f'{kind}({json.dumps(full)},{at});')

sfx_dir = root / "assets/sfx"
if sfx_dir.exists():
    import subprocess as _sp
    _len = {}
    for k, (t_abs, name, vol) in enumerate(sorted(sfx_events)):
        f = sfx_dir / f"{name}.wav"
        if not f.exists():
            continue
        if name not in _len:
            _len[name] = round(float(_sp.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(f)], capture_output=True, text=True).stdout), 2)
        audios.append(f'<audio id="sfx{k:03d}" class="clip" src="assets/sfx/{name}.wav" data-start="{t_abs}" data-duration="{min(_len[name], round(total - t_abs, 2))}" data-track-index="{30 + k % 3}" data-volume="{vol}"></audio>')
if (root / "assets/music.mp3").exists():
    audios.append(f'<audio id="music" class="clip" src="assets/music.mp3" data-start="0" data-duration="{total}" data-track-index="19" data-volume="0.76"></audio>')
(root / "assets/vo.starts.json").write_text(json.dumps({s["id"]: round(T[s["id"]] + VO_LEAD, 2) for s in S}))

CSS = open(root / "scripts/composition.css").read()
html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=1920, height=1080">
<!-- GENERATED by scripts/build_composition.py — edit the generator, not this file -->
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/MotionPathPlugin.min.js"></script>
<style>
{CSS}
</style>
</head>
<body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{total}" data-width="1920" data-height="1080">
{chr(10).join(sections)}
{chr(10).join(audios)}
</div>
<script>
gsap.registerPlugin(MotionPathPlugin);
window.__timelines=window.__timelines||{{}};
const master=gsap.timeline({{paused:true}});
let tl=master;
const q=s=>{{const m=s.split("@");const a=Array.from(document.querySelectorAll(m[0]));return m.length>1?[a[+m[1]]]:a}};
const T={json.dumps(T)};
const N={json.dumps(N)};
const D={json.dumps(D)};
const ids=Object.keys(T);
const SC={{}};
ids.forEach(id=>{{SC[id]=gsap.timeline()}});
const rise=(s,at)=>tl.from(q(s),{{opacity:0,y:50,duration:.8,ease:"power3.out"}},at);
const riseX=(s,at)=>tl.from(q(s),{{opacity:0,x:80,duration:.8,ease:"power3.out"}},at);
const fade=(s,at,d)=>tl.from(q(s),{{opacity:0,duration:d||1,ease:"power2.out"}},at);
const pop=(s,at)=>tl.from(q(s),{{scale:0,opacity:0,transformOrigin:"50% 50%",duration:.6,ease:"back.out(2)"}},at);  // opacity too: the scene push also tweens scale on direct children
const grow=(s,at)=>tl.from(q(s),{{scaleY:0,transformOrigin:"50% 100%",duration:1.2,ease:"power3.out"}},at);
const growX=(s,at)=>tl.from(q(s),{{scaleX:0,transformOrigin:"0% 50%",duration:1,ease:"power2.out"}},at);
const drain=(s,at)=>tl.to(q(s),{{scaleY:.12,transformOrigin:"50% 100%",duration:4,ease:"power2.inOut"}},at);
const draw=(s,at,d)=>tl.fromTo(q(s),{{strokeDasharray:"1 2",strokeDashoffset:1.02}},{{strokeDashoffset:0,duration:d,ease:"power2.inOut"}},at);
const count=(s,at,d,to,pre,suf,dec,frm)=>{{
  const el=document.querySelector(s);const o={{v:frm||0}};
  const f=v=>pre+(v<0?"−":"")+Math.abs(v).toLocaleString("en-US",{{minimumFractionDigits:dec,maximumFractionDigits:dec}})+suf;
  if(!frm) el.textContent=f(0);
  tl.fromTo(el,{{opacity:0}},{{opacity:1,duration:.25,ease:"power1.out"}},at);  // hidden until its cue: no "0" sitting on screen before the count (draft-v4 note)
  tl.to(o,{{v:to,duration:d,ease:"power2.out",onUpdate:()=>{{el.textContent=f(o.v)}}}},at);
}};
const ride=(s,path,at,d,rot)=>{{
  tl.set(q(s),{{opacity:0}},0);
  tl.set(q(s),{{opacity:1}},at);
  tl.to(q(s),{{duration:d,ease:"power2.inOut",motionPath:{{path:path,align:path,alignOrigin:[0.5,0.5],autoRotate:rot}}}},at);
}};
ids.forEach((id,i)=>{{
  const t=T[id];
  if(i>0) master.fromTo("#"+id,{{clipPath:"inset(0 100% 0 0)"}},{{clipPath:"inset(0 0% 0 0)",duration:.7,ease:"power3.inOut"}},t);
  master.fromTo("#"+id+" > *",{{scale:1}},{{scale:1.03,duration:D[id],ease:"none",transformOrigin:"50% 50%"}},t);
  if(document.querySelector("#"+id+" .h")) master.from("#"+id+" .h",{{opacity:0,y:40,duration:.8,ease:"power3.out"}},t+.5);
  if(document.querySelector("#"+id+" .rule-banner")) master.from("#"+id+" .rule-banner",{{opacity:0,x:-60,duration:.8,ease:"power3.out"}},t+.5);
  master.from("#"+id+" .kick",{{opacity:0,duration:.6}},t+.3);
}});
{chr(10).join(js)}
ids.forEach(id=>{{master.add(SC[id],T[id])}});
window.__timelines["main"]=master;
</script>
</body>
</html>
"""
(root / "index.html").write_text(html)
scenes = [{"id": s["id"], "start": T[s["id"]], "label": f'{i+1:02d} · {vo[s["id"]]["label"]}'} for i, s in enumerate(S)]
(root / "scenes.json").write_text(json.dumps({"total": total, "scenes": scenes}, indent=1))
print("total", total, "s")

# ---------------------------------------------------------------- player
tpl = (root / "player.template.html").read_text()
js_scenes = "const SCENES = " + json.dumps(scenes, ensure_ascii=False, indent=1) + ";\nconst TOTAL_DURATION = " + str(total) + ";"
(root / "player.html").write_text(tpl.replace("/*__SCENES__*/", js_scenes))
print("player.html written")

# ── always (re)build the cost page: time and money per stage (MASTER_SPEC §0b)
try:
    import runpy
    runpy.run_path(str(root / "scripts/make_cost.py"))
    runpy.run_path(str(root / "scripts/make_claims.py"))   # claims page too (MASTER_SPEC §9b)
    runpy.run_path(str(root / "scripts/make_pipeline.py"))  # pipeline page: done / remaining
    runpy.run_path(str(root / "scripts/make_final_script.py"))  # FINAL_SCRIPT.md
    runpy.run_path(str(root / "scripts/make_script.py"))    # interactive /script.html page with diff + feedback
    runpy.run_path(str(root / "scripts/make_comment.py"))   # pinned comment kit (/comment.html)
    runpy.run_path(str(root / "scripts/make_studio_feedback.py"))  # AI Studio feedback page
    runpy.run_path(str(root / "scripts/make_broll.py"))     # B-roll page (/broll.html)
    runpy.run_path(str(root / "scripts/make_prereqs.py"))   # prerequisites page (/prerequisites.html)
    runpy.run_path(str(root / "scripts/make_stages.py"))    # stages page (/stages.html)
    runpy.run_path(str(root / "scripts/make_spec.py"))
    if (root / "perf/release.json").exists(): runpy.run_path(str(root / "scripts/make_release.py"))  # release checklist (/release.html)      # spec page (/spec.html): MASTER_SPEC + SPEC, readable
    import nav as _nav; _nav.apply()                         # one 13-item menu on every page
    runpy.run_path(str(root / "scripts/make_sanity.py"))    # sanity check page (/sanity.html), last: it checks the others
    _nav.apply([root / "sanity.html"])
except Exception as _e:
    print("  ! cost page not built:", _e)
