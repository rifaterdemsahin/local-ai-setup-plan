"""Minimal fal.ai queue client (stdlib only). Needs FAL_KEY in the environment — never commit it.

    from fal_client import run, download
    res = run("fal-ai/elevenlabs/tts/turbo-v2.5", {"text": "Hello", "voice": "Brian"})
"""
import json, os, sys, time, urllib.request, urllib.error

def _req(url, data=None, method=None):
    key = os.environ.get("FAL_KEY")
    if not key:
        sys.exit("FAL_KEY is not set")
    req = urllib.request.Request(url, data=json.dumps(data).encode() if data is not None else None, method=method or ("POST" if data is not None else "GET"),
                                 headers={"Authorization": f"Key {key}", "Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=120) as r:
            return json.loads(r.read() or b"{}")
    except urllib.error.HTTPError as e:
        raise RuntimeError(f"{e.code} {url}: {e.read().decode()[:600]}") from None

def run(endpoint, payload, poll=3, timeout=1200, log=True):
    sub = _req(f"https://queue.fal.run/{endpoint}", payload)
    status_url, result_url = sub["status_url"], sub["response_url"]
    t0 = time.time()
    while True:
        st = _req(status_url)
        if st.get("status") == "COMPLETED":
            break
        if time.time() - t0 > timeout:
            raise TimeoutError(f"{endpoint} timed out")
        time.sleep(poll)
    res = _req(result_url)
    try:
        import datetime, pathlib as _pl
        _log = _pl.Path(__file__).resolve().parent.parent / "perf/fal_calls.jsonl"
        _log.parent.mkdir(exist_ok=True)
        with open(_log, "a") as f:
            f.write(json.dumps({"at": datetime.datetime.now().isoformat(timespec="seconds"), "endpoint": endpoint,
                                "request_id": sub.get("request_id"), "seconds": round(time.time() - t0, 1),
                                "chars": len(payload.get("text", "")) or None, "duration": payload.get("duration") or payload.get("duration_seconds")}) + "\n")
    except Exception:
        pass
    if log:
        print(f"  ✓ {endpoint} in {time.time() - t0:.1f}s", flush=True)
    return res

def download(url, path):
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with urllib.request.urlopen(url, timeout=300) as r, open(path, "wb") as f:
        f.write(r.read())
    return path

def first_url(res, *keys):
    """Find the first media URL in a fal result (audio/video/image shapes differ per model)."""
    for k in keys or ("audio", "audio_file", "video", "image", "images", "audio_url"):
        v = res.get(k)
        if isinstance(v, list) and v:
            v = v[0]
        if isinstance(v, dict) and v.get("url"):
            return v["url"]
        if isinstance(v, str) and v.startswith("http"):
            return v
    raise KeyError(f"no media url in {list(res)}")
