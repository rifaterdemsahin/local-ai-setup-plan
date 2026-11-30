"""Stage 0 gate (MASTER_SPEC §0b): only reverse-engineer a video whose views are at least 20× the channel's subscribers.

  python3 -I scripts/check_outlier.py <youtube-url> [--min 20]     # exit 0 = go, exit 1 = stop

Reads public metadata with yt-dlp (no download, no API key), prints views, subscribers and the outlier factor,
and writes perf/source.json so the sanity page (/sanity.html) and the pipeline keep the evidence.
Run it FIRST, before creating the repo, downloading or transcribing anything.
"""
import datetime, json, pathlib, subprocess, sys

args = sys.argv[1:]
if not args or args[0].startswith("-"):
    sys.exit(__doc__)
url = args[0]
MIN = float(args[args.index("--min") + 1]) if "--min" in args else 20.0
root = pathlib.Path(__file__).resolve().parent.parent

r = subprocess.run(["yt-dlp", "--skip-download", "--dump-single-json", "--no-warnings", url], capture_output=True, text=True)
if r.returncode:
    sys.exit(f"yt-dlp failed: {r.stderr.strip()[:300]}")
d = json.loads(r.stdout)
views, subs = d.get("view_count") or 0, d.get("channel_follower_count") or 0
factor = round(views / subs, 1) if subs else None
ok = factor is not None and factor >= MIN
out = {"url": url, "id": d.get("id"), "title": d.get("title"), "channel": d.get("channel"), "upload_date": d.get("upload_date"),
       "duration_s": d.get("duration"), "views": views, "subscribers": subs, "outlier_factor": factor, "min_factor": MIN,
       "pass": ok, "checked_at": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")}
(root / "perf").mkdir(exist_ok=True)
(root / "perf/source.json").write_text(json.dumps(out, indent=1, ensure_ascii=False))
print(f"{d.get('title')} | {d.get('channel')}")
print(f"views {views:,} ÷ subscribers {subs:,} = {factor}×  (gate ≥ {MIN:g}×)  →  {'✅ GO: reverse-engineer it' if ok else '❌ STOP: not an outlier, pick another video'}")
sys.exit(0 if ok else 1)
