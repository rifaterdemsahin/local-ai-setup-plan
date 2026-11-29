"""Hero media via fal.ai in three separate steps, so keyframes are locked before any (expensive) video call.

  python3 scripts/make_media.py --paid --images   # 1. stills (nano-banana-2), skipped if the PNG exists → look at them
  python3 scripts/make_media.py --paid --video    # 2. image-to-video (Kling) from the locked stills, skipped if the clip exists
  python3 scripts/make_media.py --extend          # 3. free: stretch each clip to its scene with a slow zoom on the last frame
  python3 scripts/make_media.py --estimate        # print the spend for what is still missing (no calls)
  add --only sNN to limit to one scene, --force to redo.

Config: scripts/media.json  [{id, image_prompt, video_prompt, seconds: "5"}]  (seconds "5" or "10"; keep it 5)
  "reuse": "<path to an existing .mp4>" copies a clip already paid for in another project instead of generating one.
Outputs assets/media/<id>.png, <id>.kling.mp4 (source clip), <id>.mp4 (scene-length clip used by the build), manifest.json.
"""
import json, pathlib, shutil, subprocess, sys

root = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(root / "scripts"))
args = sys.argv[1:]
IMG_MODEL, VID_MODEL = "fal-ai/nano-banana-2", "fal-ai/kling-video/v2.5-turbo/pro/image-to-video"
PRICE = {"image": 0.08, "video_per_s": 0.07}          # fal live prices, checked 2026-11-29
force = "--force" in args
only = args[args.index("--only") + 1] if "--only" in args else None
out = root / "assets/media"
out.mkdir(parents=True, exist_ok=True)
manf = out / "manifest.json"
manifest = json.load(open(manf)) if manf.exists() else {}
todo = [m for m in json.load(open(root / "scripts/media.json")) if not only or m["id"] == only]

def sh(*cmd):
    subprocess.run(cmd, check=True)

def dur(p):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(p)], capture_output=True, text=True).stdout)

def need_image(m):
    return not m.get("reuse") and (force or not (out / f"{m['id']}.png").exists())

def need_video(m):
    return not m.get("reuse") and (force or not (out / f"{m['id']}.kling.mp4").exists())

if "--estimate" in args:
    imgs = sum(need_image(m) for m in todo)
    secs = sum(int(m["seconds"]) for m in todo if need_video(m))
    print(f"stills: {imgs} × ${PRICE['image']} = ${imgs * PRICE['image']:.2f} · video: {secs} s × ${PRICE['video_per_s']} = ${secs * PRICE['video_per_s']:.2f}"
          f" · total ${imgs * PRICE['image'] + secs * PRICE['video_per_s']:.2f}")
    sys.exit()

if ("--images" in args or "--video" in args) and "--paid" not in args:
    sys.exit("This step spends fal.ai credits. Pass --paid after the spend gate (MASTER_SPEC §1.2).")

if "--images" in args:
    from fal_client import run, download, first_url
    for m in todo:
        if m.get("reuse"):
            shutil.copy(root / m["reuse"], out / f"{m['id']}.kling.mp4")
            manifest[m["id"]] = {"reused_from": m["reuse"]}
            print(m["id"], "reused", m["reuse"])
            continue
        if not need_image(m):
            continue
        r = run(IMG_MODEL, {"prompt": m["image_prompt"], "aspect_ratio": "16:9", "num_images": 1, "output_format": "png"})
        url = first_url(r, "images", "image")
        download(url, str(out / f"{m['id']}.png"))
        manifest[m["id"]] = {"image_model": IMG_MODEL, "image_prompt": m["image_prompt"], "image_url": url}
        print(m["id"], "still ok", flush=True)
    manf.write_text(json.dumps(manifest, indent=1))

if "--video" in args:
    from fal_client import run, download, first_url
    for m in todo:
        if not need_video(m):
            continue
        info = manifest.get(m["id"], {})
        if not info.get("image_url"):
            sys.exit(f"{m['id']}: no locked still (run --images first)")
        r = run(VID_MODEL, {"prompt": m["video_prompt"], "image_url": info["image_url"], "duration": m["seconds"],
                            "negative_prompt": "text, watermark, logo, distortion, blur, people, faces", "cfg_scale": 0.5}, timeout=1800)
        raw = out / f"{m['id']}.raw.mp4"
        download(first_url(r, "video"), str(raw))
        sh("ffmpeg", "-v", "error", "-y", "-i", str(raw), "-vf", "scale=1920:1080:force_original_aspect_ratio=increase,crop=1920:1080,fps=30",
           "-an", "-c:v", "libx264", "-crf", "20", "-pix_fmt", "yuv420p", str(out / f"{m['id']}.kling.mp4"))
        raw.unlink()
        info.update({"video_model": VID_MODEL, "video_prompt": m["video_prompt"], "seconds": m["seconds"]})
        manifest[m["id"]] = info
        print(m["id"], "clip ok", flush=True)
    manf.write_text(json.dumps(manifest, indent=1))

if "--extend" in args:
    sc = json.load(open(root / "scenes.json"))
    st = [s["start"] for s in sc["scenes"]] + [sc["total"]]
    length = {s["id"]: st[i + 1] - st[i] + 1.0 for i, s in enumerate(sc["scenes"])}   # +1 s covers the wipe overlap
    for m in todo:
        src = out / f"{m['id']}.kling.mp4"
        if not src.exists():
            continue
        want, have = length[m["id"]], dur(src)
        dst = out / f"{m['id']}.mp4"
        (out / f"{m['id']}.last.jpg").unlink(missing_ok=True)
        if have >= want:
            shutil.copy(src, dst)
            continue
        last = out / f"{m['id']}.tail.png"
        sh("ffmpeg", "-v", "error", "-y", "-sseof", "-0.05", "-i", str(src), "-frames:v", "1", str(last))
        n = int((want - have) * 30) + 1
        tail = out / f"{m['id']}.tail.mp4"
        # slow continuous push on the last frame (rendered at 4K first to avoid zoompan jitter)
        sh("ffmpeg", "-v", "error", "-y", "-loop", "1", "-i", str(last), "-vf",
           f"scale=3840:2160,zoompan=z='1+0.0004*on':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={n}:s=1920x1080:fps=30",
           "-frames:v", str(n), "-c:v", "libx264", "-crf", "20", "-pix_fmt", "yuv420p", str(tail))
        lst = out / f"{m['id']}.concat.txt"
        lst.write_text(f"file '{src.name}'\nfile '{tail.name}'\n")
        sh("ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(lst), "-c", "copy", str(dst))
        for f in (last, tail, lst):
            f.unlink()
        print(m["id"], f"extended {have:.1f} → {dur(dst):.1f} s")
