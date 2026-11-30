"""youtube.json (title, description with chapters, sources and credits, tags) from scenes.json. Edit TITLE / LINKS / CHAPTERS here."""
import json, pathlib
root = pathlib.Path(__file__).resolve().parent.parent
TITLE = "How Close Is Local AI to Claude? (And My Hybrid Plan)"
LINKS = {
    "Delivery Pilot community & courses on Skool (free for students)": "https://www.skool.com/delivery-pilot-8938",
    "My local AI plan: live dashboard + break-even calculator": "https://rifaterdemsahin.github.io/local-ai-setup-plan/",
}
CHAPTERS = {  # scene id → chapter title (YouTube: first at 0:00, each ≥ 10 s)
    "s01": "18 months behind Claude?",
    "s02": "Three gaps, not one number",
    "s03": "Intro: Rifat Erdem Sahin",
    "s04": "The Claude scoreboard",
    "s05": "Part 1: the gap (cheap cards)",
    "s06": "Used RTX 3090 vs Claude Sonnet 4",
    "s07": "Part 2: speed, where local wins",
    "s08": "Fast, not smart: go hybrid",
    "s08b": "What is Jev? A traffic controller",
    "s09": "Part 3: the budget (128GB vs 512GB)",
    "s10": "Who should buy what",
    "s11": "Part 4: my rig is already running",
    "s11b": "Running it 24/7",
    "s12": "My four unknowns",
    "s13": "What Jev needs + the card ladder",
    "s14": "Recap",
    "s15": "Join Delivery Pilot on Skool",
}
SOURCES = [
    ("Source video: How Close Is Local AI To Claude? by Locally", "https://www.youtube.com/watch?v=MXze8s-7C7M"),
    ("Locally: sources and workings", "https://locallyexplains.site/how-far-behind-claude-is-local-ai/"),
    ("Artificial Analysis Intelligence Index leaderboard", "https://artificialanalysis.ai/leaderboards/models"),
    ("Qwen3.6-35B-A3B model card (SWE-bench Verified 73.4)", "https://huggingface.co/Qwen/Qwen3.6-35B-A3B"),
    ("Anthropic: Claude 4 (Sonnet 4, SWE-bench Verified 72.7%)", "https://www.anthropic.com/news/claude-4"),
    ("Kimi K3 model card (2.8T parameters)", "https://huggingface.co/moonshotai/Kimi-K3"),
    ("MacRumors: Mac Studio M5 Ultra 512GB", "https://macrumors.com/2026/10/28/mac-studio-m5-ultra-512gb-ram/"),
]
# 🔁 which iteration this upload is (MASTER_SPEC §18: every description says its version)
_V = json.load(open(root / "versions.json"))
_cur = next(v for v in _V["versions"] if v["id"] == _V["current"])
_n = int(_cur["id"].rsplit("v", 1)[1])
_ord = lambda n: f"{n}{'th' if 10 <= n % 100 <= 20 else {1: 'st', 2: 'nd', 3: 'rd'}.get(n % 10, 'th')}"
import datetime as _dt
VERSION_LINE = (f"🔁 Version: {_cur['id']}, the {_ord(_n)} iteration ({_dt.date.fromisoformat(_cur['date']).strftime('%-d %b %Y')}, {_cur.get('runtime', '')}). "
                f"What changed in every version: https://rifaterdemsahin.github.io/local-ai-setup-plan/video/script.html")
sc = json.load(open(root / "scenes.json"))
mmss = lambda s: f"{int(s // 60)}:{int(s % 60):02d}"
ch = [f"{mmss(s['start'])} {CHAPTERS[s['id']]}" for s in sc["scenes"] if s["id"] in CHAPTERS]
ch[0] = "0:00 " + ch[0].split(" ", 1)[1]
desc = f"""A used graphics card now codes like Claude did 18 months ago, but a $22,299 Mac still scores below Claude's cheapest model. So how close is local AI, really? Not one number: three gaps. Coding, reasoning and speed. Then my own plan: a Threadripper Pro 3995WX rig already running in a storage unit, my four unknowns, and a hybrid where Jev, my routing layer, decides which of my 300 bots runs on Claude and which runs locally.

AI is moving fast and raising the bar for all of us: build with it, and learn to fix it.

👋 I'm Rifat Erdem Sahin, based in the UK. I've worked with IBM, Microsoft, Goldman Sachs, Accenture and Capgemini, and I help people build and fix agentic systems, so you can adapt to the new ways of working. Views are my own.

🧑‍✈️ Build and fix AI systems with us:
""" + "\n".join(f"👉 {k}: {v}" for k, v in LINKS.items()) + """

💬 Would you run AI on premise, or at home? Tell me in the comments.

⏱️ Chapters
""" + "\n".join(ch) + """

📚 Sources (figures as published by the source, November 2026)
""" + "\n".join(f"• {t}: {u}" for t, u in SOURCES) + """
My DeepInfra figures are my current bot usage (mostly DeepSeek V4.1 Flash 1017); Claude and Gemini plans are not included.

🎬 Credit: commentary on and a condensed, re-voiced analysis of “How Close Is Local AI To Claude?” by Locally (https://www.youtube.com/watch?v=MXze8s-7C7M). No footage or audio from the original is used.

🖼️ Image credits (modified: restyled with FLUX.2-klein): GPU photo by PantheraLeo1359531, CC BY 4.0; Mac Studio by KKPCW, CC BY-SA 4.0; mini PC by Nemo bis, CC BY-SA 3.0, all via Wikimedia Commons. The rig photo is my own.

🤖 Made with AI: narration voice (ElevenLabs), background music (CassetteAI), the hook and rig motion (Nano Banana 2 + Kling) and concept illustrations (Canva AI) are AI-generated. Charts and animations are built in HyperFrames.

""" + VERSION_LINE + "\n"
tags = ["local AI", "Claude", "local LLM", "RTX 3090", "RTX 5090", "Mac Studio", "AI hardware", "self-hosted AI", "hybrid AI",
        "AI agents", "Qwen", "DeepSeek", "Threadripper", "GPU rig", "build with AI", "Delivery Pilot", "Rifat Erdem Sahin"]
(root / "youtube.json").write_text(json.dumps({"title": TITLE, "description": desc, "tags": tags, "categoryId": "27",
    "thumbnail": "renders/thumb.jpg", "captions": "captions/en.srt"}, indent=1, ensure_ascii=False))
print("youtube.json", len(desc), "chars,", len(ch), "chapters")
