"""youtube.json (title, description with chapters, sources and credits, tags) from scenes.json. Edit TITLE / LINKS / CHAPTERS here."""
import json, pathlib
root = pathlib.Path(__file__).resolve().parent.parent
TITLE = "Why 2027 Will Break Traditional Careers: Tony Robbins' 4 Survival Rules"
LINKS = {
    "Delivery Pilot community & courses on Skool (free for students)": "https://www.skool.com/delivery-pilot-8938",
    "Delivery Pilot": "https://deliverypilot.net"
}
CHAPTERS = {  # scene id → chapter title (YouTube: first at 0:00, each ≥ 10 s)
    "s01": "The 2027 career cliff",
    "s02": "Reframe: work is meaning, not just payroll",
    "s03": "Intro: Rifat Erdem Sahin",
    "s04": "History: 1812 Luddites & 1830 Swing riots",
    "s05": "Rule 1: Master the acceleration",
    "s06": "The cognitive labor inversion",
    "s07": "Fleet robotics: instant weight sync",
    "s08": "Rule 2: Build agency, not credentials",
    "s09": "Why the post-work leisure utopia fails",
    "s10": "Timeline consensus: Kurzweil, Musk & Hinton",
    "s11": "Rule 3: Retool before the shock",
    "s12": "Autonomous drift & architectural repair",
    "s13": "Craftsmanship & human taste",
    "s14": "Rule 4: Learn to build and fix what breaks",
    "s15": "The 2027 playbook (4 rules recap)",
    "s16": "Join the cockpit on Skool"
}
SOURCES = [
    ("Tony Robbins on The Diary of A CEO (via clip wc6-X5Z4hpk)", "https://youtu.be/wc6-X5Z4hpk"),
    ("US Bureau of Labor Statistics (BLS): The Recession of 2007–2009 (8.7M jobs lost)", "https://www.bls.gov/spotlight/2012/recession/"),
    ("UK Parliament Historical Records: Frame Breaking Act of 1812 & Luddite Revolts", "https://www.parliament.uk/about/living-heritage/transformingsociety/industrial-revolution/overview/luddites/"),
    ("World Economic Forum: The Future of Jobs Report", "https://www.weforum.org/reports/the-future-of-jobs-report-2023/"),
    ("Stanford HAI: AI Index Report (Enterprise & Frontier Compute Capex)", "https://aiindex.stanford.edu/report/"),
    ("Goldman Sachs Global Investment Research: Generative AI and Global Labor", "https://www.goldmansachs.com/insights/pages/generative-ai-could-raise-global-gdp-by-7-percent.html"),
    ("Ray Kurzweil: The Singularity Is Nearer (2029 AGI Forecast)", "https://www.penguinrandomhouse.com/books/217983/the-singularity-is-nearer-by-ray-kurzweil/"),
    ("Geoffrey Hinton on AI Transition Compression (New York Times)", "https://www.nytimes.com/2023/05/01/technology/ai-problems-danger-chatgpt.html"),
    ("Figure AI & Vision-Language-Action Fleet Robotics", "https://www.figure.ai/")
]
sc = json.load(open(root / "scenes.json"))
mmss = lambda s: f"{int(s // 60)}:{int(s % 60):02d}"
ch = [f"{mmss(s['start'])} {CHAPTERS[s['id']]}" for s in sc["scenes"] if s["id"] in CHAPTERS]
ch[0] = "0:00 " + ch[0].split(" ", 1)[1]
desc = f"""Tony Robbins warned that by 2027, artificial intelligence and fleet-learned robotics will fracture traditional career ladders—and the biggest shock isn't just lost paychecks, it's the loss of human agency, dignity, and purpose. Because AI is moving fast and raising what's expected of everyone's skills, we need to build with AI and learn to fix it when it breaks.

The 4 rules for 2027:
1️⃣ Master the acceleration (the $1T+ commercial carrot & geopolitical race)
2️⃣ Build agency, not credentials (shipped code & deployed agents beat static degrees)
3️⃣ Retool before the shock (8.7M jobs vanished in 2008 before workers could adapt)
4️⃣ Learn to build and fix what breaks (architecture, debugging & reliability are the moat)

👋 I'm Rifat Erdem Sahin, based in the UK. Over 20 years, I've worked with IBM, Microsoft, Goldman Sachs, Accenture, and Capgemini. My mission is helping people build and fix agentic AI systems so they can lead in this new economy. Views are entirely my own.

🧑‍✈️ Train as a Delivery Pilot: join our hands-on courses and community on Skool (free for students):
""" + "\n".join(f"👉 {k}: {v}" for k, v in LINKS.items()) + """

💬 Which rule is yours for 2027? Tell me in the comments.

⏱️ Chapters
""" + "\n".join(ch) + """

📚 Sources
""" + "\n".join(f"• {t}: {u}" for t, u in SOURCES) + """

🎬 Credit: commentary and data analysis inspired by Tony Robbins' conversation on The Diary of A CEO (via https://youtu.be/wc6-X5Z4hpk). No footage or audio from the interview is used.

🤖 Made with AI: the narration voice (ElevenLabs), background music (CassetteAI), and ambient background scenes (Nano Banana 2 + Kling) are AI-generated. Data diagrams and animations are built in HyperFrames.
"""
tags = ["AI", "Tony Robbins", "2027 AI", "future of work", "AI and jobs", "career advice 2027", "agentic AI", "build with AI",
        "AI engineering", "cognitive automation", "fleet robotics", "Ray Kurzweil 2029", "Delivery Pilot", "Rifat Erdem Sahin"]
(root / "youtube.json").write_text(json.dumps({"title": TITLE, "description": desc, "tags": tags, "categoryId": "27",
    "thumbnail": "renders/thumb.png", "captions": "captions/en.srt"}, indent=1, ensure_ascii=False))
print("youtube.json", len(desc), "chars,", len(ch), "chapters")
