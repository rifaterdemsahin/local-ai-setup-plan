"""Scene markup + reveal cues for "How Close Is Local AI to Claude? + My Local AI Plan".

anims: (selector inside scene, kind, cue, extra) — cue is a fraction of the VO line or "w:word" / "w:word#2".
  kinds: rise | riseX | pop | fade | grow | growX | drain | draw(extra=seconds)
         count(extra=[to, prefix, suffix, decimals, from?]) | to(extra={gsap vars}) | ride(extra=[path selector, seconds])
  "sel@n" picks the n-th match (0-based).
rule: which of the four parts the scene belongs to (bottom tracker); 0 = none, 5 = all (recap)
"""
import pathlib as _pl

def rule_banner(n, title):
    return f'<div class="rule-banner"><span class="rn">PART {n}</span><span class="rt">{title}</span></div>'

S = []

# 01 ── HOOK (dark) ────────────────────────────────────────────────────────────
S.append(dict(id="s01", dark=True, rule=0, kick="LOCAL AI vs CLAUDE · NOV 2026", media={"kind": "bg"}, html="""
<div class="bgshade" style="background:linear-gradient(180deg,rgba(10,16,32,.9) 0%,rgba(10,16,32,.62) 42%,rgba(10,16,32,.78) 100%)"></div>
<div class="h">Local AI is <strong>18 months</strong> behind Claude on coding.</div>
<div class="card q1" style="left:96px;top:360px;width:820px;height:470px;border-color:#0BB5A4;background:rgba(10,16,32,.9);box-shadow:0 24px 60px rgba(0,0,0,.55)">
  <div class="mono tl" style="font-size:28px">🎮 USED RTX 3090 · 24GB</div>
  <div class="num tl c1" style="font-size:150px;margin-top:24px;line-height:1">18</div>
  <p style="font-size:32px;margin-top:20px;color:#EAF2F5">months behind: codes like Claude did in May 2025.</p>
</div>
<div class="card q2" style="left:1004px;top:360px;width:820px;height:470px;border-color:#E5470E;background:rgba(10,16,32,.9);box-shadow:0 24px 60px rgba(0,0,0,.55)">
  <div class="mono" style="font-size:28px;color:#E5470E">🍎 MAC STUDIO · 512GB</div>
  <div class="num c2" style="font-size:150px;margin-top:24px;line-height:1;color:#E5470E">$22,299</div>
  <p style="font-size:32px;margin-top:20px;color:#EAF2F5">still scores below Claude's cheapest model.</p>
</div>
<div class="chip bots" style="left:96px;top:880px;background:rgba(10,16,32,.9);color:#EAF2F5;border-color:rgba(234,242,245,.5)">🤖 Live R&amp;D: which of my 300 bots can move off Claude onto my own rig?</div>
""", anims=[(".q1", "rise", "w:used", None), (".c1", "count", "w:eighteen", [18, "", "", 0]),
            (".q2", "rise", "w:twenty", None), (".c2", "count", "w:mac", [22299, "$", "", 0]), (".bots", "rise", "w:decide", None)]))

# 02 ── REFRAME + CORE MESSAGE (dark) ─────────────────────────────────────────
S.append(dict(id="s02", dark=True, rule=0, kick="THE HONEST ANSWER", html="""
<img class="cbg" src="assets/broll/canva/s02-three-gaps.png" data-layout-ignore style="position:absolute;left:0;top:0;width:1920px;height:1080px;object-fit:cover;opacity:1">
<div class="h">Not one number. <strong>Three gaps.</strong></div>
<div class="card g1" style="left:96px;top:330px;width:540px;height:260px;border-color:#0BB5A4;background:rgba(255,255,255,.05)">
  <div class="mono tl" style="font-size:28px">💻 GAP 1</div><h3 style="margin-top:24px;color:#EAF2F5">Coding</h3></div>
<div class="card g2" style="left:690px;top:330px;width:540px;height:260px;border-color:#E5470E;background:rgba(255,255,255,.05)">
  <div class="mono" style="font-size:28px;color:#E5470E">🧠 GAP 2</div><h3 style="margin-top:24px;color:#EAF2F5">Reasoning</h3></div>
<div class="card g3" style="left:1284px;top:330px;width:540px;height:260px;border-color:#0BB5A4;background:rgba(255,255,255,.05)">
  <div class="mono tl" style="font-size:28px">⚡ GAP 3</div><h3 style="margin-top:24px;color:#EAF2F5">Speed</h3></div>
<div class="quote core" style="top:650px;font-size:60px">AI raises the bar: <strong>build with it</strong> and learn to <strong>fix it</strong>. 🛠️🔧</div>
<div class="promise mono" style="position:absolute;left:96px;top:870px;font-size:30px;color:#9FB3BD;letter-spacing:.1em">4 PARTS · GAP · SPEED · BUDGET · MY PLAN</div>
""", anims=[(".cbg", "to", "w:coding", {"opacity": 0.14, "duration": 0.8, "ease": "power2.out"}), (".g1", "pop", "w:coding", None), (".g2", "pop", "w:reasoning", None), (".g3", "pop", "w:speed", None),
            (".core", "rise", "w:build", None), (".promise", "fade", "w:four", None)]))

# 03 ── CREATOR INTRO ─────────────────────────────────────────────────────────
_photo = next((p for p in ["assets/me.jpg", "assets/me.png"] if (_pl.Path(__file__).resolve().parent.parent / p).exists()), None)
_avatar = (f'<div class="avatar photo" style="background-image:url(\'{_photo}\')"></div>' if _photo else
           '<div class="avatar"><span>RES</span></div>')
S.append(dict(id="s03", dark=False, rule=0, kick="QUICK INTRO", html=f"""
<div class="intro-card">
  {_avatar}
  <div class="intro-text">
    <div class="hi">Hi, I'm <span class="tl">Rifat</span> <span class="wave">👋</span></div>
    <div class="fullname">Rifat Erdem Sahin · 📍 United Kingdom</div>
    <div class="worked mono">I'VE WORKED FOR</div>
    <div class="cos">
      <div class="co k1">IBM</div><div class="co k2">Microsoft</div><div class="co k3">Goldman Sachs</div>
      <div class="co k4">Accenture</div><div class="co k5">Capgemini</div><div class="co more">+ more</div><div class="co gh" style="display:flex;align-items:center;gap:10px;font-size:28px;padding:10px 18px;background:#0E1626;color:#F3F0E8;border-color:#0E1626"><svg width="34" height="34" viewBox="0 0 16 16" fill="#F3F0E8"><path d="M8 0C3.58 0 0 3.58 0 8c0 3.54 2.29 6.53 5.47 7.59.4.07.55-.17.55-.38 0-.19-.01-.82-.01-1.49-2.01.37-2.53-.49-2.69-.94-.09-.23-.48-.94-.82-1.13-.28-.15-.68-.52-.01-.53.63-.01 1.08.58 1.23.82.72 1.21 1.87.87 2.33.66.07-.52.28-.87.51-1.07-1.78-.2-3.64-.89-3.64-3.95 0-.87.31-1.59.82-2.15-.08-.2-.36-1.02.08-2.12 0 0 .67-.21 2.2.82.64-.18 1.32-.27 2-.27.68 0 1.36.09 2 .27 1.53-1.04 2.2-.82 2.2-.82.44 1.1.16 1.92.08 2.12.51.56.82 1.27.82 2.15 0 3.07-1.87 3.75-3.65 3.95.29.25.54.73.54 1.48 0 1.07-.01 1.93-.01 2.2 0 .21.15.46.55.38A8.013 8.013 0 0016 8c0-4.42-3.58-8-8-8z"/></svg>Top 1% on GitHub · 600+ repos</div>
    </div>
    <div class="ichip c3">🛠️ I help people build &amp; fix AI systems</div>
  </div>
</div>
<div class="certs" style="position:absolute;left:1430px;top:190px;display:flex;gap:14px;z-index:2"><img src="assets/media/src/architect.png" style="width:130px;height:130px;object-fit:contain"><img src="assets/media/src/developer.png" style="width:136px;height:136px;object-fit:contain"></div>
<div class="mission">So you can <strong>adapt to the new ways of working</strong>.</div>
<div class="own-views mono" data-layout-ignore>VIEWS ARE MY OWN</div>
""", anims=[(".intro-card", "rise", 0.02, None), (".avatar", "pop", "w:rifat", None),
            (".fullname", "fade", "w:based", .6), (".worked", "fade", "w:worked", .5),
            (".k1", "pop", "w:ibm", None), (".k2", "pop", "w:microsoft", None), (".k3", "pop", "w:goldman", None),
            (".k4", "pop", "w:accenture", None), (".k5", "pop", "w:capgemini", None), (".more", "pop", "w:capgemini", None), (".gh", "pop", "w:capgemini", None),
            (".c3", "riseX", "w:help", None), (".certs", "pop", "w:help", None), (".mission", "rise", "w:agentic", None), (".own-views", "fade", "w:views", .6)]))

# 04 ── THE SCOREBOARD (paper) ───────────────────────────────────────────────
S.append(dict(id="s04", dark=False, rule=0, kick="ARTIFICIAL ANALYSIS INTELLIGENCE INDEX v5", html="""
<img class="cbg" src="assets/broll/canva/s04-scoreboard-texture.png" data-layout-ignore style="position:absolute;left:0;top:0;width:1920px;height:1080px;object-fit:cover;opacity:0.22">
<div class="h">The scoreboard: <strong>Opus 59</strong>, Haiku 36. 📊</div>
<div class="hbars" style="left:96px;top:360px;width:1400px">
  <div class="row r1"><span>Claude Opus 5.5 · flagship</span><div style="display:flex;align-items:center;gap:28px"><div class="hb b1" style="width:1180px;background:#08897C"></div><b class="tl n1">59</b></div></div>
  <div class="row r2"><span>Claude Haiku 5.5 · cheapest</span><div style="display:flex;align-items:center;gap:28px"><div class="hb b2" style="width:720px;background:#0E1626"></div><b class="n2">36</b></div></div>
</div>
<div class="chip cmon" style="left:96px;top:800px">💻 Coding: how many months ago Claude was this good</div>
""", anims=[(".b1", "growX", "w:opus", None), (".n1", "count", "w:fifty", [59, "", "", 0]),
            (".b2", "growX", "w:haiku", None), (".n2", "count", "w:thirty", [36, "", "", 0]), (".cmon", "rise", "w:coding", None)]))

# 05 ── PART 1 GAP: cheap cards (paper) ──────────────────────────────────────
S.append(dict(id="s05", dark=False, rule=1, kick="ENTRY CARDS · US STREET PRICES, NOV 2026", html=rule_banner(1, "The gap 📏") + """
<div class="receipt rc" style="left:96px;top:320px;width:1040px">
  <div class="mono gr" style="font-size:28px">🧾 WHAT YOUR MONEY BUYS</div>
  <div class="line l1"><span>RTX 3060 · 12GB<br><span class="tl" style="font-size:28px">free chat + small scripts</span></span><b>$460</b></div>
  <div class="line l2"><span>RTX 5060 Ti · 16GB<br><span class="or" style="font-size:28px">≈ 21 months behind Claude</span></span><b>$800</b></div>
</div>
""" + '<img class="gpu" src="assets/broll/gpu.png" style="position:absolute;left:1184px;top:320px;width:640px;height:480px;object-fit:cover;border-radius:24px;box-shadow:0 24px 60px rgba(14,22,38,.18)">', anims=[(".rc", "rise", "w:twelve", None), (".gpu", "riseX", "w:gap", None), (".l1", "riseX", "w:thirty", None), (".l2", "riseX", "w:sixteen", None)]))

# 06 ── PART 1 GAP: the used 3090 (paper) ────────────────────────────────────
S.append(dict(id="s06", dark=False, rule=1, kick="SWE-BENCH VERIFIED", html="""
<div class="h">A used 3090 <strong>just passes</strong> Claude Sonnet 4.</div>
<div class="bars" style="left:180px;top:330px;height:560px;gap:100px">
  <div class="col"><div class="v num tl v1">73.4</div><div class="b b1" style="height:330px;background:#08897C"></div><div class="lbl" style="font-size:28px">QWEN3.6 35B<br>ON A USED 3090</div></div>
  <div class="col"><div class="v num v2">72.7</div><div class="b b2" style="height:322px;background:#0E1626"></div><div class="lbl" style="font-size:28px">CLAUDE SONNET 4<br>MAY 2025</div></div>
</div>
<div class="card cav" style="left:1040px;top:420px;width:784px;height:380px;border-color:#E5470E">
  <div class="mono or" style="font-size:28px">⚠️ BUT ON REASONING</div>
  <div class="num or c3" style="font-size:150px;margin-top:20px;line-height:1">34%</div>
  <p>of Opus 5.5 on the intelligence index.</p>
</div>
""", anims=[(".b1", "grow", "w:qwen", None), (".v1", "count", "w:seventy", [73.4, "", "", 1]),
            (".b2", "grow", "w:sonnet", None), (".v2", "fade", "w:sonnet", .6),
            (".cav", "rise", "w:reasoning", None), (".c3", "count", "w:reasoning", [34, "", "%", 0])]))

# 07 ── PART 2 SPEED (dark) ─────────────────────────────────────────────────
S.append(dict(id="s07", dark=True, rule=2, kick="TOKENS PER SECOND", html=rule_banner(2, "Speed: local wins ⚡") + """
<div class="hbars" style="left:96px;top:300px;width:1728px;gap:30px">
  <div class="row r1"><span>RTX 5090 · local</span><div style="display:flex;align-items:center;gap:24px"><div class="hb b1" style="width:1300px;height:44px;background:#0BB5A4"></div><b class="tl n1" style="font-size:52px">271</b></div></div>
  <div class="row r2"><span>Claude Haiku 5.5</span><div style="display:flex;align-items:center;gap:24px"><div class="hb b2" style="width:1219px;height:44px;background:#9FB3BD"></div><b class="n2" style="font-size:52px">254</b></div></div>
  <div class="row r3"><span>Claude Opus 5.5</span><div style="display:flex;align-items:center;gap:24px"><div class="hb b3" style="width:528px;height:44px;background:#9FB3BD"></div><b class="n3" style="font-size:52px">~110</b></div></div>
  <div class="row r4"><span>Used RTX 3090 · local</span><div style="display:flex;align-items:center;gap:24px"><div class="hb b4" style="width:488px;height:44px;background:#0BB5A4"></div><b class="tl n4" style="font-size:52px">102</b></div></div>
</div>
""", anims=[(".b4", "growX", "w:used", None), (".n4", "count", "w:hundred", [102, "", "", 0]),
            (".b3", "growX", "w:opus", None), (".n3", "fade", "w:opus", .6), (".b1", "growX", "w:fifty", None), (".n1", "count", "w:fifty", [271, "", "", 0]),
            (".b2", "growX", "w:faster", None), (".n2", "fade", "w:faster", .6)]))

# 08 ── PATTERN INTERRUPT: fast, not smart → hybrid (dark) ─────────────────────
S.append(dict(id="s08", dark=True, rule=2, kick="TOO MANY NUMBERS?", html="""
<img class="cbg" src="assets/broll/canva/s08-hybrid-routing.png" data-layout-ignore style="position:absolute;left:0;top:0;width:1920px;height:1080px;object-fit:cover;opacity:0.0">
<div class="h center">Remember <strong>one</strong> thing.</div>
<div class="quote q1" style="left:96px;width:1728px;max-width:none;text-align:center;top:300px;font-size:96px">⚡ Local is <strong>fast</strong>. 🧠 Not yet <span style="color:#E5470E">smart</span>.</div>
<div class="quote q2" style="left:96px;width:1728px;max-width:none;text-align:center;top:450px;font-size:80px">Can a <strong>hybrid</strong> make it smarter? 🤔</div>
<div class="chip bet" style="left:50%;transform:translateX(-50%);top:660px;font-size:44px;padding:22px 44px;background:rgba(10,16,32,.9);color:#EAF2F5;border-color:#0BB5A4">🧭 My bet: a <strong style="color:#0BB5A4">hybrid</strong>, routed by Jev</div>
""", anims=[(".q1", "rise", "w:fast", None), (".cbg", "to", "w:hybrid", {"opacity": 0.24, "duration": 1.2, "ease": "power2.out"}), (".q2", "rise", "w:hybrid", None), (".bet", "fade", "w:smarter", .8)]))

# 08b ── WHAT IS JEV? (paper) ─────────────────────────────────────────────────
S.append(dict(id="s08b", dark=False, rule=2, kick="WHAT IS JEV?", html="""
<div class="h">Jev is a <strong>traffic controller</strong> for my bots. 🚦</div>
<div class="card jt" style="left:96px;top:330px;width:380px;height:250px;text-align:center;padding:30px">
  <div style="font-size:60px">🤖</div><h3 style="margin:8px 0 0">A bot task</h3><p style="font-size:28px">arrives</p></div>
<div class="card jj" style="left:600px;top:330px;width:420px;height:250px;text-align:center;border-color:#08897C;padding:30px">
  <div style="font-size:60px">🧭</div><h3 style="margin:8px 0 0">Jev</h3><p style="font-size:28px">"How hard is it?"</p></div>
<svg width="1920" height="1080" viewBox="0 0 1920 1080" style="position:absolute;left:0;top:0" data-layout-ignore>
  <path class="j1" pathLength="1" d="M476 455 L600 455" stroke="#0E1626" stroke-width="6" fill="none" stroke-linecap="round"/>
  <path class="j2" pathLength="1" d="M1020 420 C1080 420 1080 380 1130 380" stroke="#08897C" stroke-width="6" fill="none" stroke-linecap="round"/>
  <path class="j3" pathLength="1" d="M1020 490 C1080 490 1080 530 1130 530" stroke="#0E1626" stroke-width="6" fill="none" stroke-linecap="round"/>
</svg>
<div class="card jr" style="left:1130px;top:300px;width:694px;height:150px;padding:24px 32px;border-color:#08897C">
  <div class="mono tl" style="font-size:28px">🖥️ MY RIG</div><div style="font:800 40px Outfit,sans-serif;margin-top:8px">Everyday work</div></div>
<div class="card jc" style="left:1130px;top:470px;width:694px;height:150px;padding:24px 32px">
  <div class="mono gr" style="font-size:28px">☁️ CLAUDE</div><div style="font:800 40px Outfit,sans-serif;margin-top:8px">The hard thinking</div></div>
<div class="card jw" style="left:96px;top:680px;width:1728px;height:170px;padding:30px 40px;border-color:#E5470E;display:flex;align-items:center;gap:30px">
  <div style="font-size:64px">💸</div><div><div class="mono or" style="font-size:28px">WITHOUT JEV</div><div style="font:800 44px Outfit,sans-serif;margin-top:6px">Every task goes to Claude, and so does the bill.</div></div></div>
""", anims=[(".jt", "rise", "w:task", None), (".j1", "draw", "w:task", .8), (".jj", "pop", "w:checks", None),
            (".j2", "draw", "w:road", .8), (".jr", "riseX", "w:rig", None), (".j3", "draw", "w:claude", .8), (".jc", "riseX", "w:claude", None),
            (".jw", "rise", "w:without", None)]))

# 09 ── PART 3 BUDGET (paper) ────────────────────────────────────────────────
S.append(dict(id="s09", dark=False, rule=3, kick="% OF OPUS 5.5 ON THE INDEX", html=rule_banner(3, "The budget 💷") + """
<div class="card m1" style="left:96px;top:300px;width:820px;height:480px;border-color:#08897C">
  <div class="mono tl" style="font-size:28px">📦 128GB MINI PC (EVO-X2) · $3,500</div>
  <div class="num tl c1" style="font-size:180px;margin-top:30px;line-height:1">49%</div>
  <img src="assets/broll/mini-pc.png" style="position:absolute;right:36px;top:96px;width:260px;height:180px;object-fit:cover;border-radius:18px">
  <p>of Opus: about half of Claude's general smarts.</p>
</div>
<div class="card m2" style="left:1004px;top:300px;width:820px;height:480px;border-color:#E5470E">
  <div class="mono or" style="font-size:28px">🍎 MAC STUDIO · 512GB · $22,299</div>
  <div class="num or c2" style="font-size:180px;margin-top:30px;line-height:1">33</div>
  <img src="assets/broll/mac-studio.png" style="position:absolute;right:36px;top:96px;width:260px;height:180px;object-fit:cover;border-radius:18px">
  <p>on the index: below Claude Haiku's 36.</p>
</div>
<div class="chip kimi" style="left:96px;top:830px">🏔️ Closest open model (Kimi K3.1 Pro, 78% of Opus) needs ~1.4 TB at 4-bit</div>
""", anims=[(".m1", "rise", "w:mini", None), (".c1", "count", "w:forty", [49, "", "%", 0]),
            (".m2", "rise", "w:mac", None), (".c2", "count", "w:thirty", [33, "", "", 0]), (".kimi", "rise", "w:closest", None)]))

# 10 ── WHO SHOULD BUY WHAT (paper) ─────────────────────────────────────────
S.append(dict(id="s10", dark=False, rule=3, kick="THE BUYER'S GUIDE", html="""
<div class="h">Who should buy <strong>what</strong>? 🛒</div>
<img class="cill" src="assets/broll/canva/s10-buyers-guide.png" style="position:absolute;left:96px;top:300px;width:700px;height:394px;object-fit:cover;border-radius:24px;box-shadow:0 24px 60px rgba(14,22,38,.12)">
<div class="receipt rc" style="left:836px;top:290px;width:988px;padding:36px 40px">
  <div class="line w1"><span>💬 Free chat</span><b style="font-size:40px">RTX 3060 12GB</b></div>
  <div class="line w2"><span>💻 Daily local coding</span><b style="font-size:40px">Used RTX 3090</b></div>
  <div class="line w3"><span>🧠 Half of Claude's smarts</span><b style="font-size:40px">128GB AI box</b></div>
  <div class="line w4"><span>🤖 Long agent jobs</span><b class="tl" style="font-size:40px">A Claude plan</b></div>
</div>
""", anims=[(".cill", "rise", 0.02, None), (".rc", "fade", 0.04, .4), (".w1", "riseX", "w:chat", None), (".w2", "riseX", "w:daily", None),
            (".w3", "riseX", "w:dedicated", None), (".w4", "riseX", "w:claude", None)]))

# 11 ── PART 4 MY PLAN (dark) ────────────────────────────────────────────────
_mb = """
<svg class="mb" width="620" height="300" viewBox="0 0 620 330" style="position:absolute;left:96px;top:240px" data-layout-ignore>
  <rect x="4" y="4" width="612" height="322" rx="18" fill="#0E2A2A" stroke="#0BB5A4" stroke-width="4"/>
  <rect x="40" y="40" width="150" height="150" rx="10" fill="#1B2436" stroke="#EAF2F5" stroke-width="3"/>
  <text x="115" y="108" text-anchor="middle" font-family="JetBrains Mono" font-size="22" font-weight="600" fill="#EAF2F5">3995WX</text>
  <text x="115" y="140" text-anchor="middle" font-family="JetBrains Mono" font-size="16" fill="#9FB3BD">CPU</text>
  <g fill="#2E3A52">""" + "".join(f'<rect x="{214 + i * 22}" y="40" width="12" height="150" rx="3"/>' for i in range(4)) + """</g>
  <g fill="#0BB5A4" opacity=".85">""" + "".join(f'<rect x="40" y="{212 + i * 15}" width="540" height="8" rx="3"/>' for i in range(7)) + """</g>
  <text x="580" y="70" text-anchor="end" font-family="Outfit" font-size="44" font-weight="800" fill="#EAF2F5">WRX80</text>
  <text x="580" y="104" text-anchor="end" font-family="JetBrains Mono" font-size="20" fill="#9FB3BD">MOTHERBOARD</text>
  <text x="580" y="134" text-anchor="end" font-family="JetBrains Mono" font-size="20" fill="#9FB3BD">7 × PCIe SLOTS</text>
</svg>
<div class="mono mbl" style="position:absolute;left:96px;top:552px;font-size:24px;color:#0BB5A4;letter-spacing:.08em">🧩 STEP 1 · THE MOTHERBOARD</div>"""
_gpu = lambda i: f"""
<div class="gpu gp{i}" style="position:absolute;left:{780 + i * 148}px;top:240px;width:136px;height:290px;border-radius:14px;
  {'background:rgba(11,181,164,.22);border:4px solid #0BB5A4' if i == 0 else 'background:rgba(10,16,32,.6);border:3px dashed rgba(234,242,245,.45)'};text-align:center;padding-top:22px">
  <div style="width:84px;height:84px;margin:0 auto;border-radius:50%;border:6px solid {'#0BB5A4' if i == 0 else 'rgba(234,242,245,.35)'}"></div>
  <div style="width:84px;height:84px;margin:14px auto 0;border-radius:50%;border:6px solid {'#0BB5A4' if i == 0 else 'rgba(234,242,245,.35)'}"></div>
  <div class="mono" style="font-size:20px;margin-top:16px;color:{'#EAF2F5' if i == 0 else '#9FB3BD'}">{'6900 XT' if i == 0 else '+16GB'}</div></div>"""
S.append(dict(id="s11", dark=True, rule=4, kick="ALREADY RUNNING", media={"kind": "bg"}, html=rule_banner(4, "My local AI plan 🖥️") + """
<div class="bgshade" style="background:linear-gradient(180deg,rgba(10,16,32,.86) 0%,rgba(10,16,32,.7) 45%,rgba(10,16,32,.92) 100%)"></div>
""" + _mb + "".join(_gpu(i) for i in range(7)) + """
<div class="mono gpl" style="position:absolute;left:780px;top:552px;font-size:24px;color:#0BB5A4;letter-spacing:.08em">🎮 STEP 2 · GRAPHICS CARDS: 1 NOW → GOAL 7</div>
<div class="stats" style="top:610px">
  <div class="st s3"><div class="num c3" style="color:#E5470E;font-size:110px">£450</div><p>a month: storage<br>unit (already paying)</p></div>
  <div class="st s4"><div class="num tl c4" style="font-size:110px">£0</div><p>electricity<br>(for now ⚠️)</p></div>
  <div class="st s1"><div class="num tl c1" style="font-size:96px">3995WX</div><p>Threadripper Pro<br>on WRX80</p></div>
  <div class="st s2"><div class="num tl c2" style="font-size:110px">1×</div><p>Radeon 6900 XT<br>→ goal 7 cards, 112GB+</p></div>
</div>
<div class="chip cons" style="top:880px;left:96px;background:rgba(10,16,32,.9)">⚠️ Free power can end: a worse unit at £450 is still an option</div>
""", anims=[(".s3", "rise", "w:fifty", None), (".s4", "rise", "w:free", None), (".cons", "fade", "w:leave", .8),
            (".mb", "rise", "w:motherboard", None), (".mbl", "fade", "w:motherboard", .6), (".s1", "rise", "w:threadripper", None),
            (".gp0", "pop", "w:graphics", None)] + [(f".gp{i}", "fade", "w:graphics", .3 + .1 * i) for i in range(1, 7)] +
           [(".gpl", "fade", "w:graphics", .6), (".s2", "rise", "w:starting", None)]))

# 11b ── RUNNING 24/7: the operation (paper) ─────────────────────────────────
_m = lambda cls, left, e, t, b: f"""
<div class="card {cls}" style="left:{left}px;top:560px;width:520px;height:300px;border-color:#08897C">
  <div style="font-size:64px">{e}</div><h3 style="margin-top:14px">{t}</h3><p style="font-size:28px">{b}</p></div>"""
S.append(dict(id="s11b", dark=False, rule=4, kick="24/7 OPERATIONS", html="""
<div class="h">Agents are here to stay: <strong>run it like ops</strong>.</div>
<div class="num tl big247" style="position:absolute;left:96px;top:300px;font-size:200px;line-height:1">24/7</div>
<img class="lr" src="assets/broll/canva/s11b-rig-storage-unit.png" style="position:absolute;left:760px;top:250px;width:1064px;height:270px;object-fit:cover;object-position:50% 55%;border-radius:24px;box-shadow:0 24px 60px rgba(14,22,38,.18)">
<div class="chip ill" style="left:1500px;top:460px;font-size:28px;padding:6px 18px;background:rgba(10,16,32,.85);color:#EAF2F5;border-color:rgba(234,242,245,.5)">illustrative</div>
<div class="mono lr2" style="position:absolute;left:96px;top:510px;font-size:28px;color:#5F6A7D;letter-spacing:.06em">🏗️ BUILT FOR THE LONG RUN</div>
""" + _m("o1", 96, "🔥", "Heat", "Open-air frame, temps under 24/7 load") + _m("o2", 700, "🌐", "Internet", "The link every bot depends on") + _m("o3", 1304, "⚙️", "Workload", "Queues and GPU load across 300 bots"),
    anims=[(".big247", "pop", "w:clock", None), (".lr", "fade", "w:machine", .8), (".ill", "fade", "w:machine", .8), (".lr2", "fade", "w:long", .8), (".o1", "rise", "w:heat", None), (".o2", "rise", "w:internet", None), (".o3", "rise", "w:workload", None)]))

# 12 ── MY UNKNOWNS (paper) ──────────────────────────────────────────────────
_u = lambda cls, left, top, color, label, title, body: f"""
<div class="card {cls}" style="left:{left}px;top:{top}px;width:840px;height:280px;border-color:{color}">
  <div class="mono" style="font-size:28px;color:{'#C2410C' if color == '#E5470E' else '#08897C'}">{label}</div>
  <div style="font:800 46px/1.1 Outfit,sans-serif;margin-top:16px">{title}</div>
  <p style="font-size:28px">{body}</p>
</div>"""
S.append(dict(id="s12", dark=False, rule=4, kick="FOUR UNKNOWNS", html="""
<div class="h">What I <em>don't know</em> yet. ❓</div>""" +
    _u("u1", 96, 300, "#E5470E", "❓ 1 · VOLUME (MY USAGE)", "3.34B tokens · $34.79", "Current bot figures (DeepInfra, mostly DeepSeek). Claude + Gemini plans not included.") +
    _u("u2", 984, 300, "#E5470E", "❓ 2 · AMD SPEED", "These benchmarks are NVIDIA", "People use what they have, or what they can get on eBay.") +
    _u("u3", 96, 620, "#E5470E", "❓ 3 · MODELS AT ONCE", "How many run in 112GB+?", "And does running several make sense?") +
    _u("u4", 984, 620, "#E5470E", "❓ 4 · CLIENTS OR MY USE CASES", "Enough to cover storage + hardware?", "Any bots, not just £225 email bots."),
    anims=[(".u1", "pop", "w:volume", None), (".u2", "pop", "w:amd", None), (".u3", "pop", "w:models", None), (".u4", "pop", "w:sense", None)]))

# 13 ── WHAT NEEDS TO HAPPEN: hybrid router + card ladder (paper) ──────────────
_rungs = [("1 GPU", "16GB · now"), ("3 GPUs", "48GB+"), ("5 GPUs", "80GB+"), ("7 GPUs", "112GB+")]
_lad = "".join(f"""
<div class="card g{i}" style="left:{96 + i * 440}px;top:640px;width:390px;height:170px;padding:26px 30px;border-color:{'#08897C' if i == 0 else 'rgba(14,22,38,.12)'}">
  <div class="num {'tl' if i == 0 else ''}" style="font-size:64px;line-height:1">{t}</div><p style="font-size:28px;margin-top:8px">{s}</p></div>""" +
  (f'<div class="gar{i}" style="position:absolute;left:{96 + i * 440 + 396}px;top:690px;font:800 48px Outfit,sans-serif;color:#5F6A7D">→</div>' if i < 3 else "")
  for i, (t, s) in enumerate(_rungs))
S.append(dict(id="s13", dark=False, rule=4, kick="WHAT NEEDS TO HAPPEN", html="""
<div class="h">What <strong>Jev</strong> needs, then <strong>one card at a time</strong>.</div>
<div class="card n1" style="left:96px;top:300px;width:540px;height:270px;border-color:#08897C"><div style="font-size:56px">📏</div><h3 style="margin-top:10px">Judge the task</h3><p style="font-size:28px">How hard is it?</p></div>
<div class="card n2" style="left:690px;top:300px;width:540px;height:270px;border-color:#08897C"><div style="font-size:56px">🔌</div><h3 style="margin-top:10px">Both connected</h3><p style="font-size:28px">Claude and the rig</p></div>
<div class="card n3" style="left:1284px;top:300px;width:540px;height:270px;border-color:#08897C"><div style="font-size:56px">🧾</div><h3 style="margin-top:10px">Logs</h3><p style="font-size:28px">To check its choices</p></div>
""" + _lad + """
<div class="chip gate" style="left:96px;top:880px">🔒 Each step unlocked by 2 signed clients, or bots doing meaningful work</div>
""", anims=[(".n1", "rise", "w:judge", None), (".n2", "rise", "w:connected", None), (".n3", "rise", "w:logs", None),
            (".g0", "pop", "w:one#2", None), (".gar0", "fade", "w:three#2", .4), (".g1", "pop", "w:three#2", None),
            (".gar1", "fade", "w:five", .4), (".g2", "pop", "w:five", None), (".gar2", "fade", "w:seven", .4), (".g3", "pop", "w:seven", None),
            (".gate", "rise", "w:unlocked", None)]))

# 14 ── RECAP (paper, centred) ───────────────────────────────────────────────
S.append(dict(id="s14", dark=False, rule=5, kick="RECAP", html="""
<div class="h center">The recap, in plain words 🧭</div>
<div class="rules center" style="top:290px;gap:30px;font-size:60px">
  <div class="r r1" style="font-size:60px"><span class="n">1</span><span style="white-space:nowrap">📏 Codes like Claude did ~18 months ago</span></div>
  <div class="r r2" style="font-size:60px"><span class="n">2</span><span style="white-space:nowrap">⚡ Already faster than Claude</span></div>
  <div class="r r3" style="font-size:60px"><span class="n">3</span><span style="white-space:nowrap">💾 Smarter = more memory = more money</span></div>
  <div class="r r4" style="font-size:60px"><span class="n">4</span><span style="white-space:nowrap">🧭 Accept the unknowns, build in small steps</span></div>
</div>
<div class="sub center q" style="left:0;width:1920px;max-width:none;text-align:center;top:880px;color:#0E1626;font-weight:700">Would you run AI on premise, or at home? 💬 Tell me in the comments.</div>
""", anims=[(".r1", "rise", "w:codes", None), (".r2", "rise", "w:faster", None), (".r3", "rise", "w:memory", None),
            (".r4", "rise", "w:unknowns", None), (".q", "fade", "w:premise", .8)]))

# 15 ── CTA (dark, centred) ──────────────────────────────────────────────────
S.append(dict(id="s15", dark=True, rule=0, kick="", media={"kind": "bg"}, html="""
<div class="bgshade light"></div>
<div class="cta c-cta">
  <div class="skl" style="display:inline-block;background:#FFFFFF;border-radius:22px;padding:16px 34px;margin-bottom:22px"><img src="assets/media/src/logo-skool.png" style="height:72px;display:block"></div>
  <div class="cta-kicker mono">🎓 DELIVERY PILOT ON SKOOL</div>
  <div class="cta-title">Build &amp; fix AI</div>
  <div class="cta-sub">Free for students · link in the description</div>
  <div class="cta-row"><span class="cta-pill">JOIN ON SKOOL ↗</span></div>
  <div class="cta-link mono">skool.com/delivery-pilot-8938</div>
</div>
<div class="sub center bye" style="left:0;width:1920px;max-width:none;text-align:center;top:930px;color:#9FB3BD">✈️ See you in the cockpit.</div>
""", anims=[(".c-cta", "rise", 0.05, None), (".bye", "fade", "w:cockpit", .8)]))
