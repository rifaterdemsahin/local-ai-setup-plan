"""Scripted, repeatable B-roll screen recordings of public websites.

  ~/.local/pipx/venvs/playwright/bin/python -I scripts/record_broll.py lovable
  ~/.local/pipx/venvs/playwright/bin/python -I scripts/record_broll.py base44

How: Playwright (Python) drives the installed Google Chrome headless at 1920x1080; frames come from Chrome's
DevTools screencast (Page.startScreencast) with their timestamps, and the system ffmpeg assembles them into a
constant 30 fps H.264 clip. (Playwright's own recorder needs an extra ffmpeg download; this doesn't.)

Rules (docs/SCREEN_RECORDING.md): public pages only (no sign-up, login or credentials); a prompt may be typed
but is NEVER submitted; cookie banners get the privacy-preserving choice; a bot check / CAPTCHA stops the run.
Output: assets/media/<scene>.mp4 + <scene>.recording.json (provenance).
"""
import asyncio, base64, json, pathlib, re, shutil, subprocess, sys, time
from playwright.async_api import async_playwright

root = pathlib.Path(__file__).resolve().parent.parent
SHOTS = {
    "lovable": {"scene": "s13", "url": "https://lovable.dev/", "seconds": 15.0,
                "prompt": "Build a disposable-camera app for weddings: guests snap photos, the couple sees them the next morning",
                "scroll_to": r"communit|project|made with|built with|discover|templates"},
    "base44":  {"scene": "s14", "url": "https://base44.com/", "seconds": 21.0,
                "prompt": "A simple app where my team logs customer requests and votes on what to build next",
                "scroll_to": r"built with|made with|showcase|communit|customers|what people|loved by",
                "hide_text": "Black Friday"},   # hide a time-limited promo bar (cosmetic, documented in provenance)
}
name = sys.argv[1] if len(sys.argv) > 1 else "lovable"
shot = SHOTS[name]
media = root / "assets/media"; media.mkdir(parents=True, exist_ok=True)
frames_dir = root / ".hyperframes/broll" / name
shutil.rmtree(frames_dir, ignore_errors=True); frames_dir.mkdir(parents=True)

COOKIE_DECLINE = re.compile(r"(reject|decline|deny|necessary only|only necessary|essential only|refuse)", re.I)
BOT_CHECK = re.compile(r"(verify you are human|are you a robot|captcha|checking your browser|just a moment|security verification|attention required)", re.I)

def log(*a):
    print(*a, flush=True)

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.launch(channel="chrome", headless=True, args=["--hide-scrollbars", "--window-size=1920,1167"])
        ctx = await browser.new_context(viewport={"width": 1920, "height": 1080}, device_scale_factor=1, locale="en-GB", color_scheme="light")
        page = await ctx.new_page()
        await page.goto(shot["url"], wait_until="domcontentloaded", timeout=60000)
        try:
            await page.wait_for_load_state("networkidle", timeout=15000)
        except Exception:
            pass
        await page.wait_for_timeout(2000)
        if BOT_CHECK.search(await page.title()) or BOT_CHECK.search((await page.inner_text("body"))[:3000]):
            await browser.close()
            sys.exit("Bot check / CAPTCHA shown: stopping. Record this shot manually (docs/SCREEN_RECORDING.md, option B).")

        declined = False
        for b in await page.get_by_role("button").all():
            try:
                if await b.is_visible() and COOKIE_DECLINE.search(await b.inner_text() or ""):
                    await b.click(timeout=2000); declined = True; break
            except Exception:
                pass
        log("cookie banner declined:", declined)
        hidden = None
        if shot.get("hide_text"):
            hidden = await page.evaluate("""(txt) => {
                const els = [...document.querySelectorAll('body *')].filter(e => e.children.length < 8 && (e.textContent || '').includes(txt));
                let el = els.sort((a, b) => a.getBoundingClientRect().height - b.getBoundingClientRect().height)[0];
                if (!el) return null;
                while (el.parentElement && el.parentElement.getBoundingClientRect().height < 90 && el.parentElement !== document.body) el = el.parentElement;
                el.style.setProperty('display', 'none', 'important');
                return el.tagName + ' ' + Math.round(el.getBoundingClientRect().height);
            }""", shot["hide_text"])
            log("hidden:", hidden)
        await page.wait_for_timeout(1000)
        await page.mouse.move(960, 540)

        # ── start the screencast: the shot begins here
        cdp = await ctx.new_cdp_session(page)
        frames = []
        def on_frame(ev):
            frames.append((ev["metadata"]["timestamp"], ev["data"]))
            asyncio.ensure_future(cdp.send("Page.screencastFrameAck", {"sessionId": ev["sessionId"]}))
        cdp.on("Page.screencastFrame", on_frame)
        await cdp.send("Page.startScreencast", {"format": "jpeg", "quality": 92, "maxWidth": 1920, "maxHeight": 1080, "everyNthFrame": 1})
        t0 = time.time()

        await page.wait_for_timeout(1200)
        typed = False
        try:
            box = page.locator("textarea:visible, [contenteditable=true]:visible").first
            await box.click(timeout=4000)
            await page.keyboard.type(shot["prompt"], delay=38)     # typed, never submitted
            typed = True
        except Exception as e:
            log("no prompt box found:", str(e)[:120])
        log("prompt typed:", typed)
        await page.wait_for_timeout(1300)
        await page.evaluate("""async (pat) => {
            const re = new RegExp(pat, 'i');
            const target = [...document.querySelectorAll('h1,h2,h3')].find(el => el.getBoundingClientRect().top > innerHeight * .6 && re.test(el.textContent || ''));
            const goal = target ? target.getBoundingClientRect().top + scrollY - 140 : innerHeight * 1.6;
            const start = scrollY, dist = Math.max(0, goal - start), steps = 170;
            for (let i = 1; i <= steps; i++) {
                const k = i / steps, e = k < .5 ? 2*k*k : 1 - Math.pow(-2*k + 2, 2) / 2;
                scrollTo(0, start + dist * e);
                await new Promise(r => setTimeout(r, 30));
            }
        }""", shot["scroll_to"])
        # hold until the shot length is reached (keeps the page repainting gently)
        while time.time() - t0 < shot["seconds"] + 0.5:
            await page.mouse.move(960 + (time.time() * 7) % 40, 600)
            await page.wait_for_timeout(200)
        await cdp.send("Page.stopScreencast")
        await browser.close()
        return frames, declined, typed

frames, declined, typed = asyncio.run(main())
if len(frames) < 10:
    sys.exit(f"only {len(frames)} frames captured")
# write frames + an ffconcat list with real durations → constant 30 fps
frames.sort(key=lambda f: f[0])
lines = ["ffconcat version 1.0"]
for i, (ts, data) in enumerate(frames):
    fn = frames_dir / f"f{i:05d}.jpg"
    fn.write_bytes(base64.b64decode(data))
    nxt = frames[i + 1][0] if i + 1 < len(frames) else max(frames[0][0] + shot["seconds"], ts + 1 / 30)  # hold the last frame to the full shot
    lines += [f"file '{fn.name}'", f"duration {max(nxt - ts, 1/120):.4f}"]
lines.append(f"file 'f{len(frames)-1:05d}.jpg'")
(frames_dir / "list.ffconcat").write_text("\n".join(lines))
_wh = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v", "-show_entries", "stream=width,height", "-of", "csv=p=0", str(frames_dir / "f00000.jpg")], capture_output=True, text=True).stdout.strip()
log("screencast frame size:", _wh)
out = media / f"{shot['scene']}.mp4"
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(frames_dir / "list.ffconcat"),
                "-vf", "scale=1920:1080:force_original_aspect_ratio=decrease,pad=1920:1080:(ow-iw)/2:(oh-ih)/2:color=0x0A1020,fps=30",
                "-t", str(shot["seconds"]), "-an", "-c:v", "libx264", "-crf", "18", "-pix_fmt", "yuv420p", str(out)], check=True)
shutil.rmtree(frames_dir, ignore_errors=True)
(media / f"{shot['scene']}.recording.json").write_text(json.dumps({
    "source": shot["url"], "method": "Playwright (Python) + system Chrome headless 1920x1080; DevTools screencast frames → ffmpeg 30 fps",
    "frames_captured": len(frames), "prompt_typed_not_submitted": shot["prompt"] if typed else None,
    "cookie_banner_declined": declined, "hidden_element": shot.get("hide_text"), "recorded_at": time.strftime("%Y-%m-%dT%H:%M:%S")}, indent=1))
log("wrote", out, f"({len(frames)} frames)")
