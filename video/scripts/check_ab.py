"""Check the YouTube A/B test (Test & Compare) against the planned kit, and update the pipeline status.

  python3 -I scripts/check_ab.py          # compare perf/ab_check.json (what Studio shows) with perf/ab.json (the plan) + API facts

Why two sources: the YouTube Data API can't start or read Test & Compare, so what Studio shows is recorded in
perf/ab_check.json by a read-only look at https://studio.youtube.com/video/<id>/edit (Claude in Chrome, the creator's
session: read the "A/B testing titles" list, the thumbnail test count, each status + tooltip reason, and "AI use").
The API adds what it can confirm: the live title, privacy and the scheduled publish time.
Writes perf/pipeline_status.json (ab_test_started, synthetic_content_ticked, ab_issues) so /pipeline.html shows it.
"""
import json, pathlib, subprocess, sys

root = pathlib.Path(__file__).resolve().parent.parent
plan = json.load(open(root / "perf/ab.json"))
seen = json.load(open(root / "perf/ab_check.json"))
st_path = root / "perf/pipeline_status.json"
status = json.load(open(st_path)) if st_path.exists() else {}
norm = lambda s: " ".join(s.replace("’", "'").split()).lower()

issues = []
want = [t["title"] for t in plan["titles"]]
got = seen.get("titles_test", {}).get("titles", [])
for i, w in enumerate(want):
    g = got[i] if i < len(got) else None
    if g is None:
        issues.append(f'title {i + 1} missing in the Studio test (want: "{w}")')
    elif norm(g) != norm(w):
        issues.append(f'title {i + 1} in Studio is "{g}", planned "{w}"')
nthumb = seen.get("thumbnail_test", {}).get("count", 0)
if nthumb != len(plan["thumbnails"]):
    issues.append(f"thumbnail test has {nthumb} images, planned {len(plan['thumbnails'])}")
if not seen.get("saved", False):
    issues.append("Studio had unsaved changes")
for k in ("titles_test", "thumbnail_test"):
    t = seen.get(k, {})
    if t.get("status", "").lower() == "ineligible":
        print(f"  note: {k} is Ineligible ({t.get('reason', '?')}); it starts when the video is public")

api = {}
try:   # API facts (best effort; needs the Key Vault token)
    out = subprocess.run([sys.executable, "-I", str(root / "scripts/publish_youtube.py"), "verify", plan["video_id"]], capture_output=True, text=True, timeout=120).stdout
    api = json.loads(out[out.index("{"):]) if "{" in out else {}
except Exception as e:
    print("  ! API check skipped:", e)
if api and norm(api.get("title", "")) != norm(want[0]):
    issues.append(f'live title is "{api.get("title")}", planned default "{want[0]}"')

status.update({"ab_test_started": nthumb > 0 or bool(got), "synthetic_content_ticked": seen.get("ai_use") == "Yes",
               "ab_issues": issues, "ab_checked_at": seen.get("checked_at"),
               "ab_eligibility": seen.get("titles_test", {}).get("reason") or seen.get("thumbnail_test", {}).get("reason")})
st_path.write_text(json.dumps(status, indent=1, ensure_ascii=False) + "\n")
print(f"A/B: {nthumb} thumbnails, {len(got)} titles in Studio · AI use: {seen.get('ai_use')} · live: {api.get('privacy', '?')}")
print("issues:" if issues else "no issues", *[f"\n  - {x}" for x in issues])
sys.exit(1 if issues else 0)
