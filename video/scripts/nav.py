"""One menu for every page (MASTER_SPEC §📄 Pages). Order is the creator's: AI Studio → … → Spec.

  python3 scripts/nav.py      # rewrites the menu inside <div class="links"> / <div class="header-links"> of every page
Generators call apply() at the end of the build, so a page can never ship with an old menu.
"""
import pathlib, re

NAV = [("ai-studio-feedback.html", "🎬 AI Studio"), ("script.html", "🎙️ Script"), ("prerequisites.html", "✅ Prereqs"),
       ("broll.html", "🎞️ B-roll"), ("player.html", "▶️ Player"), ("review.html", "📝 Feedback"), ("comment.html", "📌 Comment"),
       ("stages.html", "🗺️ Stages"), ("pipeline.html", "🛤️ Pipeline"), ("claims.html", "🔎 Claims"), ("sanity.html", "🩺 Sanity"),
       ("cost.html", "💸 Cost"), ("spec.html", "📐 Spec"), ("release.html", "🚀 Release")]
PAGES = [p for p, _ in NAV]
root = pathlib.Path(__file__).resolve().parent.parent
BLOCK = re.compile(r'(<div class="(?:header-)?links">)(.*?)(</div>)', re.S)

def links(active):
    return "".join(f'<a{" class=\"on\"" if p == active else ""} href="{p}">{t}</a>' for p, t in NAV)

def apply(files=None):
    done = []
    for f in files or [root / p for p in PAGES] + [root / "player.template.html"]:
        if not f.exists():
            continue
        s = f.read_text()
        active = "player.html" if f.name == "player.template.html" else f.name
        def sub(m):
            keep = "".join(re.findall(r'<select[^>]*>.*?</select>', m.group(2), re.S))  # version pickers stay
            return m.group(1) + keep + links(active) + m.group(3)
        n = BLOCK.sub(sub, s, count=1)
        if n != s:
            f.write_text(n)
        done.append(f.name)
    return done

if __name__ == "__main__":
    print("menu applied:", ", ".join(apply()))
