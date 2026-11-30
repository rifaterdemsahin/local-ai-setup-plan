"""Music bed + sound effects via fal.ai (needs FAL_KEY).

  python3 scripts/make_audio.py            # SFX (if missing) + music (if missing) + ducked mix
  python3 scripts/make_audio.py --remix    # only rebuild the ducked music from existing cues (after a VO / timing change)
  python3 scripts/make_audio.py --force    # regenerate everything
  python3 scripts/make_audio.py --paid --single   # ONE music track sized to the edit (looped with a crossfade past 180 s), no SFX
  python3 scripts/make_audio.py --remix --single  # re-fit that track after a timing change (free)

Outputs: assets/sfx/<name>.wav, assets/music/act-<x>.wav, assets/music.wav (full length, ducked under the voice).
Run AFTER build_composition.py (needs scenes.json for timing), then build again so index.html picks up the audio.
"""
import json, pathlib, subprocess, sys, tempfile

root = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(root / "scripts"))

if "--paid" not in sys.argv and "--remix" not in sys.argv:
    sys.exit("This step spends fal.ai credits. Pass --paid after the spend gate (MASTER_SPEC §1.2).")
args = sys.argv[1:]
force, remix = "--force" in args, "--remix" in args

SFX = {  # name: (prompt, seconds)
    "whoosh": ("very soft airy cinematic whoosh, scene transition, clean, no music", 1.2),
    "tick":   ("fast mechanical counter tick roll ending in a soft bright ding, UI sound", 1.5),
    "thud":   ("deep soft impact thud, rubber stamp hitting paper, punchy, short", 0.8),
    "swell":  ("short rising synth swell, subtle, clean, data chart growing", 1.4),
    "marker": ("thick marker pen scratching a line across paper, quick", 0.9),
    "jet":    ("jet airplane flying past quickly, cinematic pass-by, doppler", 3.0),
    "chime":  ("warm bright two-note chime, positive notification, brand sonic logo, clean", 1.6),
    "rise":   ("gentle airy riser, hopeful, building anticipation", 2.5),
}
ACTS = [  # (name, first scene, prompt)
    ("a", "s01", "minimal documentary underscore, 90 BPM, muted felt piano and a low soft synth pulse, tense and serious, sparse, no drums, no vocals"),
    ("b", "s06", "documentary underscore, 96 BPM, warm piano arpeggio over soft pulsing synth, quietly hopeful, light percussion, no vocals"),
    ("c", "s09", "driving modern documentary underscore, 100 BPM, pulsing synth bass, clean plucks and light drums, focused and confident, no vocals"),
    ("d", "s15", "cinematic ambient underscore, wide airy pads and soft piano, sense of wonder and courage, slow build to a warm resolve, no vocals"),
]

def sh(*cmd):
    subprocess.run(cmd, check=True)

def dur(p):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(p)], capture_output=True, text=True).stdout)

tmp = pathlib.Path(tempfile.mkdtemp())
(root / "assets/sfx").mkdir(parents=True, exist_ok=True)
(root / "assets/music").mkdir(parents=True, exist_ok=True)

SINGLE = "--single" in args   # ONE track sized to the final edit, no SFX (cost control; cassetteai max 180 s → looped with a crossfade)
SINGLE_PROMPT = ("modern documentary underscore, 92 BPM, warm felt piano and soft pulsing synth, light brushed percussion, "
                 "focused and quietly hopeful, steady energy with no big drops, loopable, no vocals")
if not remix and not SINGLE:
    from fal_client import run, download, first_url
    for name, (prompt, secs) in SFX.items():
        out = root / f"assets/sfx/{name}.wav"
        if out.exists() and not force:
            continue
        r = run("fal-ai/elevenlabs/sound-effects/v2", {"text": prompt, "duration_seconds": secs, "prompt_influence": 0.5})
        src = download(first_url(r), str(tmp / f"{name}.mp3"))
        sh("ffmpeg", "-v", "error", "-y", "-i", src, "-ac", "2", "-ar", "48000", "-af", "loudnorm=I=-20:TP=-3", str(out))

sc = json.load(open(root / "scenes.json"))
start = {s["id"]: s["start"] for s in sc["scenes"]}
total = sc["total"]
XF = 3.0
spans = []
for i, (name, sid, prompt) in enumerate(ACTS):
    a = start[sid]
    b = start[ACTS[i + 1][1]] if i + 1 < len(ACTS) else total
    spans.append((name, a, b - a + (XF if i + 1 < len(ACTS) else 0)))

if SINGLE:
    src_track = root / "assets/music/main.wav"
    if not remix and (force or not src_track.exists()):
        from fal_client import run, download, first_url
        r = run("cassetteai/music-generator", {"prompt": SINGLE_PROMPT, "duration": min(180, int(total) + 2)})
        raw = download(first_url(r, "audio_file", "audio"), str(tmp / "main.wav"))
        sh("ffmpeg", "-v", "error", "-y", "-i", raw, "-ac", "2", "-ar", "48000", str(src_track))
    L, XS = dur(src_track), 6.0
    n = 1
    while n * L - (n - 1) * XS < total:
        n += 1
    chain, prev = [], "[0]"
    for k in range(1, n):
        chain.append(f"{prev}[{k}]acrossfade=d={XS}:c1=tri:c2=tri[x{k}]")
        prev = f"[x{k}]"
    chain.append(f"{prev}atrim=0:{total:.2f},afade=t=in:d=1.5,afade=t=out:st={total - 4:.2f}:d=4[bed]")
    bed = tmp / "bed.wav"
    sh("ffmpeg", "-v", "error", "-y", *sum([["-i", str(src_track)] for _ in range(n)], []), "-filter_complex", ";".join(chain), "-map", "[bed]", "-ar", "48000", str(bed))
elif not remix:
    for name, a, length in spans:
        out = root / f"assets/music/act-{name}.wav"
        if out.exists() and not force and dur(out) >= length - 0.5:
            continue
        prompt = next(p for n, _, p in ACTS if n == name)
        r = run("cassetteai/music-generator", {"prompt": prompt, "duration": int(length) + 2})
        src = download(first_url(r, "audio_file", "audio"), str(tmp / f"act-{name}.wav"))
        sh("ffmpeg", "-v", "error", "-y", "-i", src, "-ac", "2", "-ar", "48000", str(out))

# ── assemble: place each act at its start, fade edges, sum → raw bed
inputs, filters = [], []
if SINGLE:
    spans = []
for i, (name, a, length) in enumerate(spans):
    inputs += ["-i", str(root / f"assets/music/act-{name}.wav")]
    fi = 0 if i == 0 else XF
    filters.append(f"[{i}]atrim=0:{length:.2f},afade=t=in:d={fi or 0.01},afade=t=out:st={max(length - XF, 0):.2f}:d={XF},adelay={int(a * 1000)}|{int(a * 1000)}[m{i}]")
filters.append("".join(f"[m{i}]" for i in range(len(spans))) + f"amix=inputs={len(spans)}:normalize=0,atrim=0:{total:.2f},afade=t=out:st={total - 4:.2f}:d=4[bed]")
if not SINGLE:
    bed = tmp / "bed.wav"
    sh("ffmpeg", "-v", "error", "-y", *inputs, "-filter_complex", ";".join(filters), "-map", "[bed]", "-ar", "48000", str(bed))

# ── voice bus at its real positions (for side-chain ducking)
vo_inputs, vo_f = [], []
audio_starts = json.load(open(root / "assets/vo.starts.json"))
for i, (sid, t) in enumerate(audio_starts.items()):
    vo_inputs += ["-i", str(root / f"assets/vo-{sid[1:]}.wav")]
    vo_f.append(f"[{i}]aformat=channel_layouts=stereo,adelay={int(t * 1000)}|{int(t * 1000)}[v{i}]")
vo_f.append("".join(f"[v{i}]" for i in range(len(audio_starts))) + f"amix=inputs={len(audio_starts)}:normalize=0,apad,atrim=0:{total:.2f}[vo]")
vobus = tmp / "vo.wav"
sh("ffmpeg", "-v", "error", "-y", *vo_inputs, "-filter_complex", ";".join(vo_f), "-map", "[vo]", "-ar", "48000", str(vobus))

# ── duck the bed under the voice, then sit it ~20 dB below the voice
sh("ffmpeg", "-v", "error", "-y", "-i", str(bed), "-i", str(vobus), "-filter_complex",
   "[0]loudnorm=I=-30:TP=-8[b];[b][1]sidechaincompress=threshold=0.02:ratio=6:attack=40:release=600:makeup=1[out]",
   "-map", "[out]", "-ar", "48000", str(root / "assets/music.wav"))
sh("ffmpeg", "-v", "error", "-y", "-i", str(root / "assets/music.wav"), "-c:a", "libmp3lame", "-b:a", "192k", str(root / "assets/music.mp3"))
(root / "assets/music.wav").unlink()
print("assets/music.mp3", round(dur(root / "assets/music.mp3"), 1), "s")
