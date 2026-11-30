# 🧭 MASTER SPEC: the "Chart-Paper Explainer" video style

The reusable recipe for turning **any talk or video (any language)** into an **English, voice-led, data explainer** in the chart-paper / dark-cockpit style used by [junior-dev-pilots](https://github.com/rifaterdemsahin/junior-dev-pilots) and [november-2026-last-video](https://github.com/rifaterdemsahin/november-2026-last-video).

**How to read it:** the sections follow the order a video is made in, from picking a source to the YouTube upload. Read top to bottom for a new video. A per-video `SPEC.md` holds only what is **specific** to that video (source, thesis, scenes, sources to verify); everything else lives here. On every video site this file is readable at **📐 Spec** (`/spec.html`).

| Part | Sections |
|---|---|
| 🧭 **A · The style** | 1 What this style is · 2 Ways of working |
| 🛤️ **B · The pipeline** | 3 Stages, time and money · 4 Stage 0 research + outlier gate · 5 Setup (tools, keys, repo) |
| ✍️ **C · Making the video** | 6 Script rules · 7 Design system · 8 Timing and motion · 9 Voiceover · 10 B-roll |
| 🔁 **D · Rounds** | 11 Phase 1 free drafts · 12 Review loop · 13 Spend gate · 14 Phase 2 paid polish · 15 QA gate + render feedback |
| 📄 **E · Pages and delivery** | 16 The pages and the menu · 17 Web hosting · 18 YouTube |
| ✅ **F · Reference** | 19 Banned · 20 New video checklist · 21 Lessons log |

---

# 🧭 A · THE STYLE

## 1. 🎬 What this style is

| | |
|---|---|
| 📐 **Format** | 16:9, 1920×1080, 30 fps, 4–18 min long-form (+ optional 45 s shorts) |
| 💡 **Core message** | **AI is moving fast and raising what's expected of everyone's skills: we need to build with AI and learn to fix it.** Every video carries it, whatever the topic (§6 rule 10). |
| 🦴 **Spine** | One thesis, argued with real numbers, scene by scene. Every scene = one voice line + one picture of one idea. |
| 🎙️ **Voice** | English narrator drives the clock. No on-camera presenter. |
| 🎨 **Look** | Light *chart paper* for numbers and story; *dark cockpit* for turning points and the close. Orange = the decline / the loser. Teal = the upswing / the winner. |
| ⚙️ **Engine** | [HyperFrames](https://hyperframes.heygen.com): HTML + CSS + GSAP on a paused, seekable timeline → MP4. |
| 🌐 **Delivery** | A video site (review tool, player, 13 pages, MP4s) on Fly.io or GitHub Pages; repo on GitHub. |
| 🧾 **Honesty** | Every figure is sourced in `SPEC.md §Sources` and in the YouTube description (not on screen: the creator prefers clean frames). The source's own caveats stay in the narration. |

## 2. 🤝 Ways of working

0. 🚦 **Pass the outlier gate first** (views ≥ 20× subscribers, `check_outlier.py`, §4), then **start from research**: pick a high-response outlier in the field with the youtube-research Outlier Scout. The creator's core message and learning points come in during the reviews.
1. 📦 **One repo per video, one site per video**, built from this kit. `SPEC.md` holds only what is specific to the video; this file holds the rest.
2. 🚀 **Every change is committed, pushed and deployed**, in both phases. No local-only states. Commit messages end with the co-author line.
3. 🔁 **Review loop:** the creator watches on the review site (📝 Feedback, `/review.html`), leaves timecoded notes, then uses **📋 Copy prompt** on 🗺️ Stages (or 📋 Copy for Claude) and pastes it in chat. Each round becomes `draft-vN+1` in the version picker; notes are logged in `FEEDBACK.md`.
4. 🔎 **Fact-check everything**, creator notes included: a claim without a primary source is reworded to what can be verified and raised as an open question.
5. 💳 **Money:** nothing paid before the spend gate. After it: live prices → estimate → stay inside the cap → log every call → `/cost.html`. Keys only from Azure Key Vault into a session-only env file; never in git, docs, logs, prompts or chat. A key pasted in chat is used session-only and should be rotated.
6. ⏳ **Long jobs** run in the background with `set -o pipefail`; tell the creator what is running and what it costs.
7. 📺 **After the fal.ai content generation, auto upload in private mode and check content claims** (creator's rule, 2026-11-29): before upload, every claim on `/claims.html`; after upload, the Studio claims page must say no claims. Once the paid build passes QA: re-check every claim against its source (§18 step 0), render the delivery file, upload it **private** without waiting for another go-ahead. **Going public, or scheduling a release, needs the creator's explicit say-so**; **release time depends on the existing schedule** (creator's rule, 2026-11-30): run `publish_youtube.py recent`, take the **latest** date among the channel's public *and scheduled* videos, and propose **that date + 2 days** (UK evening, 19:00–23:00). Always append after the last one; never slot a video between two already scheduled.
7a. ♻️ **Every new draft after the first upload replaces the YouTube upload** (creator's rule, 2026-11-30): once a video is uploaded, each later approved draft gets a delivery render (`-q delivery`), fresh metadata (chapters move when scenes change), a new **private** upload, `verify`, the Studio claims check, and only then `delete <old id>` of the previous private upload (§18 *Replace a version*). Update `youtube.json`, `perf/claims.json` (`video.id`) and every page link to the new id. Never replace a video that is public or scheduled without the creator's say-so.
8. 📄 **One menu, real pages** (creator's rule, 2026-11-30): every page carries the same top menu, in this order, and every item opens its own HTML page: 🎬 AI Studio · 🎙️ Script · ✅ Prereqs · 🎞️ B-roll · ▶️ Player · 📝 Feedback · 📌 Comment · 🗺️ Stages · 🛤️ Pipeline · 🔎 Claims · 🩺 Sanity · 💸 Cost · 📐 Spec, plus 🚀 Release once the final is approved (§16).
9. 🗣️ **Feedback at every render** (creator's rule, 2026-11-30): after each render, the agent watches its own output (snapshots of every changed scene + frames pulled from the MP4 + loudness) and gives **its own feedback** in the round report: what it checked, what looks right, what is still weak, and what it would change next. The same points go into `perf/recommendations.json`, so `/sanity.html` shows them.
10. 📋 **Every round ends with a report:** live URL, version, runtime, scene count, spend so far (paid stages), what changed per note, the agent's render feedback (rule 9), claims dropped or fixed, open questions. Then wait for review.
11. 📐 **Update this MASTER_SPEC at the end of every task** with what was learned (§21), in work-and-meaning, and copy it into the video's repo.

---

# 🛤️ B · THE PIPELINE

## 3. 🗺️ Stages, time and money

**Principle: no money is spent until the words, the structure and the layout are approved.** Every change in Phase 1 costs nothing, so iterate there as much as needed. Paid assets (voice, music, footage) are expensive to throw away: a script change after Phase 2 means paying again for the voice of every changed scene, plus a music remix.

```
PHASE 1 · FREE DRAFTS (Kokoro)                                   ┃ GATE ┃  PHASE 2 · PAID POLISH (fal.ai)
URL → outlier gate → download → transcribe → script → Kokoro VO  ┃  💳  ┃  ElevenLabs VO (+word timings) → music
    → compose → check → render draft-vN → ship → review ─┐       ┃      ┃  → hero media → thumbnails + captions
                     ▲                                   │       ┃      ┃  → render → ship → 1 review → delivery
                     └──────────── feedback ─────────────┘       ┃      ┃  → private YouTube upload + claims check
```

| # | Stage | Phase | What happens |
|---|---|---|---|
| 0 | 🔬 Research | creator | Outlier gate, pick the source (§4) |
| 1 | ✍️ Draft rounds | free | Kokoro voice, estimated word timing, as many rounds as needed (§11–12) |
| 2 | 💳 Spend gate | approval | Budget, key, live prices, estimate (§13) |
| 3 | 🎙️ Paid build | paid | ElevenLabs voice, music, hero media, captions (§14) |
| 4 | ✨ Polish review | paid, small | Re-voice changed scenes only, free music refit |
| 5 | 🎬 Delivery render | free | `-q delivery`, 1080p |
| 6 | 📺 YouTube | free | Claims, metadata, thumbnail, private upload, Studio check, then after the creator's approval: schedule + 🚀 release checklist (§18, §18.2) |

### ⏱️ Expected cost per stage

**The clock starts when the GitHub repo is created** (`gh api repos/<owner>/<repo> --jq .created_at`). Everything before that is **stage 0, research**, which isn't logged. Measured on transformers (5:37 explainer, 16 scenes, repo created 2026-11-29 00:49:41 UTC):

- **Agent time:** from the start of a round to its shipped commit, including the machine jobs. The first round starts at repo creation, so it includes the creator writing the brief.
- **Elapsed:** time from repo creation to the end of the stage.
- **Creator review time:** the time between rounds is counted separately.

| Stage | Agent time (measured) | Machine time inside it | Elapsed from repo creation | Money (measured) | Expect next time |
|---|---|---|---|---|---|
| **0 · Research · reverse response marketing** (Outlier Scout, creator picks one; §4) | **unknown**: creator, before the repo exists | – | before +0 | $0 (not logged) | log it next time: note the start time in the brief |
| 1 · Draft rounds: brief + first draft (repo + README brief 4 min; download, whisper, verify, script, Kokoro, 16 scenes, QA, render, deploy) | 22 min | 4 min (Kokoro 1:47, render 1:41) | draft-v1 live at **+22 min** | $0 | 20–30 min, $0 |
| 1 · Draft rounds: each later round (notes → re-voice changed scenes → rebuild → render → deploy) | 13 min | 4 min (two renders) | draft-v2 live at +5 h 59 min (after an overnight review) | $0 | 10–15 min per round, $0 |
| 2 · Spend gate (key into a session-only env file, live prices, estimate) | 2 min | 0 | +6 h 33 min | $0 | 2–5 min, $0 |
| 3 · Paid build (ElevenLabs voice, stills, 1 music track, 2 × 5 s Kling + free extension, cost page, render, deploy) | 14 min | 10 min (voice 1:39, stills + music 0:32, Kling + extension 6:02, render 1:53) | draft-v3 live at +6 h 47 min | **$1.39** (video $0.70 · voice $0.47 · stills $0.16 · music $0.06) | 15–25 min, **$1.40–2.40** (each extra 5 s clip +$0.35 and +2–3.5 min) |
| 4 · Polish review (re-voice changed scenes only, free music remix) | 1 min (no notes) | 0 | +6 h 57 min | $0 | 5–15 min, $0–0.20 |
| 5 · Delivery render (`-q delivery`, 1080p) | 2 min | 2:13 | +6 h 59 min | $0 | 2–4 min, $0 |
| 6 · YouTube (claims check, captions, free thumbnail, metadata, private upload, scheduled release) | 6 min | 2 min (claims check 1:04, upload ~1:00) | uploaded at **+7 h 05 min**; public 2026-12-01 19:00 UTC | $0 | 5–10 min, $0 (+$0.24 if AI thumbnails) |
| **Total** | **1 h 00 min** across 7 rounds + **unknown research** | **23 min** | **repo → YouTube: 7 h 05 min** (6 h 04 min of it creator review) | **$1.39** | **≈ 1–1.5 h agent time + research, $1.40–2.60** |

The previous video (november-2026-last-video) cost ≈ $3.45 in fal.ai, mostly Kling ($2.10). Fly.io hosting auto-stops when idle: ≈ $0. Biggest levers: Kling seconds (money and time), the number of draft rounds (time) and the creator's review turnaround (elapsed).

📊 Logging (feeds 💸 Cost and 🗺️ Stages):
- `perf/fal_calls.jsonl`: every paid call, written by `fal_client.py` from the **first** call (money per stage = the calls inside that stage's time window).
- `perf/stages.json`: `origin.repo_created` (the clock's zero), stage 0 research, then each round when it ships: `{stage n, round id, start, end, what, machine: {job: seconds}}` (start = the creator's message, end = the shipped commit; job times from the background-task outputs) and the creator's review wait after it.
- `perf/cost_config.json`: title, cap (**`null` until the spend gate**), the previous video's figures, the savings worth naming.

## 4. 🔬 Stage 0 · Research: reverse response marketing (creator)

The creator picks **what to make from what audiences already responded to**, not from guesses:

0. 🚦 **Outlier gate (first-principles check, before anything else):** a video is only reverse-engineered if its **views are at least 20× the channel's subscribers**. A 20×+ outlier proves the *idea* travelled beyond the channel's own audience, so the topic and hook earned it, not the channel's reach. Example: [How Close Is Local AI To Claude?](https://www.youtube.com/watch?v=MXze8s-7C7M) had **115,353 views on a 5,540-subscriber channel = 20.8× ✅**. Run `python3 -I scripts/check_outlier.py <url>` (public metadata via yt-dlp, no key, no download): it prints the factor, writes `perf/source.json` and **exits 1 below 20×**. Below the gate: **stop**, tell the creator the factor, pick another video. Never create the repo, download or transcribe first. Override only on the creator's explicit say-so, logged in `SPEC.md §1` with the reason. `/sanity.html` shows the gate as its first check.
1. 🔭 **Scout:** the [youtube-research](https://github.com/rifaterdemsahin/youtube-research) project (YouTube Data API v3 collector + dashboard) finds videos in the creator's field whose **views outpaced the channel's subscribers** (the *outlier factor*) and explains the narrative drivers. Example: [Future of Work & AI: Outlier Scout](https://rifaterdemsahin.github.io/youtube-research/future-of-work.html), top 10 at 58×–494×.
2. 👀 **Watch and choose:** the creator watches the top outliers and picks one that fits the channel and can be reverse-engineered honestly (claims checkable, rights workable as commentary).
3. 📝 **Brief:** create the repo and put the source URL and goal in the README (the clock's zero, §3).
4. 🧬 **Make it ours:** the source supplies the structure and the proven hook. **The creator's core message (§1) and own learning points come in during the review rounds**, as notes, and the agent works them into the script, scenes and recap.

Log it: note the research start time and the chosen outlier (URL, factor) in the brief, so stage 0 gets a time on the cost page. The pipeline page's research step links to the research page (`perf/stages.json` → stage 0 `links`).

## 5. 🧰 Setup: tools, keys and repo

### 5.1 🛠️ Tooling (macOS, once)

- `brew install ffmpeg yt-dlp openai-whisper flyctl pandoc` (Homebrew Python blocks `pip install`: never pip into it). `pandoc` builds `/spec.html`.
- Kokoro TTS venv: `uv venv ~/.venvs/kokoro --python 3.12 && uv pip install --python ~/.venvs/kokoro/bin/python kokoro-onnx soundfile`; run TTS with `HYPERFRAMES_PYTHON=~/.venvs/kokoro/bin/python`.
- HyperFrames CLI via the skill launcher: `node ~/.claude/skills/hyperframes/scripts/plugin-cli.mjs <cmd>` (≙ `npx hyperframes <cmd>`, but never call `npx hyperframes` directly: it can hang on an install prompt); pin the version in `package.json`.
- Never pipe a long job into `| tail` without `set -o pipefail`: it hides failures.
- Reusable across projects (once per machine / account): `az login` for the Key Vault, Playwright pipx venv, Kokoro venv, YouTube channel tokens in the Key Vault (§18).

### 5.2 🗝️ Where the keys are

All API keys live in the creator's **Azure Key Vault `dp-kv-deliverypilot`** (resource group `deliverypilot-rg`). Access needs the creator's Azure sign-in (`az login`), so the name alone exposes nothing. Load keys **into a session-only env file** (scratchpad, `umask 077`), never into git, docs, memory or chat. List **names only** (`az keyvault secret list --query "[].name"`); never print values.

```bash
az keyvault secret show --vault-name dp-kv-deliverypilot --name <SECRET-NAME> --query value -o tsv
```

| Purpose | Secret name(s) | Env var used by scripts |
|---|---|---|
| fal.ai (voice, music, SFX, media, thumbnails) | `fal-key-liquidation` (active, updated 2026-11-18; older `FAL-AI-KEY` / `fal-key` were rotated) | `FAL_KEY` |
| Cloudflare Browser Rendering (B-roll rung 2) | `CLOUDFLARE-BROWSER-TOKEN` + `cloudflare-account-id` | `CF_BROWSER_TOKEN`, `CF_ACCOUNT_ID` |
| Canva connector OAuth app | `canva-mcp-CANVA-CLIENT-ID/SECRET` | (connector, via `/mcp`) |
| YouTube OAuth desktop client (mints channel tokens) | `youtube-client-secret` (JSON, `installed` client) | read by `scripts/youtube_auth.py` |
| YouTube upload token, **rifaterdemsahin** channel | `youtube-token-rifaterdemsahin` (JSON: client_id, client_secret, refresh_token) | read by `scripts/publish_youtube.py` |
| YouTube upload token, *Pexabo LTD Admin* channel (**not** this channel) | `youtube-token` | (other projects) |
| YouTube Data API key (read-only public data) | `YOUTUBE-API-KEY` | |

The generic `google-oauth-*` set is **Gmail-only** (no YouTube scope). One Google login manages several brand channels, and **every channel needs its own token**: name new ones `youtube-token-<channel>`. Before every commit, scan for leaked keys: `grep -rIl "<key prefix>" . --exclude-dir=.git` must return nothing.

### 5.3 📁 Repository layout

```
/
├── MASTER_SPEC.md          ← this file (style + process, reused across videos)
├── SPEC.md                 ← this video: source, thesis, scene table, ASR fixes, sources to verify
├── FINAL_SCRIPT.md         ← generated: read-through + shooting script
├── FEEDBACK.md             ← carried-over rules, known gaps, review rounds
├── README.md               ← links: live site, MP4, repo
├── versions.json           ← every draft + current version + stage + stage prompts
├── transcripts/<id>.*      ← source-language transcript (mp3 ignored)
├── scripts/
│   ├── vo.json             ← SOURCE OF TRUTH for the words: [{id, label, visual, text}]
│   ├── scenes.py           ← scene markup + reveal cues + rule numbers (EDIT THIS for visuals)
│   ├── build_composition.py← scenes.py + durations → index.html, scenes.json, player.html, then every page
│   ├── composition.css     ← the design system (§7)
│   ├── nav.py              ← the one 13-item menu, applied to every page
│   ├── check_outlier.py    ← stage-0 gate: views ≥ 20× subs → perf/source.json
│   ├── make_vo.py · make_audio.py · make_media.py · make_thumbs.py · make_captions.py
│   ├── make_studio_feedback.py · make_script.py · make_prereqs.py · make_broll.py · make_comment.py
│   ├── make_stages.py · make_pipeline.py · make_claims.py · make_sanity.py · make_cost.py · make_spec.py
│   └── make_final_script.py · make_youtube_meta.py · publish_youtube.py · fal_client.py
├── perf/                   ← stages, cost, claims, broll, recommendations, AI Studio, source, uploads
├── assets/vo-NN.wav        ← voice lines
├── assets/media/src/       ← own images: creator photo, rig, certification badges, Skool logo
├── assets/media/sNN.mp4    ← B-roll footage per scene + .sources.json
├── assets/broll/           ← B-roll stills (Commons + Flux, canva/), src/ = originals
├── index.html              ← GENERATED HyperFrames root composition (never hand-edit)
├── player.template.html    ← web player; generator injects SCENES + TOTAL_DURATION
├── *.html                  ← the 13 pages (§16), all generated except review.html
├── renders/draft-vN.mp4    ← renders (ignore renders/.* temp dirs)
└── Dockerfile · nginx.conf · fly.toml · package.json · hyperframes.json · CLAUDE.md
```

---

# ✍️ C · MAKING THE VIDEO

## 6. 📝 Script: translation and adaptation rules

1. 🏗️ **Structure first.** Read the whole transcript; list its arguments in order; map each to one scene (12–20 scenes for 5–8 min).
2. ⏱️ **One scene = one voice line ≈ 35–60 words ≈ 14–25 s.** About 19 spoken words per idea revealed.
3. ✂️ **Condense, don't transcribe.** Keep every argument and its strongest number; drop repetition and asides. Target ~150 English words per minute; expect ~3:1 compression from a casual talk.
4. 🧼 **Clean language.** No profanity, no insults.
5. 🌍 **Localise.** Drop references only the source audience knows; keep vivid images that travel.
6. 🔤 **Fix ASR errors before translating** and list each fix in `SPEC.md` ("EI" → AI, "Golden Sachs" → Goldman Sachs, "VIX" → Wix…).
7. 🔢 **Numbers:** say them as words in `vo.json` ("fifty three", "four point seven five billion") so TTS reads them right; show them as figures on screen.
8. 🗑️ **Drop what you can't reconstruct.** Garbled claims or unclear sources → leave out and note "left out of vN" in `SPEC.md §Sources`.
9. ⚖️ **Keep the honesty beats** (the source's own caveats) and add one where a number is contested.
10. 🧲 **Retention structure:**
    - **Hook (scene 1):** the bold line plus the headline number within ~12 s. **Name badge:** a bottom-right card with the creator's name *Rifat Erdem Sahin* and the **Claude Certified Architect + Developer** badges (`assets/media/src/architect.png`, `developer.png`), on screen from the first second (creator's rule, 2026-11-30).
    - **Creator intro (right after the hook):** "Quick intro before we start. I'm Rifat Erdem Şahin, based in the UK..." with the real photo (`assets/rifat erdem sahin.jpeg` in work-and-meaning, resized to `assets/me.jpg` < 2 MB; never a monogram), employer chips (IBM, Microsoft, Goldman Sachs, Accenture, Capgemini, **+ more**) and next to them the **GitHub chip: GitHub logo + "Top 1% of GitHub committers"**, the mission line and "views are my own". In the voice text write **Şahin** so TTS pronounces it the Turkish way.
    - **Scene 2:** the old deal is dead; **state the core message** (AI raises the bar, so build with it and learn to fix it); promise the N rules.
    - **Core message throughout:** tie at least one rule to *building with AI* and one to *fixing it*, and say it again in the recap and the CTA ("Rule one: know the machine, so you can build with it").
    - **Rule 2 / Agency banner:** whenever a rule is about building agency or practical skills over credentials, add a bottom banner for **Delivery Pilot Skool courses** (`skool.com/delivery-pilot-8938`, free for students).
    - **Signpost every rule** as its section starts ("Rule two: …").
    - **A pattern interrupt** every ~60 s or after 3+ data scenes ("Too many numbers? Remember one.").
    - **An open loop** at the end of a section that bridges into the next rule.
    - **Second-last scene:** centred recap of the rules (with build/fix clauses) + one line of the core message → a comment question.
    - **Last scene:** the **outro kit** (§7.6): centred CTA end card with the **Skool logo**, Delivery Pilot on Skool (`https://www.skool.com/delivery-pilot-8938`), free for students, "link in the description", "see you in the cockpit", over the cockpit clip. Never GitHub as the primary CTA. The CTA gets its own scene and voice line.
11. 📖 **Tell it as a story.** Narrate what the speaker said, conceded or did. Leave interviewers and hosts out unless their question is the point.
12. 🙏 **Credit the source** in the description (no on-screen credit). If the source is a third party, confirm the rights or frame the piece as commentary.

**`scripts/vo.json` format:**

```json
[{"id":"s01","label":"Hook: the $100 split","visual":"Animated $100 bill splits ...","text":"If you're not wealthy today, ..."}]
```

`id` = scene id (`sNN`), `label` = player menu + FINAL_SCRIPT heading, `visual` = the shooting-script visual note, `text` = exactly what the narrator says.

## 7. 🎨 Design system

### 7.1 🎨 Tokens

| Token | Value | Use |
|---|---|---|
| `--paper` | `#F3F0E8` + 96 px grid lines `rgba(14,22,38,.055)` 2 px | light scenes |
| dark ground | `#0A1020` + 96 px grid `rgba(11,181,164,.09)` | dark scenes (`.scene.dark`) |
| `--ink` | `#0E1626` | text, structural lines, "baseline" bars |
| `--grey` | `#5F6A7D` | labels, source lines |
| `--orange` | `#E5470E` (labels on white: `#C2410C` for 4.5:1 contrast) | decline, cost, the loser, the warning |
| `--teal` | `#08897C` on paper, `#0BB5A4` on dark | growth, the winner, the answer |
| card | `#FFFFFF`, 3 px `rgba(14,22,38,.12)` border, 28 px radius, shadow `0 24px 60px rgba(14,22,38,.09)` | a stat or a claim |

**Colour grammar:** orange and teal are *meaning*, not decoration. One accent idea per scene: the thing going down is orange, the thing going up is teal, everything else is ink.

### 7.2 🔤 Type (all bundled in HyperFrames; no @font-face needed)

| Role | Face | Size |
|---|---|---|
| Headline `.h` | Outfit 800, −2% tracking, 1.04 line-height | 84 px, top 120 px, max-width 1700 px |
| Kicker `.kick` | JetBrains Mono 600, +14% tracking, caps, orange (teal on dark) | **28 px**, top 64 px |
| Big numbers `.num` / `.big` | Archivo Black, −3% tracking | 90–300 px |
| Body `.sub`, card `p` | Inter 500 | 32–36 px |
| Labels `.mono` | JetBrains Mono 600 caps | **≥ 28 px** (small badge text ≥ 18 px only inside a name badge) |
| Source line `.src` | JetBrains Mono 500, grey, bottom 40 px | 28 px |
| Accent classes | `.org` / `.or` (orange, `#C2410C` on white cards), `.tl` (teal), `.gr` (grey) | support both `.org` and `.or` |

Headline emphasis: `<em>` = orange word, `<strong>` = teal word. One emphasised phrase per headline.

### 7.3 📏 Grid, safety and scene anatomy

- 96 px outer margins; content inside x 96–1824, y 64–1040. **Keep y > 960 free in rule scenes**: the rule tracker sits there.
- Reading text ≥ 28 px (phone floor). Too many words → cut words, never shrink type.
- A hero (number, chart, object) fills ≥ 40% of the frame width or height.

```
.kick       CONTEXT IN MONO CAPS            (who / where / when)
.h          The claim, with one <em>/<strong> word
[hero]      the one picture: bars | big number | cards | diagram | receipt | list
.sub/.chip  one supporting sentence or the honesty caveat (optional)
.tracker    1 OWN · 2 PILOT · 3 … · 4 …      (rule progress, scenes inside a rule section)
```

### 7.4 🧱 Component library (`scripts/composition.css`)

| Component | Markup | Use it for |
|---|---|---|
| **Vertical bars** | `.bars > .col > (.v.num, .b[height], .lbl)` | then vs now; forecasts (2–4 bars) |
| **Horizontal bars** | `.hbars > .row > (span, .hb[width], b)` | comparing 2–3 rates |
| **Stat card** | `.card` + `.mono` label + `.num` | one figure with its label; border colour = meaning |
| **Card pair / trio** | 2–3 `.card` at fixed lefts | before/after, contrast; a trio only when genuinely parallel |
| **Big number** | `.big` / `.num` + `count` cue | the headline figure counts up |
| **Strike & replace** | `.big.strike` + `.bar` + new `.big` | myth → truth |
| **Line chart (SVG)** | `<path class="ln" pathLength="1">` + `draw` cue | trends, divergence |
| **Step line** | SVG path of steps | erosion over time |
| **Metaphor diagram** | SVG (road vs wild path, a well draining, a pie slice) | the abstract idea as an object |
| **Hardware build-up** | inline SVG motherboard (`.mb`, rises on `w:motherboard`) + a row of GPU slots (`.gpu`, first lit, the rest dashed ghosts fading in) above a `.stats` strip | "what the rig is made of": base part first, then the parts you add (local-ai-vs-claude s11) |
| **Receipt** | `.receipt > .line > (span, b)` | prices, per-unit costs |
| **Stats strip** | `.stats > .st > (.num, p)` | a story in 4–5 numbers |
| **Rules list** | `.rules > .r > (.n, text)` | the close: the numbered takeaways |
| **Stamp** | `.stamp` | a disruptor arriving ("+ AI") |
| **Chip** | `.chip` | the honesty caveat |
| **Rule banner** | `rule_banner(n, title)` → `.rule-banner > (.rn, .rt)` | replaces the headline at the start of each rule section |
| **Rule tracker** | `rule: n` on the scene → `.tracker > .pill(.done/.on)` | persistent 1-2-3-4 progress, bottom-left |
| **Money bill split** | `.bill > .bill-in > .seg.wk/.seg.ow` + `to` flexGrow + `count` with `from` | "of every $100": a share shrinking |
| **Emoji / icon rider** | `.emo` or `.plane` + `ride` cue on an SVG path id | a character travelling along a line |
| **Old vs new price** | `.cmp.old` (struck through) + `.receipt` | pricing-model shift |
| **B-roll slot** | `.broll` (dashed, labelled) | real footage to capture: never fake a real product UI or a real person's post |
| **Hero / B-roll media** | `media={"kind": "bg"}` · `{"kind": "frame", "rect": [x,y,w,h]}` · `{"kind": "frame", "fit": "contain", "rect": …}` | `bg`: full-bleed behind a dark scene (scene background transparent). `frame`: a window onto footage. The generator puts media at the root and adds a last-frame hold |
| **🪪 Name badge** | `.presenter` (bottom-right, dark opaque card): `architect.png` + `developer.png` (≈ 92 px) + name (Outfit 800, `white-space:nowrap`) + "CLAUDE CERTIFIED / ARCHITECT · DEVELOPER" | scene 1, from the first second |
| **👋 Creator intro card** | `.intro-card` (`.avatar.photo` from `assets/me.jpg`) + `.hi` + `.fullname` + `.cos` (employer chips, `+ more`, **`.co.gh` GitHub chip**: inline GitHub mark SVG + "Top 1% of GitHub committers") + `.ichip` + `.mission` + `.own-views` | right after the hook, ~15–20 s. Give `.cos` `max-width:1060px` so the GitHub chip sits next to `+ more` |
| **Rule 2 Skool banner** | `.card.skool-ban` | hands-on Delivery Pilot Skool courses (`skool.com/delivery-pilot-8938`) |
| **Centred recap** | `.h.center` + `.rules.center` | the rules recap and the comment question |
| **Star field** | `stars(seed, n, w, h)` (deterministic) | the unknown / scale / ambition |
| **🎬 CTA end card** | the outro kit (§7.6) | the last scene of every video |

### 7.5 😀 Emoji

**Use emojis wherever they make sense** (creator's rule, 2026-11-29): about one per headline, rule banner, card label, chip or recap row, chosen for meaning (🧠 know · 🎨 taste · 🛠️ build · 🔧 fix · 📈 growth · ⚖️ rights · ✂️ cut · 🏆 award · 🤝 deal · 🧾 receipt · ⚠️ caveat). Also as characters (riders on a chart, a 🎓 in a CTA). Never inside a number or a count-up, never several in a row, never as bullet decoration. Renders use Apple Color Emoji on macOS: check them in the snapshots. The same rule applies to the pages and to this spec: one emoji per heading.

### 7.6 🎬 The outro is a kit, not a build step (reuse it)

Every video ends on the same **Delivery Pilot on Skool** end card over the **cockpit-at-dusk** clip. The kit lives in **`work-and-meaning/kit/outro/`**: `cockpit-dusk.mp4` (10 s, paid once), `logo-skool.png`, `outro_scene.py`, `outro.css`, `outro_vo.json` and a README with the steps.

- 🛫 **Cockpit video: reuse, never regenerate.** `{"id": "sNN", "seconds": "10", "reuse": "../work-and-meaning/kit/outro/cockpit-dusk.mp4"}` in `scripts/media.json` (or copy it to `assets/media/sNN.mp4`) costs $0.
- 🟦 **Skool logo** (creator's rule, 2026-11-30): `logo-skool.png` → `assets/media/src/logo-skool.png`, on a **white rounded pill** at the top of the CTA card (the dark-blue "s" disappears on the dark card without it).
- 🎙️ Only the voice line is re-voiced per video (≈ $0.03 with ElevenLabs).
- Change the kit itself only on the creator's say-so, and copy any change back into the kit.

### 7.7 🌗 Light vs dark

- **Light (paper):** data, evidence, case studies (≈ 70% of scenes).
- **Dark (cockpit):** the reframe (scene 2), the principle, a hero case, and the close.
- Alternate so no more than ~4 light scenes run in a row.

## 8. ⏱️ Timing, motion and the generator

### 8.1 🧮 Timeline maths (in `build_composition.py`)

```
VO_LEAD = 0.4 s   voice starts after the cut
GAP     = 1.0 s   breath after each line
OVERLAP = 0.7 s   wipe transition overlap
END_HOLD= 3.0 s   last frame hold

start[i+1] = start[i] + VO_LEAD + vo[i] + GAP
dur[i]     = VO_LEAD + vo[i] + GAP + OVERLAP        (last: + END_HOLD instead of OVERLAP)
total      = start[last] + dur[last]
```

### 8.2 🎞️ Motion vocabulary (the only moves allowed)

| Cue | Motion | Ease / duration |
|---|---|---|
| scene in | left-to-right `clipPath` wipe | power3.inOut, 0.7 s |
| scene life | whole scene pushes 1.00 → 1.03 | linear, full duration |
| headline | rise 40 px + fade | power3.out, 0.8 s, at +0.5 s |
| `rise` / `riseX` | up 50 px / in from right 80 px + fade | power3.out, 0.8 s |
| `pop` | scale 0 → 1 (+ fade from 0) | back.out(2), 0.6 s |
| `fade` | opacity | power2.out, 1 s |
| `grow` / `growX` | bar from its base | power3.out 1.2 s / power2.out 1 s |
| `draw` | SVG stroke draws on | power2.inOut, 2.5–4 s |
| `count` | number counts to its value (`extra=[to, pre, suf, dec, from?]`), fades in at its cue | power2.out, 1.6 s |
| `to` | any GSAP vars (`extra={...}`) | per vars |
| `ride` | element follows an SVG path (`extra=["#pathId", seconds, rotate?]`) | power2.inOut |
| `drain` | fill sinks to 12% | power2.inOut, 4 s |

### 8.3 🎯 Cues

Each reveal is cued `(selector, kind, cue, extra)`, where `cue` is a **fraction** of the voice line or a **word cue** `"w:word"` / `"w:word#2"` (n-th occurrence), exact from the ElevenLabs word timings in Phase 2 and **estimated from the word's position** in Phase 1. Write word cues from the start so they snap in when the paid voice arrives. **Reveal a thing on the word that names it.** Never cue in the last 10 % of a line (it fires too late). **No number on screen before the animation that reveals it.**

Selector rules: scope everything under the scene id. To pick the *n*-th match use `"selector@n"` (0-based). **Never use `:nth-of-type` on `.card`**: it counts every `div` and silently matches nothing.

### 8.4 ⚙️ The generator contract (`scenes.py` → `build_composition.py`)

```python
S.append(dict(
  id="s04", dark=False, rule=0, kick="BLOCK (CASH APP)",
  html="""<div class="h">Fewer people. <strong>More profit.</strong></div> ... """,
  anims=[(".card@0","rise",0.10,None), (".c1","count",0.25,[-40,"","%",0]), (".chip","rise",0.62,None)]))
```

- The generator writes `index.html` (root `data-composition-id="main"`, one `<section class="scene clip">` per scene, one `<audio id="voNN" class="clip">` per line), `scenes.json` and `player.html`, then **builds every page** (§16) and applies the menu (`nav.py`).
- `index.html` and `player.html` are **build outputs**. Edit the generator, CSS or `vo.json`, then rebuild.
- HyperFrames contract: every timed element has `class="clip"`, `data-start` and `data-duration`; one paused root timeline on `window.__timelines["main"]`; no `Date.now()`, no random values, no network calls; audio as separate `<audio>` elements with ids.

## 9. 🎙️ Voiceover

| | Phase 1 · free drafts | Phase 2 · paid polish |
|---|---|---|
| Engine | **Kokoro** (local, free): `make_vo.py` default | **ElevenLabs George via fal**: `make_vo.py --engine elevenlabs --paid`, or the creator's voice clone |
| Voice | `bm_george` (British male), speed 1.0 | `George` (British storyteller) |
| Word timings | estimated (word position ÷ words × line length) | exact (character timestamps) |
| Level | `VO_VOL = 0.63`, mean ≈ −22 dB, peak ≈ −5 dB | **`VO_VOL 0.68` + music `data-volume 0.76`** ≈ −22 dB (0.9 + 1.0 measured −19.6 dB, too hot) |
| Music | none (judge the story, not the polish) | one CassetteAI track sized to the edit, looped with a crossfade |
| SFX | auto-placed by cue kind (wipe → whoosh, pop → thud, count → tick …), only if asked | |

One WAV per scene. Durations are measured into `assets/vo.durations.json`; **timing is derived from them, never typed by hand.**

## 10. 🎞️ B-roll

### 10.1 🤝 Hybrid and cost-first (creator's rule, 2026-11-30)

**Hybrid is the rule (creator-approved after the Canva trial):** Canva Pro is part of the pipeline, but never the only source. Each scene gets the cheapest source that's honest about what it shows:
- **real things** (the creator's rig, dashboards, tools): own footage, or licensed photos restyled with local Flux;
- **ideas and concepts** (three gaps, hybrid routing, a buyer's guide): **Canva** AI images/designs, exported 1920×1080;
- **everyday real-world clips:** free stock (the Canva connector can't search Canva's stock library);
- **AI video:** last resort, only with the creator's approval.

Why Canva is worth paying for: on-brand concept frames in minutes (5/5 usable first time), editable designs that double as thumbnails and posts, one set of licence terms instead of per-photo CC credits, hours saved per video. `/broll.html` carries a **🤝 Why buy Canva + why hybrid** card and the 💳 trial verdict.

Collect the initial B-roll **in Phase 1**, scene by scene, cheapest and most trusted first:

| Order | Source | Use it for | Licensing / workflow |
|---|---|---|---|
| 1 | **📷 Own footage**: photos, phone clips, screen recordings (⌘⇧5) | the creator's real setup | free, most trusted. Crop out hostnames, keys, client data |
| 2 | **🎨 Canva Pro** (via the Canva connector: `/mcp` → *claude.ai Canva*) | design-led overlays, concept frames, backgrounds | export the **composed design** (MP4/PNG). Never extract a raw Canva stock element. Flag personal-use-only items; check audio licences |
| 3 | **🆓 Free no-watermark stock**: Pexels, Pixabay, Mixkit, Coverr | everyday scenes | free for commercial video. Don't resell unaltered clips. Avoid faces and brand UIs |
| 4 | **🖼️ Real product photos → local Flux restyle**: Wikimedia Commons (no key) or Google Images with *Usage rights → Creative Commons*, then `mflux-generate-flux2-edit --image-paths src.jpg --prompt "…same object on deep navy #0A1020, soft teal rim light, no text, no logos" --steps 4 --width 1024 --height 768` (≈ 1 min each, free) | real hardware that must look original and on-brand | **restyling does not create a licence**: start from CC/free images, log author + licence in `perf/broll.json`, credit in the description ("Author, licence, via Wikimedia Commons (modified)") |
| 5 | **♻️ Reuse** a clip already paid for | the cockpit, recurring motifs | free |
| 6 | **🤖 AI video** (fal, after the spend gate) | bespoke concepts nothing else covers | paid: estimate first, 5 s max per clip |

**🎨 Canva via the connector (proven 2026-11-30, 5/5 usable):** `generate-image` (16:9, house palette, "no text, no logos") returns a media id, but its downloads are only 200×112 previews. For full resolution, wrap each image in a design: `create-design` (*Presentation (16:9)*, references `[media id]`, brief "only the referenced image, full bleed, no text") → `export-design` PNG 1920×1080 → `assets/broll/canva/`. Log the media id and design link in `perf/broll.json`. Canva AI video (`create-video`) uses the creator's monthly AI limit and needs their explicit OK. Canva AI images aren't real footage: never use them where the creator's real setup is the point.

**🧩 Placement patterns that worked:**
- **Full-frame opener that dims:** the image fills the scene, then `(".cbg", "to", "w:coding", {"opacity": 0.14, "duration": 0.8})` so the cards read on top.
- **Texture under data:** a static full-bleed image at ~0.2 opacity under bars or charts.
- **Motif reveal:** start at opacity 0 and fade to ~0.24 on the concept's word. Cards over imagery get an **opaque** fill (`rgba(10,16,32,.9)`).
- **Split layout:** illustration left (700×394, rounded), content right.
- **Wide strip + label:** a cropped strip next to a big number, with an **"illustrative"** chip whenever an AI image looks like the creator's real thing.
- Full-frame `<img>` sits inside the scene with `data-layout-ignore`. Kickers stay on top (`.scene .kick{z-index:3}`).

Process: write `perf/broll.json` (`principles[]`, `shots[] {scene, shot, keywords, orient, dur, source, site, why, watch, status, file}`), make what's free, place it in `scenes.py`, build `/broll.html`. Shots that need a sign-in or the creator stay listed as 🔐 / 🙋 until done.

### 10.2 🪜 Real footage: the strategy ladder

Every `.broll` slot gets **real** footage of the real product. Work down the ladder, stop at the first rung that works, record the method in `assets/media/<scene>.recording.json`.

| Rung | Method | When | Tool |
|---|---|---|---|
| 1 | **Local headless Chrome** recording (DevTools screencast → ffmpeg 30 fps) | public site that lets automated browsers in | `scripts/record_broll.py <shot>` |
| 2 | **Cloudflare Browser Rendering** (self-identified service; screenshots composed into eased scrolls) | the site challenges local headless browsers but serves Cloudflare's service | `scripts/record_broll_cf.py <shot>` |
| 3 | **Creator recording**: ⌘⇧5 in the creator's own Chrome | logged-in views, or rungs 1–2 blocked | `docs/SCREEN_RECORDING.md` → converted |
| 4 | **Stills + Ken Burns** (press kits, Wikimedia, Unsplash / Pexels) | nothing above works, or a still tells it better | `scripts/kenburns.py <scene> img1 img2 … --seconds N` |
| 5 | Keep the **labelled placeholder** | last resort; never fake a UI | `.broll` |

Rules on every rung: **public pages only** for automated rungs (never sign up, log in or enter credentials; a prompt may be typed but never submitted) · **cookie banners:** the privacy-preserving choice · **bot checks:** never click, solve or evade; move down the ladder · **cosmetic hiding** only for small non-content elements, recorded (`hide_text`) · **rung 4 images need clearance** (press kit, own screenshots, CC, Unsplash/Pexels, or UK fair dealing with credit), logged in `assets/media/<scene>.sources.json` · the generator drops a `.broll` placeholder once `assets/media/<scene>.mp4` exists.

---

# 🔁 D · ROUNDS

## 11. 🆓 Phase 1 · free drafts (iterate here)

| # | Step | Command / file | Output |
|---|---|---|---|
| 0 | 🚦 **Outlier gate (stop if it fails)** | `python3 -I scripts/check_outlier.py "<URL>"` | `perf/source.json` |
| 1 | ⬇️ Download audio | `yt-dlp -x --audio-format mp3 -o "%(id)s.%(ext)s" "<URL>"` (in `transcripts/`) | `transcripts/<id>.mp3` (**git-ignored**) |
| 2 | 📜 Transcribe | `whisper <id>.mp3 --language <tr\|..> --model small --output_format all --output_dir .` | `transcripts/<id>.{txt,srt,vtt,json,tsv}` |
| 3 | ✍️ Script | `scripts/vo.json` (§6) | 1 English line per scene |
| 4 | 🎙️ Voiceover (**free**) | `python3 scripts/make_vo.py` (Kokoro `bm_george`) | `assets/vo-NN.wav`, `vo.durations.json` |
| 5 | 🧱 Compose | `python3 scripts/build_composition.py` | `index.html`, `scenes.json`, `player.html`, all pages |
| 6 | 🔍 Check | `plugin-cli.mjs check` + `snapshot --at …`, then **look at the frames** | 0 errors |
| 7 | 🎬 Render | `plugin-cli.mjs render -q draft -o renders/draft-vN.mp4` | MP4 |
| 8 | 🗣️ Render feedback | the agent's own review of the render (§15.2) | round report + `perf/recommendations.json` |
| 9 | 🚀 Ship | commit → push → deploy | live |
| 10 | 📝 Review | 📝 Feedback → 📋 Copy for Claude → paste → `FEEDBACK.md` → back to 3 / 5 | next draft |

Phase 1 visuals use only HTML/SVG, own images, free B-roll and labelled **B-roll placeholders** (`.broll`). No music yet: judge the story, not the polish.

## 12. 🔁 Review loop

0. 🗂️ **Versions and stages.** `versions.json` lists every draft (`id`, date, runtime, MP4, per-version scene map and script in `renders/<id>.scenes.json` / `renders/<id>.vo.json`, and what changed), plus `current` and the `stage`. The review tool reads it: a **version picker** (`?v=draft-v1`; notes are stored per version and stay aligned because each version keeps its scene map) and **🕘 Previous changes** under the video. `stages[].prompt` holds a ready prompt per stage with `{current}`, `{next}`, `{site}` and `{notes}` filled in; it is shown on **🗺️ Stages** (`/stages.html`) with a copy button. Prompts never contain keys. Reference implementation: [transformers `review.html`](https://github.com/rifaterdemsahin/transformers/blob/main/review.html) + [`versions.json`](https://github.com/rifaterdemsahin/transformers/blob/main/versions.json).
1. 👀 **The reviewer** opens 📝 Feedback (`/review.html`) or 🎙️ Script (`/script.html`).
   - ⌨️ **Playback shortcuts (both `/review.html` and `/player.html`):** **`Space`**/**`K`** play/pause · **`J`** −5 s · **`L`** +5 s · **`←`/`→`** ±2 s (±5 s in player) · **`,`/`.`** ±1 frame. They must work **whatever has focus** except a text box: the video, a button, a link, or a dropdown (after choosing a note type/priority or a version, focus stays in the `<select>`; J/K/L/Space still drive the video and the select is blurred). Only `<textarea>` and text `<input>` swallow keys.
   - ⏯️ **Clickable J/K/L buttons** under the video on `/review.html`: **⏪ J −5s · ⏯ K · L +5s ⏩ · ◀︎ 1 frame · 1 frame ▶︎** (`.jklbtn`, same actions as the keys), for reviewers on a trackpad or touch screen. Test it in the browser after every change to `review.html`: focus a dropdown, press J, check `currentTime` moved.
   - 🕐 **Timecoded and general notes:** **`N`** for a timecoded note, **`G`** (or **🌐 No timecode**) for a general note (`[GENERAL] ALL` in the export). Type (visual / voice / script / timing / fact / other), priority (must / should / nice), **⌘+Enter**.
   - 🎙️ **Script page:** latest version + changelog, changed scenes with `<del>`/`<ins>` word diffs, **🎬 Shooting Script** and **📖 Clean Read-Through** tabs, shared `localStorage` feedback with the review tool.
     - **🎞️ Screenplay tab** (`?view=play`): Courier Prime on white. Title page → `FADE IN:` → numbered sluglines (`INT. CHART-PAPER STUDIO — DAY` / `INT. DARK COCKPIT — NIGHT`) → `visual` as action → `SUPER: "headline"` → `NARRATOR (V.O.)` → timecode parenthetical → narration as dialogue → `WIPE TO:` (last: `FADE OUT.`, `THE END`). Revised scenes carry a `*` mark. **🖨️ Print / PDF**, **⬇ .fountain**, **📋 Copy text**.
     - **Scene navigation:** floating **▲ / ▼** with `SNN / total`, **↑/↓ or K/J**, **Home/End**, **Enter** opens feedback. Keys ignored while typing.
     - **Script-only proposal rounds:** keep the previous script as `scripts/vo.vN.json`, copy the new one to `renders/draft-vN+1.vo.json`, add `draft-vN+1` with `runtime: "script only (not voiced)"`, run only `make_script.py`, open `/script.html` for approval. Re-voice and render only after approval.
2. 📋 **Copy for Claude** produces `N. **[mm:ss.s] SNN · type · PRIORITY**: note` + that scene's voice line → paste in chat.
3. 🧭 Log the notes in `FEEDBACK.md` and act by type: voice / script → `vo.json` → `make_vo.py` · visual / timing → `scenes.py` / `composition.css` · fact → `SPEC.md §Sources`.
4. 🔨 **Phase 1:** rebuild with Kokoro (free). **Phase 2:** re-voice only the changed scenes (`--only sNN`), then `make_audio.py --remix`. Then check → render `draft-v(N+1).mp4` → **render feedback (§15.2)** → copy `scenes.json` + `vo.json` to `renders/draft-v(N+1).{scenes,vo}.json` → add the version to `versions.json` (set `current`; bump `stage` when a stage is passed) and `SPEC.md §0` → commit, push, deploy. Keep older MP4s.
5. 📚 A larger rewrite → keep the previous `vo.json` as `scripts/vo.vN.json` and log the brief in `FEEDBACK.md`.

## 13. 💳 The spend gate

Move to Phase 2 only when **all** of these are true, and the creator says so explicitly ("go to fal" / "start spending"):

- [ ] 🔒 **Script locked:** no more wording changes expected (each later change re-buys that scene's voice).
- [ ] 🧱 **Structure locked:** scene order, rules and CTA approved.
- [ ] 🖼️ **Layout approved:** every scene's composition and its hero-media slots agreed.
- [ ] 🔎 **Facts checked** (or accepted as-is by the creator).
- [ ] 💰 **Budget agreed:** the creator states a cap; **check current prices on fal.ai** before the gate.
- [ ] 🗝️ A `FAL_KEY` for the session (session-only env file; never committed, never in memory or docs).

## 14. 💰 Phase 2 · paid polish (fal.ai)

Every paid script **refuses to run without `--paid`**, and every fal call is appended to `perf/fal_calls.jsonl`.

| # | Step | Command | fal calls per full pass | Output |
|---|---|---|---|---|
| 10 | 🎙️ Voice + word timings | `make_vo.py --engine elevenlabs --paid` (one scene: `--only sNN`) | 1 per scene (~4–5k chars total) | `assets/vo-NN.wav` + `vo-NN.words.json` |
| 11 | 🧱 Re-compose | `build_composition.py` (word cues now **exact**) | 0 | timings follow the new voice |
| 12 | 🎵 Music | `make_audio.py --paid --single` (after VO changes, only `--remix`, free) | 1 track | `assets/music.mp3` |
| 13 | 🎥 Hero media | `make_media.py --paid` (`--only sNN`) | 1 still + 1 i2v clip per hero scene | `assets/media/sNN.mp4` |
| 13b | 🎞️ Real B-roll (**free**, can run in Phase 1) | §10.2 ladder | 0 fal | `assets/media/sNN.mp4` + `.recording.json` |
| 14 | 🖼️ Thumbnails | `make_thumbs.py --paid` → `/thumbnails.html` → headless Chrome | 3 stills | `renders/thumb-*.png` (⬇️ Download PNG + ↗ Open on each card) |
| 15 | 💬 Captions | `make_captions.py` (free; word timings) | 0 | `captions/en.srt` |
| 16 | 🎬 Render, ship, review | as §11 steps 6–10, **one** review round on the polish | 0 | `draft-vN.mp4` |
| 17 | 📦 Delivery | `plugin-cli.mjs render -q delivery -o renders/final.mp4` | 0 | publishable MP4 |

**fal endpoints:**

| Need | Endpoint | Notes |
|---|---|---|
| Voice | `fal-ai/elevenlabs/tts/multilingual-v2`, voice `George`, `timestamps: true` | character timestamps → word timings → `w:` cues + SRT |
| SFX | `fal-ai/elevenlabs/sound-effects/v2` | ~4 s per effect (v1 failed) |
| Music | `cassetteai/music-generator` (`prompt`, `duration` s, **max 180**) | one track, looped with a crossfade past 180 s |
| Stills | `fal-ai/nano-banana-2` (`aspect_ratio: 16:9`) | never ask for text inside images |
| Motion | `fal-ai/kling-video/v2.5-turbo/pro/image-to-video` (`duration: "5"`) | animate an approved still only; slow camera moves; `--extend` covers the rest for free |

Client: `scripts/fal_client.py` (stdlib queue client: submit → poll → download).

**🧯 Cost controls (creator's rules):**
1. **Lock before you spend:** script and pacing are final before the voice; stills are generated and *looked at* before any video call (`make_media.py --images` → check → `--video`). No full-length video retries.
2. **Animate only what benefits:** Kling clips are **5 s** and only where motion adds something (opening, a "picture this" moment, the CTA). Everything else stays a diagram, or a still with a free slow zoom.
3. **Reuse before you generate:** a clip or still already paid for is copied (`"reuse": "<path>"` in `scripts/media.json`), e.g. the cockpit (§7.6).
4. **Trim narration** before TTS (35–60 words per scene, numbers as words); one voice pass, then `--only sNN`.
5. **One music track** sized to the final edit (`--single`). No trial tracks; SFX only if asked.
6. **Estimate before every paid batch** (live prices from `https://api.fal.ai/v1/models/pricing?endpoint_id=…`), state it, stay inside the cap.
7. **Log and publish the spend** on 💸 Cost.

Reference prices (fal, 2026-11-29): nano-banana-2 $0.08/image · Kling v2.5 turbo pro i2v $0.07/s · ElevenLabs multilingual-v2 $0.10 per 1k characters · CassetteAI $0.02/min · ElevenLabs SFX v2 $0.002/s. **Re-spend rules:** a wording change re-voices only the changed scenes (`--only`), then a free `--remix`. A layout change is free. A new hero clip costs one still plus one clip. Never regenerate cached music (`--force`) unless the creator asks.

## 15. ✅ QA gate and render feedback

### 15.1 🔍 QA gate (before every ship)

1. `plugin-cli.mjs check`: **0 errors**. Acceptable warnings: `nested_structure_needs_subcomposition`, `composition_file_too_large`, `timeline_track_too_dense`. Fix everything else:
   - `GSAP target not found` → a dead selector (§8.3).
   - `text_below_floor` → raise to 28 px.
   - `contrast` → darken the orange label (`#C2410C`).
   - `text_occluded` exactly at a scene start → false positive from the wipe; accept after the snapshot.
   - `text_box_overflow` / `canvas_overflow` → shrink that number or widen its card.
2. `snapshot --at <each changed scene at 90%>` → read the frames: no collisions (watch the rule tracker at y ≈ 985), no off-frame paths, every number readable, no text wrapping it shouldn't.
3. After the render: `ffprobe` (h264 + aac, expected duration), frames pulled from the MP4, `ffmpeg -af volumedetect` (mean ≈ −22 dB).
4. Live: `curl` every page in the menu, the MP4 (`video/mp4`) and one WAV for 200.
5. 🩺 **Sanity gate:** `/sanity.html` shows **0 FAIL**; every WARN is fixed or named in the round report.
6. 📊 **Telemetry gate (`perf/`):** `perf/stages.json` exists with `origin.repo`, `origin.repo_created` and the active round (`start`, `end`, `what`, `machine`); `cost.json` has `agent_minutes > 0`; `perf/cost_config.json` keeps `"cap": null` in Phase 1 (a numeric cap marks the spend gate done); no dead or unstyled classes (`org` vs `or`, leftover scene-specific CSS); `w:` cues instead of raw fractions wherever possible.

### 15.2 🗣️ Render feedback (every render, creator's rule 2026-11-30)

After every render the agent reviews its own output **before** reporting, and writes it up in the round report under **🗣️ My feedback on this render**:

| Look at | How | Say |
|---|---|---|
| 🎯 Each note | the changed scene's frame at its cue + at 90% | done as asked / done differently (why) |
| 🧱 Layout | the contact sheet of changed scenes | collisions, wrapping, tracker clashes, dead space |
| 🔢 Numbers and words | read every on-screen figure against `vo.json` and `claims.json` | mismatches, unsourced figures |
| 🔊 Sound | `volumedetect` mean/peak, listen to changed lines | level, pronunciation (e.g. "WRX80", "Şahin") |
| ⏱️ Runtime | `ffprobe` vs the cap | headroom |
| 🔭 Next | — | the top 1–3 things the agent would still change |

Keep it short and concrete (one line per point). The same "next" items go into `perf/recommendations.json` so `/sanity.html` ranks them.

---

# 📄 E · PAGES AND DELIVERY

## 16. 📄 The pages and the menu

### 16.1 🧭 One menu, 13 pages (creator's rule, 2026-11-30)

Every page has the same top menu, **in this order**, and every item is a **real HTML page** (no `.md` links in the menu). `scripts/nav.py` holds the list and rewrites the menu inside `<div class="links">` / `<div class="header-links">` of every page at the end of every build (`build_composition.py` calls `nav.apply()`), so no page ships an old menu. Version pickers (`<select>`) stay; everything else in the menu is replaced. The current page gets `class="on"`.

| # | Menu | Page | Built by | What it is for |
|---|---|---|---|---|
| 1 | 🎬 AI Studio | `/ai-studio-feedback.html` | `make_studio_feedback.py` ← `perf/ai_studio_feedback.json` | YouTube Studio *Ask Studio* review of the script, one card per note |
| 2 | 🎙️ Script | `/script.html` | `make_script.py` | latest script, diffs, read-through, screenplay, feedback |
| 3 | ✅ Prereqs | `/prerequisites.html` | `make_prereqs.py` | tools, logins, gates. **Open it first in a new round** |
| 4 | 🎞️ B-roll | `/broll.html` | `make_broll.py` ← `perf/broll.json` | shot list, sources, licences, gallery |
| 5 | ▶️ Player | `/player.html` | `build_composition.py` ← `player.template.html` | the composition with synced audio, scene menu |
| 6 | 📝 Feedback | `/review.html` (also `/`) | hand-kept (copy from transformers) | the review tool: versions, timecoded notes, 📋 Copy for Claude |
| 7 | 📌 Comment | `/comment.html` | `make_comment.py` | 3 pinned-comment variants + Copy & Open YouTube |
| 8 | 🗺️ Stages | `/stages.html` | `make_stages.py` ← `versions.json` + `perf/stages.json` | the 7 stages, "now", rounds with times, copy prompts |
| 9 | 🛤️ Pipeline | `/pipeline.html` | `make_pipeline.py` | every step from research to the A/B test |
| 10 | 🔎 Claims | `/claims.html` | `make_claims.py` ← `perf/claims.json` | content claims + sources, YouTube copyright check |
| 11 | 🩺 Sanity | `/sanity.html` | `make_sanity.py` (runs last) | is this round safe to ship? + recommendations |
| 12 | 💸 Cost | `/cost.html` | `make_cost.py` | time and money per stage, every call |
| 13 | 📐 Spec | `/spec.html` | `make_spec.py` (pandoc) ← `MASTER_SPEC.md` + `SPEC.md` | this spec, readable |
| 14 | 🚀 Release | `/release.html` | `make_release.py` ← `perf/release.json` | **from the moment the creator approves the final**: 📍 *you are here* on a 7-step track (built → watched on TV → scheduled → your Studio checks → public → launch day → after 48 h), what the agent already did, and every check left for the creator with ticks (saved in the browser) and MUST flags |

**Relative links only** on every page (and in `versions.json`), so the same site works at `/` on Fly and under a sub-path on GitHub Pages (`/<repo>/video/`). Every page that toggles `hidden` carries `[hidden]{display:none!important}`.

### 16.2 📖 Reading comfort (every page)

Pages are read, not admired: **ease of reading first** (creator's rule, 2026-11-30). Body text 16–18 px with line-height ≥ 1.5; a reading column of ~72 characters for long text; one emoji per heading; status as words + colour (✅ DONE, 🟢 NOW, ⏳ NEXT), never colour alone; sticky menu that wraps on small screens; tables scroll sideways instead of shrinking. `/spec.html` uses a light paper theme with a sticky **contents sidebar** (h2/h3, current section highlighted), a **🔍 search** box that highlights matching paragraphs, tabs for **🧭 Master spec** and **🎬 This video**, and ↑ Top.

### 16.3 📋 What each page holds

- 🎬 **AI Studio:** when the creator pastes an Ask Studio review (paste the `.fountain` export from `/script.html` into Ask Studio, then its answer back in chat), store it as `perf/ai_studio_feedback.json` (`overview`, `notes[] {emoji, area, scenes, finding, action, why, take, status}`, `titles {matches_style, most_engaging, architecture_first, take}`, `fit {verdict, themes[], risk, fix, question, caveat, take}`). **Reformat, don't rewrite** (keep Studio's points, tighten the wording, one emoji per heading). **Map every note to scenes** and give **our take** (agree / conflicts with this spec / needs the creator); nothing goes into `vo.json` until the creator approves, then the status flips to ✅ applied. Titles feed the A/B kit. The page holds channel stats (CTR, views): tell the creator before pushing it to a public host.
- 🎙️ **Script:** see §12 step 1.
- ✅ **Prereqs:** tools checked live (✅ ready / ❌ missing, with the install command); logins only the creator can do are 🙋 with numbered steps (🎨 Canva via `/mcp` → *claude.ai Canva* → sign in → Allow · 🗝️ `az login` · 🐙 `gh auth login` · 🪁 `fly auth login` · 📺 YouTube token · 🌐 Chrome + Studio); the gates (outlier, spend). Never shows account names, emails or secret values. **Connector logins can't be started by the agent:** when a tool says *"Ask the user to run /mcp"*, stop that branch, keep working on the rest, and point the creator to the page's `/mcp` box.
- 🎞️ **B-roll:** see §10.
- ▶️ **Player:** iframe of `index.html` + synced `<audio>`, scene menu, scrubber, playback shortcuts.
- 📝 **Feedback:** see §12.
- 📌 **Comment:** 3 editable variants (A: the rules + question + Skool link; B: short, mobile-first Skool link; C: builder challenge). The Data API has no pin endpoint and returns 403 on `commentThreads.insert` while a video is private, so the page has **📋 Copy & Open YouTube ↗**; the creator pastes and pins (⋮ → 📌 Pin).
- 🗺️ **Stages:** a track of the 7 stages with "now", then one card per stage: what it does, the rounds already run (id, start, minutes, what), and its prompt with a copy button.
- 🛤️ **Pipeline:** the whole flow as ~21 steps across Research · Phase 1 · Gate · Phase 2 · Delivery · Release · A/B test · Launch · After launch. Each step: status (✓ done · ◷ scheduled · ○ remaining · **! needs fix** · ? not logged), who, links, images. Status is **derived from the files each step produces**, so it can't drift; creator-only Studio steps are ticked in `perf/pipeline_status.json`. The A/B kit sits at the bottom. Two views: ↕ vertical (detailed) and ↔ compact (`?view=compact`).
- 🔎 **Claims:** every content claim with result, scenes and sources; what was left out; the YouTube copyright check (§18).
- 🩺 **Sanity:** verdict tiles (PASS / CHECK / FAIL + counts + runtime vs cap) and checks grouped as **Script** (scene count, words per scene, numbers as words, core message in s02 / recap / CTA, intro with *Şahin*, Skool CTA, comment question) · **Runtime** · **Sync** (every scene voiced, script vs last voiced version, every `w:` cue spoken, no reveal in the last 10 %, ids match) · **Build** (`index.html` fresh, MP4 length, loudness ≈ −22 dB, last check) · **Facts** · **Money** (`cap: null` and no fal calls before the gate) · **Process** · **Secrets** (regex scan) · **Delivery** (every page built, no root-absolute links, Dockerfile sources, git). **💡 Recommendations** from `perf/recommendations.json` (`[{priority: must|should|nice, scenes, title, why, do}]`, written every round, incl. the render feedback "next" items) ranked at the top. Thresholds in `perf/sanity_config.json`. It never fails the build: the QA gate reads the verdict.
- 💸 **Cost:** research stage at the top (time unknown), repo → YouTube elapsed, spend vs cap, agent / machine / elapsed time and money per stage, money by model, the previous video, what kept it down, every fal call. Built from the first draft.
- 📐 **Spec:** §16.2.
- 🚀 **Release** (creator's rule, 2026-11-30): when the creator says the final "looks good" (ideally after watching it on a TV), schedule it (§18 release slot), write `perf/release.json`, build `/release.html` and open it. Creator items: tick *Altered or synthetic content*, read title/description/chapters/links, confirm the schedule in Visibility, one English subtitle track, thumbnail at phone and TV size, unsourced creator claims, optional A/B test; launch day: pin the comment, share on Skool, answer first comments; after 48 h: CTR, average view duration, drop-offs → next video.

Also published (linked from the pages, not the menu): `/renders/draft-vN.mp4` (all versions kept), `/versions.json`, `/SPEC.md`, `/FEEDBACK.md`, `/FINAL_SCRIPT.md`, `/MASTER_SPEC.md`, `/renders/final.mp4`, `captions/en.srt`, `/transcripts/<id>.txt`.

## 17. 🌐 Web hosting

- 🪁 **Fly.io:** nginx:alpine on 8080; **`/` → `review.html`** (`index review.html`); `.md/.txt/.srt/.vtt` as UTF-8 text; `/assets/` sets `types { audio/wav wav; audio/mpeg mp3; }` and `Accept-Ranges`; `/renders/` cacheable with ranges. `Dockerfile` copies every page, `index.html`, `*.md`, `scenes.json`, `versions.json`, `scripts/vo.json`, `assets/`, transcripts, `renders/`. `fly.toml`: `primary_region = "lhr"`, `auto_stop_machines = "stop"`, `min_machines_running = 0`, 256 MB. First deploy: `fly apps create <repo-name>`, then `fly deploy --ha=false`. Watch the org machine limit (destroy old review apps).
- 🐙 **GitHub Pages inside another repo:** `git subtree pull --prefix=video <video repo> main` into the host repo, served at `/<host-repo>/video/` (hence relative links). Wait for the Pages build whose `headSha` matches the push before checking URLs.

## 18. 📺 Publishing to YouTube (private first)

**Full guide: [`docs/YOUTUBE_UPLOAD.md`](docs/YOUTUBE_UPLOAD.md).** Proven on 2026-11-28 (https://youtu.be/mJn4_SS80xc). **Metadata A/B testing (Test & Compare) is always a manual step in Studio**: the API can't start it; the pipeline prepares the variants ([docs/AB_TEST.md](docs/AB_TEST.md)). Tokens come from the Key Vault (§5.2) and are never printed or saved to disk.

| Step | Command | Notes |
|---|---|---|
| 0. 🔎 Claims check (**before every upload**) | re-fetch every source; each claim SUPPORTED / PARTLY / NOT FOUND; replace bot-blocked (403) sources with another primary source; paraphrase anything not said word for word; log in `SPEC.md` + `perf/claims.json` | 🔎 Claims page |
| 🛡️ YouTube copyright check (**after every upload, must PASS**) | open `https://studio.youtube.com/video/<id>/claims` in the creator's signed-in Chrome (read-only) and record it in `perf/claims.json` → `youtube_check` | PASS = "No claims were found in this video". Anything else: stop, tell the creator |
| 💬 Captions (free) | `make_captions.py` | `captions/en.srt` |
| 🖼️ Thumbnail (free) | `thumbnail.html` (1280×720, headline over a keyframe already paid for) → headless Chrome `--screenshot=renders/thumb.png` | no new spend; no faces of real people |
| 📅 Release slot (read-only) | `publish_youtube.py recent` | **latest public or scheduled `publishAt` + 2 days**, UK evening (19:00–23:00); always append after the last one (§2 rule 7) |
| 🏷️ Metadata | `make_youtube_meta.py` | `youtube.json`: title + the description below (§18.1) + tags. Re-run and `update <id> --go` after every change to scenes or versions |
| 🔐 One-time auth (**creator** clicks consent) | `uv run --with google-auth-oauthlib python3 scripts/youtube_auth.py` | stored as `youtube-token-<channel>` **only if the channel title matches** |
| ✔️ Check / dry run | `publish_youtube.py check` · `publish_youtube.py upload` | channel mismatch = exit 1; dry run prints what would be sent |
| 📅 Schedule an uploaded video (creator's say-so) | `publish_youtube.py update <id> --go --publish-at 2026-12-05T19:00:00Z` | private videos only; YouTube flips it public at that time |
| ⬆️ Upload | `publish_youtube.py upload --go --file renders/final.mp4 [--publish-at …]` | **always PRIVATE**; `--publish-at` only on the creator's say-so; `containsSyntheticMedia: true`; thumbnail + captions best-effort; logged in `perf/youtube_uploads.jsonl` |
| 🔁 Post-upload metadata | `publish_youtube.py update <id> --go [--thumb …]` · `verify <id>` | keeps `publishAt`. The API doesn't echo `containsSyntheticMedia`: **tick "Altered or synthetic content" in Studio** |
| ♻️ Replace a version (**every new draft after the first upload**, §2 rule 7a) | `render -q delivery` → `make_youtube_meta.py` → `upload --go` (new, private) → `verify <new>` → Studio claims check on the new id → `delete <old>` (dry run) → `delete <old> --go` | upload first, delete only after the new one processed; repoint `youtube.json`, claims and pages to the new id |
| 🅰️🅱️ A/B kit (free) | `thumbnail.html?v=A|B|C` → `renders/ab/thumb-{A,B,C}.jpg` + 3 titles in `perf/ab.json`, shown on `/pipeline.html#ab` | Test & Compare is started **in Studio** |
| 🅰️🅱️ A/B check | read-only look at Studio → `perf/ab_check.json` → `check_ab.py` | writes `perf/pipeline_status.json`; "Ineligible: not public" is normal for a scheduled video |
| 🌍 Go public (**creator**) | Studio | after sources and links are final, synthetic content ticked, A/B started, pinned comment posted |

### 18.1 📝 The description: required blocks, in this order (creator's rule, 2026-11-30)

Every upload's description carries all of these; `make_youtube_meta.py` builds them, and `/sanity.html` should find each heading.

1. **Hook paragraph** (2–3 sentences: the question, the answer in one line, what's in it for the viewer) + the **core message** line.
2. **👋 Intro**: name, UK base, employers, mission, "Views are my own."
3. **🧑‍✈️ Links**: 👉 Delivery Pilot on Skool (free for students) first, then the video's own pages.
4. **💬 The comment question** (same as the recap scene).
5. **⏱️ Chapters** from `scenes.json` (first at 0:00, each ≥ 10 s; a new scene gets its own chapter).
6. **📚 Sources** headed *"(figures as published by the source, <month year>)"*: the source video first, then its workings page, then one bullet per primary source as `• <publisher>: <what> (<the figure used>): <url>`, then one plain line on the creator's own figures and what they leave out.
7. **🎬 Credit**: "commentary on and a condensed, re-voiced analysis of “<title>” by <channel> (<url>). No footage or audio from the original is used."
8. **🖼️ Image credits** *(modified: restyled with FLUX.2-klein)*: author + licence for every Commons/CC image, "via Wikimedia Commons"; say which photos are the creator's own.
9. **🤖 Made with AI**: every AI-generated element by tool (voice, music, motion, stills, Canva illustrations) and what is built by hand (charts and animations in HyperFrames).
10. **🔁 Version**: `🔁 Version: draft-vN, the Nth iteration (<date>, <runtime>). What changed in every version: <site>/script.html`, read from `versions.json` `current`, so the public description always says which iteration viewers are watching.

Example (local-ai-vs-claude, draft-v10):

```text
📚 Sources (figures as published by the source, November 2026)
• Source video: How Close Is Local AI To Claude? by Locally: https://www.youtube.com/watch?v=MXze8s-7C7M
• Locally: sources and workings: https://locallyexplains.site/how-far-behind-claude-is-local-ai/
• Artificial Analysis Intelligence Index leaderboard: https://artificialanalysis.ai/leaderboards/models
• Qwen3.6-35B-A3B model card (SWE-bench Verified 73.4): https://huggingface.co/Qwen/Qwen3.6-35B-A3B
• Anthropic: Claude 4 (Sonnet 4, SWE-bench Verified 72.7%): https://www.anthropic.com/news/claude-4
• Kimi K3 model card (2.8T parameters): https://huggingface.co/moonshotai/Kimi-K3
• MacRumors: Mac Studio M5 Ultra 512GB: https://macrumors.com/2026/10/28/mac-studio-m5-ultra-512gb-ram/
My DeepInfra figures are my current bot usage (mostly DeepSeek V4.1 Flash 1017); Claude and Gemini plans are not included.

🎬 Credit: commentary on and a condensed, re-voiced analysis of “How Close Is Local AI To Claude?” by Locally (https://www.youtube.com/watch?v=MXze8s-7C7M). No footage or audio from the original is used.

🖼️ Image credits (modified: restyled with FLUX.2-klein): GPU photo by PantheraLeo1359531, CC BY 4.0; Mac Studio by KKPCW, CC BY-SA 4.0; mini PC by Nemo bis, CC BY-SA 3.0, all via Wikimedia Commons. The rig photo is my own.

🤖 Made with AI: narration voice (ElevenLabs), background music (CassetteAI), the hook and rig motion (Nano Banana 2 + Kling) and concept illustrations (Canva AI) are AI-generated. Charts and animations are built in HyperFrames.

🔁 Version: draft-v10, the 10th iteration (30 Nov 2026, 4:58). What changed in every version: https://rifaterdemsahin.github.io/local-ai-setup-plan/video/script.html
```

### 18.2 🚀 The release checklist page (`/release.html`, creator's rule 2026-11-30)

**When:** the moment the creator approves the final ("this version looks good", ideally after **watching it on a TV**). In the same turn: schedule it (release slot rule above, `update <id> --go --publish-at …`), write `perf/release.json`, run `make_release.py` (the build runs it whenever the file exists), **open `/release.html` in Chrome**, and add 🚀 Release as the last menu item (`nav.py`). Reference: [local-ai-vs-claude `/release.html`](https://rifaterdemsahin.github.io/local-ai-setup-plan/video/release.html).

**What it shows, top to bottom:**
1. **📍 You are here**: the release date in UK time (`publish_at_uk`), the slot rule used, links to Studio and the private watch page, and a count of MUST items left.
2. **The 7-step track:** 🛠️ Built & checked → 📺 You watched it on TV → 📅 Scheduled (private) → 🙋 Your Studio checks → 🌍 Goes public → 📌 Launch day → 📈 After 48 h. Done steps are teal ✓, the current one has an amber ring (`you_are_here` in the JSON).
3. **✅ Already done (agent)**, ticked and fixed: delivery render (runtime vs cap, loudness) · content claims (N of M supported) · YouTube copyright check · title + description blocks (§18.1) · thumbnail + captions · private upload (+ old uploads deleted) · the schedule.
4. **📺 You: watch**: watched on TV and approved (date).
5. **🙋 You: in Studio before release**, each a checkbox (ticks saved in the browser, `localStorage`), MUST ones flagged:
   - **MUST** tick *Altered or synthetic content: Yes* (the API can't confirm it)
   - **MUST** read title + description: chapters, source credit, image credits, Skool link
   - **MUST** Visibility shows *Scheduled · <date>, 19:00*
   - one English subtitle track (replacing uploads can leave a duplicate)
   - thumbnail readable at phone and TV size
   - any creator-stated claim: add a source or accept it as their own statement
   - optional A/B test: ask for the kit, start Test & Compare
6. **📌 You: launch day** (after it goes public): **MUST** post + pin the comment (📌 Comment page) · share on Skool · answer the first comments in the first hour.
7. **📈 You: after 48 h**: CTR, average view duration, drop-off points → send to the agent for the next video · apply the A/B winner.

**Data:** `perf/release.json` = `video {id, version, runtime, title, publish_at, publish_at_uk, slot_rule, studio, watch}`, `you_are_here` (a step id), `steps[] {id, label, emoji}`, `groups[] {title, who: agent|you, items[] {key, text, done?, must?, link?, when?}}`. Move `you_are_here` forward as things happen (e.g. `public` after the release time, `launch` once the comment is pinned) and rebuild.

**Studio browser rules:** read-only by default. Expanding a section can make Studio mark the form changed: never press Save for that; press **Undo changes**. "Start a new experiment? This deletes your current experiment" is destructive: **Cancel** and ask the creator. When the agent sets up the A/B test (creator's go-ahead): Details → *A/B testing* → Continue → **Title and thumbnail** → slot 1 = current → type titles 2 and 3 → attach `thumb-B.jpg` / `thumb-C.jpg` to the hidden file inputs (never click them) → **Set test** → **Save** → reload and verify → `check_ab.py` reports no issues.

**🗑️ Deletion rule:** only a video **we created in this session**: in `perf/youtube_uploads.jsonl`, still **private**, on the expected channel, uploaded **within 24 h**. `publish_youtube.py delete <id>` enforces all four. Deletion is permanent: the creator names the video, the dry run shows it, the new version is uploaded first, every deletion is logged.

**Channel guard:** the uploader refuses any channel whose title doesn't contain `YT_EXPECT_CHANNEL` (default `rifaterdemsahin`). For another channel set `YT_EXPECT_CHANNEL` and `YT_TOKEN_SECRET=youtube-token-<channel>`, and run `youtube_auth.py` once.

---

# ✅ F · REFERENCE

## 19. 🚫 Banned in this style

neon, glow, lens flares, particles · purple/blue gradients, glass cards · everything appearing at once · text that moves while it's read · KPI grids of decorative numbers · logos docked in corners (the name badge in scene 1 and the Skool logo on the CTA card are the only logos, both inside cards) · profanity · `VERIFY`/source lower-thirds on screen · a finished diagram dropped on screen in one go (build it as the voice names each part).

## 20. ✅ New video checklist

**🆓 Phase 1 · free**
- [ ] 🚦 **Outlier gate passed: views ≥ 20× subscribers** (`check_outlier.py` → exit 0, `perf/source.json`). Below 20×: stop. Before the repo, the download and everything else.
- [ ] 📦 New repo; copy `MASTER_SPEC.md`, `scripts/` (incl. `nav.py`, `make_stages.py`, `make_spec.py`), `player.template.html`, `review.html` + `versions.json` (from transformers), `thumbnails.html`, `nginx.conf`, `Dockerfile`, `.dockerignore`, `.gitignore`, `package.json`, `hyperframes.json`, `CLAUDE.md`; set the `fly.toml` app name
- [ ] 🧹 **Clean carried-over state:** remove scene-specific CSS at the bottom of `composition.css`; reset `perf/cost_config.json` (`"cap": null`, `previous` = last video); init `perf/stages.json` with `origin.repo` and `origin.repo_created`
- [ ] ✅ **Open `/prerequisites.html` first**: every tool ✅, every 🙋 login done. A connector that needs `/mcp` blocks only its own branch
- [ ] 🪪 Copy own images into `assets/media/src/`: `architect.png`, `developer.png` (name badge), `logo-skool.png` (outro), `assets/me.jpg` (intro)
- [ ] ⬇️ Download and transcribe (§11 steps 1–2)
- [ ] 📝 `SPEC.md` (source, thesis, scenes, ASR fixes, sources) and `perf/claims.json`
- [ ] ✍️ `scripts/vo.json` (§6: numbers as words, `Şahin`, core message in scene 2 + recap + CTA) → `make_vo.py`
- [ ] 🎨 `scripts/scenes.py` (§7.4: vary the visual grammar; name badge in s01; intro with GitHub chip; `w:` cues from the start; outro kit last) → build
- [ ] 🎞️ **Initial B-roll in Phase 1** (§10): `perf/broll.json`, free ones made, Canva once signed in, `/broll.html` checked
- [ ] 📊 Log the round in `perf/stages.json` → rebuild so 💸 Cost, 🗺️ Stages and 🛤️ Pipeline are right
- [ ] 🔍 QA gate (§15) → render `draft-v1.mp4` → 🗣️ render feedback → commit, push, deploy
- [ ] 🔁 Review loop (§12) until the script, structure and layout are approved

**💳 Gate (§13):** explicit go-ahead, a budget, a `FAL_KEY`

**💰 Phase 2 · paid**
- [ ] `make_vo.py --engine elevenlabs --paid` → build (exact word cues)
- [ ] `make_audio.py --paid --single` → `make_media.py --paid` → `make_thumbs.py --paid` → `make_captions.py`
- [ ] Wire hero media → QA gate → render → 🗣️ render feedback → ship
- [ ] One polish review → fix → `render -q delivery`
- [ ] Reconcile spend from `perf/fal_calls.jsonl`
- [ ] `make_youtube_meta.py` → `publish_youtube.py check` → dry run → `upload --go` (**private**) → Studio claims check
- [ ] Every later draft **replaces** the upload (§2 rule 7a)
- [ ] 🚀 Creator watches it on TV and approves → schedule (latest public/scheduled + 2 days) → `perf/release.json` → **open `/release.html`** (§18.2) → creator works through the MUST items

## 21. 📚 Lessons log

Lessons from videos built on this kit. Each entry says whether the generator already has the fix.

**🤖 transformers, "The Remix Engine" (2026-11-29, draft-v1)** · [repo](https://github.com/rifaterdemsahin/transformers):
- **`pop` vs the scene push:** the push tweens `scale` on every direct child of a scene, which overrides `pop`'s scale-from-0, so a popped element is visible before its cue. Fix: `pop` also fades from `opacity: 0`. Check an early frame of any scene with pops, not only the 90% snapshot.
- **Phase 1 loudness:** Kokoro at `data-volume="0.9"` measures ≈ −19 dB mean; use **0.63** (`VO_VOL`) to land at ≈ −22 dB.
- **Copying the kit:** delete scene-specific CSS from the previous video (e.g. `#s09.scene,#s15.scene{background-color:transparent}`); left in, it made the next video's dark CTA render on paper.
- **Kicker at 28 px**, not 26, to clear the reading floor.
- **Short sources:** a 2-minute clip can't fill a 4–18 min explainer; add only verified facts, each listed in SPEC with a primary source.
- **Fly org limit:** 153 of 160 machines. Destroy or scale down old review apps first.

**🤖 transformers (draft-v2 → v3, delivery)**:
- Core message, emojis, story-telling became style rules; the review tool became the home page with versions and stages.
- **Centred flex rows wrap:** `.rules.center` shrinks to half the frame; wrap each row's text in one `<span>` with `white-space:nowrap`.
- **Big numbers in cards** can wrap and push captions out without `check` flagging it: `white-space:nowrap`, size to the card, look at the 90% snapshot *and* a frame from the MP4.
- **Prefix new UI classes** in `review.html` (`.now` collided with `.stage.now`).
- **Fact-check creator notes too**; use a verifiable version and ask.
- First paid build ≈ $1.40 of a $4 cap; **log from the first call**; CassetteAI max 180 s → loop; a pasted key goes session-only and gets rotated.
- Polish round with no notes → straight to the delivery render. `publish_youtube.py update` now keeps `publishAt`. Claims page 10/10, Studio check PASS; pipeline 17/21; A/B title 3 mismatch caught by `check_ab.py` and fixed on the creator's go-ahead.

**🌍 work-and-meaning, "Why 2027 Will Break Traditional Careers" (2026-11-29)** · [repo](https://github.com/rifaterdemsahin/work-and-meaning):
- **~25 min repo → draft-v1**: 11:31 source, 8 claims verified, 16 Kokoro scenes, 0 errors, 6:07 at −21.9 dB.
- **`perf/stages.json` must exist in Phase 1**, or the cost page shows 0 min and the pipeline marks "Repo + brief" remaining.
- **No numeric cap before stage 2**: it falsely marks the spend gate done.
- **Alias `.org` and `.or`**; strip leftover `#sNN.scene{transparent}` rules; mix the full component vocabulary and use `w:` cues in Phase 1.
- J/K/L + Space playback, 🌐 No timecode notes, creator photo resized to `assets/me.jpg`, Rule 2 Skool banner, the script page and the pinned-comment page were added here.
- **Never `npx hyperframes`** (it hung 34 min on an install prompt): use the skill launcher. Active fal key: `fal-key-liquidation`.
- **Cards over background video need an opaque fill** (`rgba(10,16,32,.92)`); recap rule cards each get their own SVG badge.

**🖥️ local-ai-vs-claude, "How Close Is Local AI to Claude? + My Local AI Plan" (2026-11-29/30)** · hosted at `local-ai-setup-plan/video/`:
- **Condensing to ≤ 5 min:** 13:34 → 15–16 scenes, ~750 words → 4:34–4:56. Budget ≈ 18 s per 45-word scene.
- **Description vs narration can disagree** (Kimi memory 1.5 TB vs 1.4 TB): use the spoken, worked figure and log the conflict.
- **Cues on a line's last words fire too late:** cue on an earlier word that names the thing.
- **`[hidden]` vs `display:flex`:** add `[hidden]{display:none!important}` to every page that toggles `hidden`.
- **Body `overflow:hidden` + inner scroll pane = dead arrow keys:** explicit ▲/▼ buttons + a `document` key handler.
- **Generators must tolerate `null` in `perf/`:** use `""` for not-yet-known values.
- **A public repo is the creator's choice** (it publishes photos, plan figures, transcript). Hosting inside another repo: `git subtree` under `video/` + relative links.
- **Sanity page** caught late cues, a scene over the word limit and root-absolute links on its first run.
- **Outlier gate made a hard first step:** this source passed narrowly (20.4× → 20.8× a day later), so the factor is re-checked and logged with a date.
- **Count-ups showed "0" before their cue:** `count()` now fades in at its cue.
- **Initial B-roll in Phase 1:** Commons photos restyled with local Flux ($0) + the creator's rig photo; Canva after the `/mcp` sign-in (5/5 usable, approved; hybrid became the rule).
- **draft-v7 → v8 (paid polish, $0.03):** only s14 re-voiced; music refit free. Paid mix at 0.9 + 1.0 = −19.6 dB; **0.68 + 0.76 ≈ −22 dB**.
- **Ask the source for model names:** "DeepSeek 1017" was **DeepSeek V4.1 Flash 1017**, a Flash-class model, which explained $34.79 for 3.34B tokens.
- **draft-v8 → v9 ($0.04, s11 re-voiced):**
  - **One menu, 13 real pages:** menus had drifted (some pages lacked Comment or Player; "Spec" opened a raw `.md`; Stages was only a modal). `nav.py` now owns the list and rewrites every page's menu at the end of every build; new `/stages.html` and `/spec.html` (pandoc, contents sidebar, search).
  - **Name badge + intro proof:** s01 carries *Rifat Erdem Sahin* with the Claude Certified Architect + Developer badges; s03 adds the GitHub "Top 1% of GitHub committers" chip next to "+ more" (`.cos` widened to 1060 px so it fits on the same row).
  - **Show the base part first:** for a hardware plan, the motherboard (WRX80 + 3995WX) installs on the left before the GPU slots light up on the right; the voice says "for starters, you need a motherboard". Moving the stats strip up freed the bottom chip from the rule tracker (y ≈ 985).
  - **Skool logo on a white pill** in the outro kit: the logo's dark-blue "s" vanishes on the dark card otherwise.
  - **Render feedback at every render** became a rule (§15.2).
  - **Replace the upload on every new draft** became a rule (§2 rule 7a): draft-v9 replaced the draft-v8 private upload.
- **draft-v9 → v10 ($0.19, 8 scenes re-voiced):**
  - **Credentials belong in the intro, not the hook:** the name badge moved from s01 into the s03 white intro card (badges top right, next to "Hi, I'm Rifat"); the hook stays clean. GitHub chip: "Top 1% on GitHub · 600+ repos" (634 repos counted with `gh repo list <owner> --limit 2000`; the API's `public_repos` shows only public ones).
  - **Explain a coined name before using it:** a new s08b says what Jev is in plain words (a traffic controller for my bots, and the cost of not having one) before any scene relies on it; s13 says what it needs.
  - **Runtime levers under a hard cap**, cheapest first: `GAP` 1.0 → 0.75 s and `END_HOLD` 3 → 2 s (free, −5 s on 17 scenes), then trim words in already-paid scenes only when they are re-voiced anyway.
  - **J/K/L looked dead on the review page:** after a dropdown was used, focus stayed in the `<select>` and the key handler ignored every key. Fixed, plus clickable J/K/L buttons (§12).
  - **Class-name collision again:** the new `.pbtn` playback buttons matched the stage modal's copy-prompt buttons. Prefix new UI classes (`.jklbtn`).
  - **`spec.html` broke `hyperframes check`:** any `.html` containing the composition attribute counts as a second root. `make_spec.py` escapes the hyphen (`data&#45;composition&#45;id`).
  - **Release slots:** the creator's rule is now *latest public or scheduled video + 2 days*, always appended (§18).
- **Description blocks are a rule** (§18.1), and the description now names its iteration (🔁 Version line from `versions.json`), updated on the scheduled video without touching `publishAt`.
- **draft-v10 → release:** the creator watched it on TV and approved it; scheduled for **Fri 5 Dec 2026 19:00 UK** (Tony Robbins video 3 Dec 19:00 + 2 days) with the new `update --publish-at`. New 🚀 Release checklist page (`/release.html`). The API lists two English caption tracks after replacing uploads: the creator keeps one.
