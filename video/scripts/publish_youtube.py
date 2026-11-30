"""Upload the latest render to YouTube as PRIVATE on the rifaterdemsahin channel (ported from live-overlay-video/scripts/publish.py).

  python3 -I scripts/publish_youtube.py check                 # read-only: which channel the token belongs to
  python3 -I scripts/publish_youtube.py upload                # dry run: prints exactly what would be sent
  python3 -I scripts/publish_youtube.py upload --go [--file renders/draft-v6.mp4] [--publish-at 2026-12-01T17:00:00Z]
  python3 -I scripts/publish_youtube.py recent                # read-only: the channel's last 10 uploads with privacy + publish times
--publish-at keeps the video PRIVATE and lets YouTube make it public at that time (a scheduled release; needs the creator's approval).

Credentials: Azure Key Vault (KEYVAULT, default dp-kv-deliverypilot), secret `youtube-token-rifaterdemsahin` (JSON with client_id,
client_secret, refresh_token). Never printed or written to disk. Refuses any channel whose title doesn't contain
YT_EXPECT_CHANNEL (default "rifaterdemsahin"). Always uploads PRIVATE: you flip it to public in Studio.
Metadata from youtube.json (scripts/make_youtube_meta.py). Thumbnail + captions + AI disclosure are best-effort.
"""
import glob, json, os, pathlib, subprocess, sys, urllib.error, urllib.parse, urllib.request, uuid

root = pathlib.Path(__file__).resolve().parent.parent
KV = os.environ.get("KEYVAULT", "dp-kv-deliverypilot")
EXPECT = os.environ.get("YT_EXPECT_CHANNEL", "rifaterdemsahin").lower()
TOKEN_SECRET = os.environ.get("YT_TOKEN_SECRET", "youtube-token-rifaterdemsahin")   # create with scripts/youtube_auth.py

def secret(name):
    r = subprocess.run(["az", "keyvault", "secret", "show", "--vault-name", KV, "--name", name, "--query", "value", "-o", "tsv"], capture_output=True, text=True)
    if r.returncode or not r.stdout.strip():
        sys.exit(f"missing secret {name} in {KV}: run `uv run --with google-auth-oauthlib python3 scripts/youtube_auth.py` once and pick the rifaterdemsahin channel")
    return r.stdout.strip()

def http(method, url, headers=None, data=None, form=None, timeout=300, soft=False):
    h = dict(headers or {})
    if form is not None:
        data = urllib.parse.urlencode(form).encode(); h.setdefault("Content-Type", "application/x-www-form-urlencoded")
    elif isinstance(data, (dict, list)):
        data = json.dumps(data).encode(); h.setdefault("Content-Type", "application/json")
    try:
        r = urllib.request.urlopen(urllib.request.Request(url, data=data, headers=h, method=method), timeout=timeout)
        body = r.read()
        return r.status, dict(r.headers), (json.loads(body) if body[:1] in (b"{", b"[") else body)
    except urllib.error.HTTPError as e:
        msg = f"{method} {url.split('?')[0]} -> HTTP {e.code}: {e.read()[:300]!r}"
        if soft:
            print("  ! " + msg); return e.code, {}, None
        sys.exit(msg)

def token():
    j = json.loads(secret(TOKEN_SECRET))
    _, _, r = http("POST", j.get("token_uri", "https://oauth2.googleapis.com/token"),
                   form={"client_id": j["client_id"], "client_secret": j["client_secret"], "refresh_token": j["refresh_token"], "grant_type": "refresh_token"})
    return r["access_token"], r.get("scope", "")

def channel(H):
    _, _, ch = http("GET", "https://www.googleapis.com/youtube/v3/channels?part=snippet&mine=true", H)
    it = ch["items"][0]
    return it["id"], it["snippet"]["title"]

cmd = sys.argv[1] if len(sys.argv) > 1 else "check"
go = "--go" in sys.argv
f = sys.argv[sys.argv.index("--file") + 1] if "--file" in sys.argv else sorted(glob.glob(str(root / "renders/draft-v*.mp4")), key=lambda p: int(p.rsplit("-v", 1)[1].split(".")[0]))[-1]
meta = json.load(open(root / "youtube.json"))

if cmd == "delete":
    # Guarded delete: ONLY a video we uploaded (in perf/youtube_uploads.jsonl), still PRIVATE, on the expected channel,
    # and uploaded within the last 24 h (normally: today, this session). Anything else is refused. Needs --go.
    import datetime as _dt
    vid = sys.argv[2]
    log = [json.loads(l) for l in (root / "perf/youtube_uploads.jsonl").read_text().splitlines() if l.strip()]
    ours = [e for e in log if e["video_id"] == vid]
    if not ours:
        sys.exit(f"REFUSING: {vid} is not in perf/youtube_uploads.jsonl (we only delete videos we uploaded)")
    tok, _ = token(); H = {"Authorization": f"Bearer {tok}"}
    cid, title = channel(H)
    if EXPECT not in title.lower().replace(" ", ""):
        sys.exit(f'REFUSING: token belongs to "{title}"')
    _, _, v = http("GET", f"https://www.googleapis.com/youtube/v3/videos?part=snippet,status&id={vid}", H)
    if not v.get("items"):
        sys.exit(f"{vid} not found on {title} (already deleted?)")
    sn, st = v["items"][0]["snippet"], v["items"][0]["status"]
    age_h = (_dt.datetime.now(_dt.timezone.utc) - _dt.datetime.fromisoformat(sn["publishedAt"].replace("Z", "+00:00"))).total_seconds() / 3600
    print(f"candidate: {vid} \"{sn['title']}\" on {title} · privacy={st['privacyStatus']} · uploaded {age_h:.1f} h ago · in our upload log: yes")
    if st["privacyStatus"] != "private":
        sys.exit("REFUSING: the video is not private (it may have viewers); delete it yourself in Studio if you really mean to")
    if age_h > 24 and "--allow-older" not in sys.argv:
        sys.exit("REFUSING: uploaded more than 24 h ago (pass --allow-older only if the creator confirms)")
    if "--go" not in sys.argv:
        print("dry run: nothing deleted (add --go)"); sys.exit(0)
    http("DELETE", f"https://www.googleapis.com/youtube/v3/videos?id={vid}", H)
    (root / "perf/youtube_uploads.jsonl").open("a").write(json.dumps({"video_id": vid, "deleted_at": _dt.datetime.now(_dt.timezone.utc).isoformat(timespec="seconds")}) + "\n")
    print(f"deleted {vid} (permanent)")
    sys.exit(0)

if cmd in ("verify", "update"):
    vid = sys.argv[2]
    tok, _ = token(); H = {"Authorization": f"Bearer {tok}"}
    cid, title = channel(H)
    if EXPECT not in title.lower().replace(" ", ""):
        sys.exit(f'REFUSING: token belongs to "{title}"')
    _, _, v = http("GET", f"https://www.googleapis.com/youtube/v3/videos?part=snippet,status,contentDetails&id={vid}", H)
    it = v["items"][0]; sn, st = it["snippet"], it["status"]
    if cmd == "update":
        new_pa = sys.argv[sys.argv.index("--publish-at") + 1] if "--publish-at" in sys.argv else None
        if new_pa and st["privacyStatus"] != "private":
            sys.exit("REFUSING: --publish-at needs a private video (YouTube schedules only private videos)")
        if new_pa: print(f"  schedule: public at {new_pa} (stays PRIVATE until then)")
        body = {"id": vid, "snippet": {"title": meta["title"][:100], "description": meta["description"][:5000], "tags": meta["tags"],
                                       "categoryId": meta["categoryId"], "defaultLanguage": "en", "defaultAudioLanguage": "en"}}
        print(f"update {vid}: title + description ({len(meta['description'])} chars) + {len(meta['tags'])} tags")
        if "--go" in sys.argv:
            http("PUT", "https://www.googleapis.com/youtube/v3/videos?part=snippet", H, data=body); print("  metadata updated")
            http("PUT", "https://www.googleapis.com/youtube/v3/videos?part=status", H, soft=True,
                 data={"id": vid, "status": {"privacyStatus": st["privacyStatus"], "selfDeclaredMadeForKids": False, "containsSyntheticMedia": True,
                                              "embeddable": True, "publicStatsViewable": True, "license": "youtube",
                                              **({"publishAt": new_pa or st["publishAt"]} if (new_pa or st.get("publishAt")) else {})}})   # keep a scheduled release, or set one with --publish-at (creator-approved only) and print("  status set: embeddable, AI disclosure requested (confirm in Studio)")
            if "--thumb" in sys.argv:
                th = sys.argv[sys.argv.index("--thumb") + 1]
                http("POST", f"https://www.googleapis.com/upload/youtube/v3/thumbnails/set?videoId={vid}", {**H, "Content-Type": "image/jpeg" if th.endswith("jpg") else "image/png"},
                     data=open(root / th, "rb").read(), soft=True); print("  thumbnail set:", th)
            _, _, v = http("GET", f"https://www.googleapis.com/youtube/v3/videos?part=snippet,status,contentDetails&id={vid}", H)
            it = v["items"][0]; sn, st = it["snippet"], it["status"]
        else:
            print("  dry run (add --go)")
    _, _, caps = http("GET", f"https://www.googleapis.com/youtube/v3/captions?part=snippet&videoId={vid}", H, soft=True)
    thumbs = sn.get("thumbnails", {})
    print(json.dumps({"title": sn["title"], "privacy": st["privacyStatus"], "upload": st.get("uploadStatus"), "duration": it["contentDetails"]["duration"],
                      "tags": len(sn.get("tags", [])), "description_chars": len(sn.get("description", "")), "synthetic": st.get("containsSyntheticMedia"),
                      "thumbnail": (thumbs.get("maxres") or thumbs.get("high") or {}).get("url"),
                      "captions": [c["snippet"]["language"] + ":" + c["snippet"].get("status", "") for c in (caps or {}).get("items", [])] if isinstance(caps, dict) else caps}, indent=1))
    sys.exit(0)

if cmd == "recent":
    tok, _ = token(); H = {"Authorization": f"Bearer {tok}"}
    _, _, ch = http("GET", "https://www.googleapis.com/youtube/v3/channels?part=snippet,contentDetails&mine=true", H)
    it = ch["items"][0]; up = it["contentDetails"]["relatedPlaylists"]["uploads"]
    print(f"channel: {it['snippet']['title']}")
    _, _, pl = http("GET", f"https://www.googleapis.com/youtube/v3/playlistItems?part=contentDetails&maxResults=10&playlistId={up}", H)
    ids = ",".join(x["contentDetails"]["videoId"] for x in pl.get("items", []))
    _, _, vs = http("GET", f"https://www.googleapis.com/youtube/v3/videos?part=snippet,status&id={ids}", H)
    for v in vs.get("items", []):
        st = v["status"]
        print(f"  {v['id']}  {st['privacyStatus']:8}  uploaded {v['snippet']['publishedAt']}  publishAt {st.get('publishAt', '-')}  {v['snippet']['title'][:70]}")
    sys.exit(0)

if cmd == "check":
    tok, scope = token(); cid, title = channel({"Authorization": f"Bearer {tok}"})
    ok = EXPECT in title.lower().replace(" ", "")
    print(f"token belongs to channel: {title} ({cid})  expected '{EXPECT}': {'OK' if ok else 'MISMATCH'}")
    print("scopes:", " ".join(s.rsplit('/', 1)[-1] for s in scope.split()))
    sys.exit(0 if ok else 1)

size = os.path.getsize(f)
publish_at = sys.argv[sys.argv.index("--publish-at") + 1] if "--publish-at" in sys.argv else None
print(f"PRIVATE upload of {os.path.relpath(f, root)} ({size / 1e6:.1f} MB)" + (f", scheduled to go public at {publish_at}" if publish_at else "") + f"\n  title: {meta['title']}\n  description: {len(meta['description'])} chars, tags: {len(meta['tags'])}\n"
      f"  thumbnail: {meta['thumbnail']}  captions: {meta['captions']}  containsSyntheticMedia: true")
if not go:
    print("dry run: nothing sent (add --go)"); sys.exit(0)

tok, scope = token(); H = {"Authorization": f"Bearer {tok}"}
cid, title = channel(H)
if EXPECT not in title.lower().replace(" ", ""):
    sys.exit(f'REFUSING to upload: token belongs to "{title}", not "{EXPECT}".')
print(f"channel verified: {title} ({cid})")
body = {"snippet": {"title": meta["title"][:100], "description": meta["description"][:5000], "tags": meta["tags"], "categoryId": meta["categoryId"],
                    "defaultLanguage": "en", "defaultAudioLanguage": "en"},
        "status": {"privacyStatus": "private", "selfDeclaredMadeForKids": False, "containsSyntheticMedia": True, "embeddable": True, "publicStatsViewable": True,
                   **({"publishAt": publish_at} if publish_at else {})}}
_, hd, _ = http("POST", "https://www.googleapis.com/upload/youtube/v3/videos?uploadType=resumable&part=snippet,status",
                {**H, "X-Upload-Content-Type": "video/mp4", "X-Upload-Content-Length": str(size)}, data=body)
loc = hd.get("Location") or hd.get("location")
CH, pos = 8 * 1024 * 1024, 0
with open(f, "rb") as fh:
    while True:
        fh.seek(pos); chunk = fh.read(CH); end = pos + len(chunk) - 1
        try:
            v = json.loads(urllib.request.urlopen(urllib.request.Request(loc, data=chunk, method="PUT",
                 headers={**H, "Content-Type": "video/mp4", "Content-Range": f"bytes {pos}-{end}/{size}"}), timeout=600).read())
            break
        except urllib.error.HTTPError as e:
            if e.code != 308:
                sys.exit(f"upload -> HTTP {e.code}: {e.read()[:300]!r}")
            rng = e.headers.get("Range"); pos = int(rng.split("-")[1]) + 1 if rng else end + 1
            print(f"  uploading {pos / 1e6:.0f}/{size / 1e6:.0f} MB", flush=True)
vid = v["id"]
print(f"uploaded (PRIVATE): https://studio.youtube.com/video/{vid}/edit")
http("POST", f"https://www.googleapis.com/upload/youtube/v3/thumbnails/set?videoId={vid}", {**H, "Content-Type": "image/png"},
     data=open(root / meta["thumbnail"], "rb").read(), soft=True) and print("  thumbnail set (if no error above)")
b = uuid.uuid4().hex
cap = (f"--{b}\r\nContent-Type: application/json; charset=UTF-8\r\n\r\n" + json.dumps({"snippet": {"videoId": vid, "language": "en", "name": "English"}}) +
       f"\r\n--{b}\r\nContent-Type: application/octet-stream\r\n\r\n").encode() + open(root / meta["captions"], "rb").read() + f"\r\n--{b}--\r\n".encode()
http("POST", "https://www.googleapis.com/upload/youtube/v3/captions?uploadType=multipart&part=snippet", {**H, "Content-Type": f"multipart/related; boundary={b}"}, data=cap, soft=True)
import datetime as _dt
(root / "perf/youtube_uploads.jsonl").open("a").write(json.dumps({"video_id": vid, "file": os.path.relpath(f, root), "privacy": "private", "publish_at": publish_at, "channel": title,
    "uploaded_at": _dt.datetime.now(_dt.timezone.utc).isoformat(timespec="seconds")}) + "\n")
print(f"done. Watch (private): https://youtu.be/{vid}")
