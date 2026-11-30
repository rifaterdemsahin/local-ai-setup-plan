"""Thumbnail backgrounds via fal.ai (Nano Banana, no text in the image). Needs FAL_KEY.
Text is laid over in thumbnails.html; export PNGs with scripts/export_thumbs.sh."""
import json, pathlib, sys
from concurrent.futures import ThreadPoolExecutor
root = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(root / "scripts"))

if "--paid" not in sys.argv and "--remix" not in sys.argv:
    sys.exit("This step spends fal.ai credits. Pass --paid after the spend gate (MASTER_SPEC §1.2).")
from fal_client import run, download, first_url
P = {
 "a": "photoreal close-up of a US one hundred dollar bill torn into two uneven halves, the left smaller half lit with warm burnt-orange light, the right half in cool dark shadow, dramatic studio lighting, dark navy background, high contrast, empty space at the top and right for a headline, 16:9, no added text",
 "b": "cinematic over-the-shoulder view of a pilot's hands on the controls of a modern cockpit, glowing teal instruments, flying above clouds at dusk with a burnt-orange horizon, dark navy tones, empty space on the right for a headline, 16:9, no text, face not visible",
 "c": "small glowing paper airplane flying out of a lit circle into a vast dark navy starfield with a faint teal and amber nebula, sense of courage and the unknown, cinematic, high contrast, empty space on the left for a headline, 16:9, no text",
}
out = root / "assets/thumbs"; out.mkdir(parents=True, exist_ok=True)
def make(k):
    r = run("fal-ai/nano-banana-2", {"prompt": P[k], "aspect_ratio": "16:9", "num_images": 1, "output_format": "png"})
    download(first_url(r, "images", "image"), str(out / f"bg-{k}.png"))
    return k
with ThreadPoolExecutor(3) as ex:
    print(list(ex.map(make, P)))
(out / "prompts.json").write_text(json.dumps(P, indent=1))
