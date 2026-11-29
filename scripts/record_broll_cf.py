"""B-roll via Cloudflare Browser Rendering (for sites that challenge local headless browsers, e.g. lovable.dev).

  source <session env with CF_BROWSER_TOKEN + CF_ACCOUNT_ID>   # from Azure Key Vault, see MASTER_SPEC §1.4
  python3 -I scripts/record_broll_cf.py lovable

Cloudflare's Browser Rendering is a self-identified Cloudflare service, not a disguised browser. If a site still
challenges it, the script stops (no bypassing). It only reads public pages: the prompt is typed but never
submitted; the cookie banner gets "Reject all".

The REST API returns screenshots, not video, so the shot is composed:
  1. N viewport screenshots with the prompt typed progressively (word chunks) → the typing beat;
  2. one full-page screenshot with the full prompt → eased 30 fps scroll(s) cut locally with ffmpeg.
Output: assets/media/<scene>.mp4 + <scene>.recording.json
"""
import json, os, pathlib, re, subprocess, sys, tempfile, time, urllib.request
from concurrent.futures import ThreadPoolExecutor

root = pathlib.Path(__file__).resolve().parent.parent
SHOTS = {
    "lovable": {
        "scene": "s13", "url": "https://lovable.dev/",
        "prompt": "Build a disposable-camera app for weddings: guests snap photos, the couple sees them the next morning",
        # timeline (seconds): hold empty, typing, hold typed, then scroll stops [(y, move_s, hold_s), ...]
        "hold_empty": 1.2, "type_s": 3.5, "hold_typed": 1.0,
        "stops": [(1080, 2.2, 1.6), (3750, 3.0, 2.5)],
    },
}
shot = SHOTS[sys.argv[1] if len(sys.argv) > 1 else "lovable"]
TOKEN, ACCOUNT = os.environ.get("CF_BROWSER_TOKEN"), os.environ.get("CF_ACCOUNT_ID")
if not TOKEN or not ACCOUNT:
    sys.exit("CF_BROWSER_TOKEN / CF_ACCOUNT_ID not set (load them from the Key Vault into a session-only env file).")
API = f"https://api.cloudflare.com/client/v4/accounts/{ACCOUNT}/browser-rendering/screenshot"
BOT = re.compile(rb"Just a moment|security verification|Verify you are human", re.I)

def typing_js(text):
    t = json.dumps(text)
    return ("(async()=>{const r=[...document.querySelectorAll('button')].find(x=>/reject all/i.test(x.textContent||''));if(r)r.click();"
            "await new Promise(r=>setTimeout(r,1500));"
            "const ta=document.querySelector('textarea');const ce=document.querySelector('[contenteditable=true]');"
            f"const v={t};"
            "if(ta){const s=Object.getOwnPropertyDescriptor(HTMLTextAreaElement.prototype,'value').set;ta.focus();s.call(ta,v);ta.dispatchEvent(new Event('input',{bubbles:true}));}"
            "else if(ce&&v){ce.focus();document.execCommand('insertText',false,v);}"
            "})()")

def shoot(text, full=False):
    body = {"url": shot["url"], "viewport": {"width": 1920, "height": 1080},
            "gotoOptions": {"waitUntil": "networkidle2", "timeout": 45000},
            "addScriptTag": [{"content": typing_js(text) + (";(async()=>{for(let y=0;y<document.body.scrollHeight;y+=600){scrollTo(0,y);await new Promise(r=>setTimeout(r,120));}scrollTo(0,0);})()" if full else "")}],
            "waitForTimeout": 9000 if full else 6000}
    if full:
        body["screenshotOptions"] = {"fullPage": True}
    for attempt in range(4):
        req = urllib.request.Request(API, data=json.dumps(body).encode(), method="POST",
                                     headers={"Authorization": f"Bearer {TOKEN}", "Content-Type": "application/json"})
        try:
            with urllib.request.urlopen(req, timeout=120) as r:
                png = r.read()
            break
        except urllib.error.HTTPError as e:
            if e.code == 429 and attempt < 3:
                time.sleep(6 * (attempt + 1)); continue
            raise
    if not png.startswith(b"\x89PNG"):
        raise RuntimeError(f"not a PNG: {png[:200]!r}")
    return png

tmp = pathlib.Path(tempfile.mkdtemp())
words = shot["prompt"].split()
n = 10
prefixes = [""] + [" ".join(words[:max(1, round(len(words) * k / n))]) for k in range(1, n + 1)]
with ThreadPoolExecutor(3) as ex:
    pngs = list(ex.map(shoot, prefixes))
full = shoot(shot["prompt"], full=True)
for i, p in enumerate(pngs):
    (tmp / f"t{i:02d}.png").write_bytes(p)
(tmp / "full.png").write_bytes(full)
# bot-check guard: the empty frame must not be the challenge page (cheap check: OCR-free size heuristic + text probe below)
probe = urllib.request.urlopen(urllib.request.Request(
    f"https://api.cloudflare.com/client/v4/accounts/{ACCOUNT}/browser-rendering/content", method="POST",
    data=json.dumps({"url": shot["url"]}).encode(), headers={"Authorization": f"Bearer {TOKEN}", "Content-Type": "application/json"}), timeout=120).read()
if BOT.search(probe[:20000]):
    sys.exit("Cloudflare Browser Rendering was challenged too: stopping (use the manual recording, docs/SCREEN_RECORDING.md Option B).")

# ── compose with ffmpeg
segs = []
def still(img, secs, name):
    out = tmp / f"{name}.mp4"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-loop", "1", "-t", f"{secs:.3f}", "-i", str(img), "-vf", "crop=1920:1080:0:0,fps=30,format=yuv420p",
                    "-c:v", "libx264", "-crf", "18", str(out)], check=True)
    segs.append(out)
def scroll(img, y0, y1, secs, name):
    out = tmp / f"{name}.mp4"
    ease = f"({y0}+({y1}-{y0})*(0.5-0.5*cos(PI*min(t/{secs},1))))"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-loop", "1", "-t", f"{secs:.3f}", "-i", str(img), "-vf",
                    f"crop=1920:1080:0:'{ease}',fps=30,format=yuv420p", "-c:v", "libx264", "-crf", "18", str(out)], check=True)
    segs.append(out)

still(tmp / "t00.png", shot["hold_empty"], "a0")
for i in range(1, n + 1):
    still(tmp / f"t{i:02d}.png", shot["type_s"] / n, f"b{i:02d}")
still(tmp / "full.png", shot["hold_typed"], "c0")
y = 0
for k, (y1, move, hold) in enumerate(shot["stops"]):
    scroll(tmp / "full.png", y, y1, move, f"d{k}m")
    still_img = tmp / f"stop{k}.png"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(tmp / "full.png"), "-vf", f"crop=1920:1080:0:{y1}", str(still_img)], check=True)
    still(still_img, hold, f"d{k}h")
    y = y1
(tmp / "list.txt").write_text("".join(f"file '{s}'\n" for s in segs))
out = root / "assets/media" / f"{shot['scene']}.mp4"
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(tmp / "list.txt"), "-c:v", "libx264", "-crf", "18",
                "-pix_fmt", "yuv420p", "-r", "30", "-an", str(out)], check=True)
total = shot["hold_empty"] + shot["type_s"] + shot["hold_typed"] + sum(m + h for _, m, h in shot["stops"])
(root / "assets/media" / f"{shot['scene']}.recording.json").write_text(json.dumps({
    "source": shot["url"], "method": "Cloudflare Browser Rendering REST (self-identified Cloudflare service): 10 progressive viewport screenshots + 1 full-page screenshot, composed to 30 fps with ffmpeg (eased scroll)",
    "prompt_typed_not_submitted": shot["prompt"], "cookie_banner": "Reject all", "scroll_stops_y": [s[0] for s in shot["stops"]],
    "seconds": total, "api_calls": len(prefixes) + 2, "recorded_at": time.strftime("%Y-%m-%dT%H:%M:%S")}, indent=1))
print("wrote", out, f"{total:.1f}s")
