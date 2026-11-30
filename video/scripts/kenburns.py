"""Fallback B-roll: still images → a slow zoom/pan ("Ken Burns") clip with crossfades.

  python3 scripts/kenburns.py s13 img1.png img2.jpg img3.png [--seconds 15]

Use when neither a live recording (record_broll.py) nor Cloudflare Browser Rendering (record_broll_cf.py)
works. Images must be cleared for use (official press kit, your own screenshots, CC/Unsplash/Pexels, or
used under fair dealing for review with credit): see MASTER_SPEC §10b, rung 4. Record each image's source
in assets/media/<scene>.sources.json.
Output: assets/media/<scene>.mp4 (1920x1080, 30 fps), alternating zoom-in / zoom-out with a gentle pan.
"""
import json, pathlib, subprocess, sys, tempfile

root = pathlib.Path(__file__).resolve().parent.parent
args = sys.argv[1:]
secs = float(args[args.index("--seconds") + 1]) if "--seconds" in args else 15.0
args = [a for i, a in enumerate(args) if a != "--seconds" and (i == 0 or args[i - 1] != "--seconds")]
scene, imgs = args[0], args[1:]
if not imgs:
    sys.exit(__doc__)
XF = 0.8                                     # crossfade
per = (secs + XF * (len(imgs) - 1)) / len(imgs)
tmp = pathlib.Path(tempfile.mkdtemp())
clips = []
for i, img in enumerate(imgs):
    frames = int(per * 30)
    zin = i % 2 == 0
    z = f"1+0.12*on/{frames}" if zin else f"1.12-0.12*on/{frames}"
    px = "iw/2-(iw/zoom/2)+(on/{f})*40".format(f=frames) if zin else "iw/2-(iw/zoom/2)-(on/{f})*40".format(f=frames)
    out = tmp / f"k{i}.mp4"
    # upscale first so zoompan has pixels to spare, letterbox-free cover crop to 16:9
    vf = (f"scale=3840:2160:force_original_aspect_ratio=increase,crop=3840:2160,"
          f"zoompan=z='{z}':x='{px}':y='ih/2-(ih/zoom/2)':d={frames}:s=1920x1080:fps=30,format=yuv420p")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-loop", "1", "-i", img, "-vf", vf, "-frames:v", str(frames),
                    "-c:v", "libx264", "-crf", "18", str(out)], check=True)
    clips.append(out)
# chain crossfades
cur, t = clips[0], per
for i, nxt in enumerate(clips[1:], 1):
    out = tmp / f"x{i}.mp4"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(cur), "-i", str(nxt), "-filter_complex",
                    f"[0][1]xfade=transition=fade:duration={XF}:offset={t - XF:.3f},format=yuv420p", "-c:v", "libx264", "-crf", "18", str(out)], check=True)
    cur, t = out, t + per - XF
dst = root / "assets/media" / f"{scene}.mp4"
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(cur), "-t", str(secs), "-r", "30", "-an", "-c:v", "libx264", "-crf", "18", "-pix_fmt", "yuv420p", str(dst)], check=True)
(root / "assets/media" / f"{scene}.recording.json").write_text(json.dumps({"method": "Ken Burns fallback from stills (scripts/kenburns.py)",
    "images": imgs, "seconds": secs, "note": "record each image's source/licence in <scene>.sources.json"}, indent=1))
print("wrote", dst)
