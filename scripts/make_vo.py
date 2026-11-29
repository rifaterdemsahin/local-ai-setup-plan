"""Generate one voiceover WAV per scene from scripts/vo.json, plus durations (and word timings with ElevenLabs).

  python3 scripts/make_vo.py                              # PHASE 1 (free): local Kokoro bm_george
  python3 scripts/make_vo.py --engine elevenlabs --paid   # PHASE 2 (paid): ElevenLabs George via fal.ai (needs FAL_KEY)
  python3 scripts/make_vo.py --only s05      # re-voice one scene

Writes assets/vo-NN.wav (48 kHz mono, loudness-normalised), assets/vo.durations.json,
and assets/vo-NN.words.json ([{w, start, end}], ElevenLabs only) for word-timed reveals and captions.
"""
import json, os, pathlib, subprocess, sys, tempfile

root = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(root / "scripts"))
args = sys.argv[1:]
engine = args[args.index("--engine") + 1] if "--engine" in args else "kokoro"
if engine != "kokoro" and "--paid" not in args:
    sys.exit("Paid engine requested without --paid. Phase 1 uses Kokoro; pass --paid after the spend gate (MASTER_SPEC §1.2).")
only = args[args.index("--only") + 1] if "--only" in args else None
VOICE = {"elevenlabs": "George", "kokoro": "bm_george"}[engine]

def words_from_chars(ts):
    out, cur, start, end = [], "", None, None
    for seg in ts:
        for ch, s, e in zip(seg["characters"], seg["character_start_times_seconds"], seg["character_end_times_seconds"]):
            if ch.isspace():
                if cur:
                    out.append({"w": cur, "start": round(start, 3), "end": round(end, 3)})
                cur, start = "", None
            else:
                if start is None:
                    start = s
                cur += ch
                end = e
    if cur:
        out.append({"w": cur, "start": round(start, 3), "end": round(end, 3)})
    return out

def to_wav(src, dst):
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(src), "-ac", "1", "-ar", "48000",
                    "-af", "loudnorm=I=-18:TP=-2:LRA=7", str(dst)], check=True)

def dur(path):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(path)],
                                capture_output=True, text=True).stdout)

durf = root / "assets/vo.durations.json"
durations = json.load(open(durf)) if durf.exists() else {}
tmp = pathlib.Path(tempfile.mkdtemp())
for s in json.load(open(root / "scripts/vo.json")):
    if only and s["id"] != only:
        continue
    nn = s["id"][1:]
    wav = root / "assets" / f"vo-{nn}.wav"
    if engine == "elevenlabs":
        from fal_client import run, download, first_url
        r = run("fal-ai/elevenlabs/tts/multilingual-v2", {"text": s["text"], "voice": VOICE, "timestamps": True,
                                                         "stability": 0.45, "similarity_boost": 0.75, "style": 0.15, "speed": 1.0})
        mp3 = download(first_url(r), str(tmp / f"{nn}.mp3"))
        to_wav(mp3, wav)
        if r.get("timestamps"):
            (root / "assets" / f"vo-{nn}.words.json").write_text(json.dumps(words_from_chars(r["timestamps"])))
    else:
        cli = os.path.expanduser("~/.claude/skills/hyperframes/scripts/plugin-cli.mjs")
        env = dict(os.environ, HYPERFRAMES_PYTHON=os.path.expanduser("~/.venvs/kokoro/bin/python"))
        raw = tmp / f"{nn}.wav"
        subprocess.run(["node", cli, "tts", s["text"], "-v", VOICE, "-o", str(raw), "--json"], cwd=root, env=env, capture_output=True, check=True)
        to_wav(raw, wav)
        (root / "assets" / f"vo-{nn}.words.json").unlink(missing_ok=True)
    durations[s["id"]] = round(dur(wav), 2)
    print(s["id"], durations[s["id"]], flush=True)
json.dump(durations, open(durf, "w"), indent=1)
(root / "assets/vo.engine.json").write_text(json.dumps({"engine": engine, "voice": VOICE}))
print("total", round(sum(durations.values()), 1))
