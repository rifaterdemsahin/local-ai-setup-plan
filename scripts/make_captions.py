"""captions/en.srt from the ElevenLabs word timings (assets/vo-NN.words.json) + assets/vo.starts.json."""
import json, pathlib
root = pathlib.Path(__file__).resolve().parent.parent
starts = json.load(open(root / "assets/vo.starts.json"))
def ts(t):
    h, r = divmod(t, 3600); m, s = divmod(r, 60)
    return f"{int(h):02d}:{int(m):02d}:{int(s):02d},{int(round((s % 1) * 1000)):03d}".replace(",1000", ",999")
cues = []
for sid, t0 in starts.items():
    words = json.load(open(root / f"assets/vo-{sid[1:]}.words.json"))
    chunk = []
    for i, w in enumerate(words):
        chunk.append(w)
        text = " ".join(x["w"] for x in chunk)
        end_here = w["w"][-1] in ".?!:" or len(text) > 38 or (w["w"][-1] == "," and len(chunk) >= 4) or i == len(words) - 1
        if end_here:
            cues.append((t0 + chunk[0]["start"], t0 + chunk[-1]["end"] + .15, text))
            chunk = []
(root / "captions").mkdir(exist_ok=True)
srt = "\n".join(f"{i}\n{ts(a)} --> {ts(min(b, cues[i][0] if i < len(cues) else b))}\n{t}\n" for i, (a, b, t) in enumerate(cues, 1))
(root / "captions/en.srt").write_text(srt)
print(len(cues), "cues")
