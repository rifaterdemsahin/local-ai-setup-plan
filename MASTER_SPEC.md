# 🧭 MASTER SPEC: "Chart-Paper Explainer" video style

The reusable recipe for turning **any talk or video (any language)** into an **English, voice-led, data explainer** in the chart-paper / dark-cockpit style used by [junior-dev-pilots](https://github.com/rifaterdemsahin/junior-dev-pilots) and [november-2026-last-video](https://github.com/rifaterdemsahin/november-2026-last-video).

Follow it top to bottom for a new video. A per-video `SPEC.md` only records what is **specific** to that video (source, thesis, scenes, sources to verify); everything else lives here.

---

## 0. What this style is

| | |
|---|---|
| **Format** | 16:9, 1920×1080, 30 fps, 4–18 min long-form (+ optional 45 s shorts) |
| **Core message** | **AI is moving fast and raising what's expected of everyone's skills: we need to build with AI and learn to fix it.** Every video carries it, whatever the topic (§4 rule 10). |
| **Spine** | One thesis, argued with real numbers, scene by scene. Every scene = one voice line + one picture of one idea. |
| **Voice** | English narrator drives the clock. No on-camera presenter. |
| **Look** | Light *chart paper* for numbers and story; *dark cockpit* for turning points and the close. Orange = the decline / the loser. Teal = the upswing / the winner. |
| **Engine** | [HyperFrames](https://hyperframes.heygen.com): HTML + CSS + GSAP on a paused, seekable timeline → MP4. |
| **Delivery** | Web player + MP4 + timecoded review page on Fly.io; repo on GitHub. |
| **Honesty** | Every figure is sourced in `SPEC.md §Sources` and in the YouTube description (not on screen: the creator prefers clean frames). The source's own caveats stay in the narration. |

---

## 0b. Expected cost, ways of working and delivery

### Expected cost per stage: time and money

**The clock starts when the GitHub repo is created** (`gh api repos/<owner>/<repo> --jq .created_at`). Everything before that is **stage 0, research**, which isn't logged. Measured on transformers (5:37 explainer, 16 scenes, repo created 2026-11-29 00:49:41 UTC):

- **Agent time:** from the start of a round to its shipped commit, including the machine jobs. The first round starts at repo creation, so it includes the creator writing the brief.
- **Elapsed:** time from repo creation to the end of the stage.
- **Creator review time:** the time between rounds is counted separately.

| Stage | Agent time (measured) | Machine time inside it | Elapsed from repo creation | Money (measured) | Expect next time |
|---|---|---|---|---|---|
| **0 · Research · reverse response marketing** (the [youtube-research](https://github.com/rifaterdemsahin/youtube-research) Outlier Scout ranks videos in the creator's field by views ÷ subscribers; the creator watches the top ones and picks one to reverse-engineer; see below) | **unknown**: creator, before the repo exists | – | before +0 | $0 (not logged) | log it next time: note the start time in the brief |
| 1 · Draft rounds: brief + first draft (repo + README brief by the creator 4 min; download, whisper, verify, script, Kokoro, 16 scenes, QA, render, deploy) | 22 min | 4 min (Kokoro 1:47, render 1:41) | draft-v1 live at **+22 min** | $0 | 20–30 min, $0 |
| 1 · Draft rounds: each later round (notes → re-voice changed scenes → rebuild → render → deploy) | 13 min | 4 min (two renders) | draft-v2 live at +5 h 59 min (after an overnight review) | $0 | 10–15 min per round, $0 |
| 2 · Spend gate (key into a session-only env file, live prices, estimate) | 2 min | 0 | +6 h 33 min | $0 | 2–5 min, $0 |
| 3 · Paid build (ElevenLabs voice, stills, 1 music track, 2 × 5 s Kling + free extension, cost page, render, deploy) | 14 min | 10 min (voice 1:39, stills + music 0:32, Kling + extension 6:02, render 1:53) | draft-v3 live at +6 h 47 min | **$1.39** (video $0.70 · voice $0.47 · stills $0.16 · music $0.06) | 15–25 min, **$1.40–2.40** (each extra 5 s clip +$0.35 and +2–3.5 min) |
| 4 · Polish review (re-voice changed scenes only, free music remix) | 1 min (no notes) | 0 | +6 h 57 min | $0 | 5–15 min, $0–0.20 |
| 5 · Delivery render (`-q delivery`, 1080p) | 2 min | 2:13 | +6 h 59 min | $0 | 2–4 min, $0 |
| 6 · YouTube (claims check, captions, free thumbnail, metadata, private upload, scheduled release) | 6 min | 2 min (claims check 1:04, upload ~1:00) | uploaded at **+7 h 05 min**; public 2026-12-01 19:00 UTC | $0 | 5–10 min, $0 (+$0.24 if AI thumbnails) |
| **Total** | **1 h 00 min** across 7 rounds + **unknown research** | **23 min** | **repo → YouTube: 7 h 05 min** (6 h 04 min of it creator review) | **$1.39** | **≈ 1–1.5 h agent time + research, $1.40–2.60** |

The previous video (november-2026-last-video) cost ≈ $3.45 in fal.ai, mostly Kling ($2.10). Fly.io hosting auto-stops when idle: ≈ $0. Biggest levers: Kling seconds (money and time), the number of draft rounds (time) and the creator's review turnaround (elapsed).

### Stage 0 · Research: reverse response marketing (creator)

The creator picks **what to make from what audiences already responded to**, not from guesses:

0. **🚦 Outlier gate (first-principles check, before anything else):** a video is only reverse-engineered if its **views are at least 20× the channel's subscribers**. A 20×+ outlier proves the *idea* travelled beyond the channel's own audience, so the topic and hook are what earned it, not the channel's reach. Example: [How Close Is Local AI To Claude?](https://www.youtube.com/watch?v=MXze8s-7C7M) had **115,353 views on a 5,540-subscriber channel = 20.8× ✅**. Run `python3 -I scripts/check_outlier.py <url>` (public metadata via yt-dlp, no key, no download); it prints the factor, writes `perf/source.json` and **exits 1 below 20×**. Below the gate: **stop**, tell the creator the factor, and pick another video. Never create the repo, download or transcribe first. Override only on the creator's explicit say-so, logged in `SPEC.md §1` with the reason. `/sanity.html` shows the gate as its first check (FAIL if `perf/source.json` is missing or under the gate).
1. **Scout:** the [youtube-research](https://github.com/rifaterdemsahin/youtube-research) project (YouTube Data API v3 collector + dashboard) finds videos in the creator's field whose **views outpaced the channel's subscribers** (the *outlier factor*) and explains the narrative drivers behind them. Example: [Future of Work & AI: Outlier Scout](https://rifaterdemsahin.github.io/youtube-research/future-of-work.html), top 10 at 58×–494×.
2. **Watch and choose:** the creator watches the top outliers and picks one that fits the channel and can be reverse-engineered honestly (claims checkable, rights workable as commentary).
3. **Brief:** create the repo and put the source URL and goal in the README (this is the clock's zero, §0b).
4. **Make it ours:** the source supplies the structure and the proven hook. **The creator's core message (§0) and own learning points come in during the review rounds**, as notes on `/` (📋 Copy prompt), and the agent works them into the script, scenes and recap.

Log it: note the research start time and the chosen outlier (URL, outlier factor) in the brief, so stage 0 gets a time on the cost page instead of "unknown". The pipeline page's research step links to the research page (`perf/stages.json` → stage 0 `links`).

### The pipeline page (always)

**Every video has a pipeline page** (`scripts/make_pipeline.py` → **`/pipeline.html`**, run by the build, in every menu). It shows the whole flow as a vertical pipeline, 21 steps across Research · Phase 1 · Gate · Phase 2 · Delivery · Release · A/B test · Launch · After launch. Each step has:
- a status: ✓ done · ◷ scheduled · ○ remaining · ? not logged;
- who does it (agent or creator);
- links (repo, transcript, claims, script, drafts, cost, media, final MP4, captions, YouTube, Studio);
- images where they help (keyframes, A/B thumbnails).

Status is **derived from the files each step produces** (transcript, vo.json, words.json, media, music, renders, youtube.json, the upload log, claims.json), so it can't drift. The steps only the creator can do in Studio (tick "Altered or synthetic content", start Test & Compare, apply the A/B winner) are ticked in `perf/pipeline_status.json`. The A/B kit sits at the bottom: three thumbnails with downloads, three titles with copy buttons, pairings and the Studio steps. **Two views:** ↕ *Vertical · detailed* (cards with descriptions, links and images) and ↔ *Horizontal · compact* (one dot per step, grouped by phase, wrapping to fit; each dot links to the step's main page). The choice is remembered; `?view=compact` opens the compact view. Statuses: ✓ done · ◷ scheduled · ○ remaining · **! needs fix** (e.g. an A/B title that doesn't match the plan) · ? not logged.

### The prerequisites page (always)

`scripts/make_prereqs.py` → **`/prerequisites.html`** + `prerequisites.json`, run by every build. Tools are checked live (✅ ready / ❌ missing, with the install command); logins that need the creator's own consent are 🙋 with numbered steps. The page never shows account names, emails or secret values. **Connector logins (Canva and any other claude.ai connector) can't be started by the agent:** when a tool says *“Ask the user to run /mcp”*, the agent stops that branch, keeps working on everything else, and points the creator to the page's `/mcp` box: `/mcp` → *claude.ai Canva* → Authenticate → sign in → Allow → `/mcp` shows *connected*.

### The sanity check page (always)

**Every video has a sanity page** (`scripts/make_sanity.py` → **`/sanity.html`** + `sanity.json`), run **last** by `build_composition.py` because it checks the other outputs. It is in the same style as `/claims.html`, with 🩺 Sanity in every top menu. It answers one question: **is this round safe to ship?**
- **Verdict tiles:** PASS (all green) · CHECK (warnings) · FAIL (anything that must be fixed), plus pass/warn/fail counts and the estimated runtime against the cap.
- **Checks, grouped:**
  - **Script:** scene count, words per scene, numbers written as words, core message in s02 / recap / CTA, creator intro with *Şahin*, Skool CTA, comment question.
  - **Runtime:** estimated from measured voice; unvoiced lines use words × measured seconds per word. Cap and headroom.
  - **Sync:** every scene voiced; script changed since the last *voiced* version (info during a script-only proposal, warn otherwise); every `w:` cue spoken in its line; no reveal cued in the last 10 % of a line; `scenes.py` ids = `vo.json` ids.
  - **Build:** `index.html` newer than its sources, latest MP4 length = composition, ≤ cap, loudness ≈ −22 dB (cached per render), last `hyperframes check`.
  - **Facts:** claims supported vs pending, conflicts logged.
  - **Money:** `cap: null` and no fal calls before the gate. **Process:** `perf/stages.json` rounds logged.
  - **Secrets:** regex scan for fal, OpenAI-style, Google, GitHub, OAuth refresh tokens and private keys.
  - **Delivery:** every page built, no root-absolute links, Dockerfile `COPY` sources exist, git remote, clean tree.
- **💡 Recommendations:** `perf/recommendations.json` (`[{priority: must|should|nice, scenes, title, why, do}]`) is written by the agent at the end of every round, as a review of the video and the creator's own material (open questions, mismatches with their other pages, free B-roll they already own, the next video's hook). It is shown ranked at the top of the page.
- Thresholds live in `perf/sanity_config.json` (`max_runtime` in seconds, `words` per scene, `scenes`). The script never fails the build: the QA gate (§8) reads the verdict.
- **Relative links only** on every generated page (`review.html`, `player.html`, `script.html` …, and the paths in `versions.json`), so the same site works at `/` on Fly and under a sub-path on GitHub Pages (`/<repo>/video/`).

### The AI Studio feedback page

When the creator pastes a YouTube Studio **Ask Studio** review (paste the `.fountain` export from `/script.html` into Ask Studio, then paste its answer back in chat), store it as `perf/ai_studio_feedback.json` (`overview`, `notes[] {emoji, area, scenes, finding, action, why, take, status}`, `titles {matches_style, most_engaging, architecture_first, take}`, `fit {verdict, themes[], risk, fix, question, caveat, take}`) and build `/ai-studio-feedback.html` (`make_studio_feedback.py`, run by the build). Rules:
- **Reformat, don't rewrite:** keep Studio's points and examples, tighten the wording, one emoji per heading.
- **Map every note to scenes** and give **our take**: agree / conflicts with this spec (say which rule) / needs the creator. Studio notes are suggestions: nothing goes into `vo.json` until the creator approves, then the status flips to ✅ applied.
- **Titles feed the A/B kit** (§9b): propose A (search), B (curiosity), C (channel angle) from Studio's lists.
- The page holds the creator's channel stats (CTR, views): it's published wherever the site is, so tell the creator before pushing it to a public host.

### The cost page (always)

**Every video has a cost page from its first draft:** `scripts/make_cost.py` → **`/cost.html`** + `cost.json`, and `build_composition.py` runs it on every build, so it can't go stale. It shows: the research stage at the top (time unknown), **repo creation → YouTube elapsed time**, spend vs the cap (no cap before stage 2), **agent time, machine time, elapsed time and money per stage**, where the money went by model, the comparison with the previous video, what kept it down, and every fal call.
- `perf/fal_calls.jsonl`: every paid call, written by `fal_client.py` from the **first** call (money per stage = the calls inside that stage's time window).
- `perf/stages.json`: `origin.repo_created` (GitHub `created_at`, the clock's zero), stage 0 research (time unknown unless the creator notes it), then append each round when it ships: `{stage n, round id, start, end, what, machine: {job: seconds}}` (start = the creator's message, end = the shipped commit; take job times from the background-task output files) and the creator's review wait after it.
- `perf/cost_config.json`: title, cap (set at the spend gate), the previous video's figures, the savings worth naming.
- Linked from the review tool header and the player.

### Ways of working

0. **Pass the outlier gate first** (views ≥ 20× subscribers, `check_outlier.py`), then **start from research** (stage 0): pick a high-response outlier in the field with the youtube-research Outlier Scout; your core message and learning points are added in the reviews.
1. **One repo per video, one Fly app per video**, built from this kit; `SPEC.md` holds only what is specific to the video, this file holds the rest.
2. **Every change is committed, pushed and deployed**, both phases. No local-only states. Commit messages end with the co-author line.
3. **Review loop:** the creator watches on the review site (`/`), leaves timecoded notes, then uses **📋 Copy prompt** on the stage in 🗺️ Stages (or 📋 Copy for Claude) and pastes it in the chat. Each round becomes `draft-vN+1` in the version picker; notes are logged in `FEEDBACK.md`.
4. **Fact-check everything**, creator notes included: a claim without a primary source is reworded to what can be verified and raised as an open question.
5. **Money:** nothing paid before the spend gate. After it: live prices → estimate → stay inside the cap → log every call → `/cost.html`. Keys only from Azure Key Vault into a session-only env file; never in git, docs, logs, prompts or chat. A key pasted in chat is used session-only and should be rotated.
6. **Long jobs** run in the background with `set -o pipefail`; the creator is told what is running and what it costs.
7. **After the fal.ai content generation, auto upload in private mode and check content claims** (before upload: every claim on `/claims.html`; after upload: the Studio claims page must say no claims) (creator's rule, 2026-11-29). Once the paid build passes QA: re-check every claim against its source (§9b step 0), render the delivery file, then upload it **private** without waiting for another go-ahead. **Going public, or scheduling a release, needs the creator's explicit say-so**; space releases at least **2 days** after the channel's last public video (`publish_youtube.py recent`).
7b. **Two pages are standard on every video (creator-approved, 2026-11-30):** **`/prerequisites.html`**, opened at the start of every round (what's installed, what needs the creator's login, which gates are open), and **`/broll.html`**, updated in every B-roll round (shot list → created gallery, with sources and licences). Both are rebuilt by `build_composition.py` and linked in every top menu (✅ Prereqs · 🎞️ B-roll).
8. **Every round ends with a report:** live URL, version, runtime, scene count, spend so far (paid stages), what changed, claims dropped or fixed, open questions. Then wait for review.
9. **Update this MASTER_SPEC at the end of every task** with what was learned (§13), in this repo, and copy it into the video's repo.

### Delivery (what the creator gets, at which URL)

| What | Where | When |
|---|---|---|
| Review tool (home page): version picker, timecoded & general (`🌐 No timecode`) notes, `J`/`K`/`L` & `Space` playback controls, 🗺️ Stages with copy prompts | `https://<app>.fly.dev/` | every round |
| Player (composition + synced audio, scene menu, `Space` + `J`/`K`/`L` playback controls) | `/player.html` | every round |
| **Script review page**: latest version + what changed, scene-by-scene word diff vs previous draft, clean read-through mode, **🎞️ classic screenplay view** (`?view=play`: print/PDF, `.fountain`), **▲/▼ + ↑/↓ scene navigation**, and synced feedback sidebar | `/script.html`, `/FINAL_SCRIPT.md` | always, in every top menu |
| **Pinned comment page**: 3 ready-to-copy pinned comment variants (4 rules + engagement question + Skool link `https://www.skool.com/delivery-pilot-8938`) with 1-click **Copy & Open YouTube** | `/comment.html`, `perf/comment.json` | always, in every top menu |
| Draft MP4s, all versions kept | `/renders/draft-vN.mp4` | every round |
| Versions, stages, prompts | `/versions.json` | every round |
| Spec, feedback log | `/SPEC.md`, `/FEEDBACK.md` | every round |
| Cost page (time and money per stage, spend vs cap, every call) | `/cost.html`, `/cost.json` | always, from the first draft |
| **AI Studio feedback page**: YouTube Studio *Ask Studio* review of the script (paste it in), reformatted with emojis: overview, one card per note (🔍 finding · ✅ action · 💡 why · 🛠️ our take · status 📝 proposed / 🤔 your call / 🙋 needs you / ✅ applied), 🏷️ title ideas with copy buttons, 📺 channel fit, ⚠️ risk and ❓ Studio's question | `/ai-studio-feedback.html` (`perf/ai_studio_feedback.json` → `scripts/make_studio_feedback.py`) | after every Ask Studio review, in every top menu |
| **Prerequisites page**: every tool (live-checked on the build machine: ffmpeg, yt-dlp, Whisper, Kokoro, HyperFrames, local Flux, uv, Chrome), every login only the creator can do (🎨 Canva via `/mcp` → *claude.ai Canva* → sign in with info@pexabo.com · 🗝️ `az login` · 🐙 `gh auth login` · 🪁 `fly auth login` · 📺 YouTube token · 🌐 Chrome + Studio) with step-by-step instructions, and the gates (outlier, spend) | `/prerequisites.html` (`scripts/make_prereqs.py`) | always, in every top menu. **Open it first in a new round** |
| **B-roll page**: scene-by-scene shot list (keywords, orientation, duration), source per shot (📷 own · 🎨 Canva Pro · 🆓 free stock · 🖼️ Commons + Flux · ♻️ reuse · 🤖 AI), why, licensing watch-outs, status, and a gallery of every B-roll created | `/broll.html` (`perf/broll.json` → `scripts/make_broll.py`) | from the first B-roll round, in every top menu |
| **Sanity check page**: verdict (PASS / CHECK / FAIL) + ~30 automated checks (script rules, ≤ runtime cap, voice vs script sync, word cues, late cues, build freshness, render length, loudness, claims, spend gate, secrets scan, relative links, Dockerfile sources, git) + ranked recommendations | `/sanity.html`, `/sanity.json` | always, in every top menu |
| Claims page (content claims + sources, YouTube copyright check, link to Studio claims) | `/claims.html`, `/claims.json` | always; YouTube check after upload |
| **Pipeline page**: every step from research to the A/B test, done / scheduled / remaining, with links, stills and the A/B kit | `/pipeline.html` | always |
| Delivery MP4 + captions | `/renders/final.mp4`, `captions/en.srt` | stage 5 |
| Private YouTube upload + metadata (sources and credits in the description) | YouTube Studio | stage 6, after approval |
| Source code, history | `github.com/rifaterdemsahin/<repo>` | always |

---

## 1. Pipeline: free first, then pay

**Principle: no money is spent until the words, the structure and the layout are approved.** Every change in Phase 1 costs nothing, so iterate there as much as needed. Paid assets (voice, music, footage) are expensive to throw away: a script change after Phase 2 means paying again for the voice of every changed scene, plus a music remix.

```
PHASE 1 · FREE DRAFTS (Kokoro)                                   ┃ GATE ┃  PHASE 2 · PAID POLISH (fal.ai)
URL → download → transcribe → script → Kokoro VO → compose       ┃  💳  ┃  ElevenLabs VO (+word timings) → music + SFX
    → check → render draft-vN → ship → review ─┐                 ┃      ┃  → hero media → thumbnails + captions
                     ▲                          │ (repeat until   ┃      ┃  → render → ship → 1 review → delivery render
                     └──────── feedback ────────┘  approved)      ┃      ┃
```

### 1.1 Phase 1 · free drafts (iterate here)

| # | Step | Command / file | Output |
|---|---|---|---|
| 0 | **Outlier gate (stop if it fails)** | `python3 -I scripts/check_outlier.py "<URL>"` (exit 1 below 20×) | `perf/source.json` (views, subs, factor, pass) |
| 1 | Download audio | `yt-dlp -x --audio-format mp3 -o "%(id)s.%(ext)s" "<URL>"` (inside `transcripts/`) | `transcripts/<id>.mp3` (**git-ignored**) |
| 2 | Transcribe | `whisper <id>.mp3 --language <tr\|..> --model small --output_format all --output_dir .` | `transcripts/<id>.{txt,srt,vtt,json,tsv}` |
| 3 | Script | Write `scripts/vo.json` (§4); visual notes in `visual` | 1 English line per scene |
| 4 | Voiceover (**free**) | `python3 scripts/make_vo.py` (default `--engine kokoro`, voice `bm_george`) | `assets/vo-NN.wav`, `vo.durations.json` |
| 5 | Compose | `python3 scripts/build_composition.py` (word cues `w:…` are **estimated** from word position; §6.3) | `index.html`, `scenes.json`, `player.html` |
| 6 | Check | `npx hyperframes check` + `snapshot --at …`, then **look at the frames** | 0 errors |
| 7 | Render | `npx hyperframes render -q draft -o renders/draft-vN.mp4` | MP4 |
| 8 | Ship | commit → push → `fly deploy --ha=false` | live |
| 9 | Review | `/review.html` → 📋 Copy for Claude → paste → `FEEDBACK.md` → back to 3 / 5 | next draft |

Phase 1 visuals use only HTML/SVG plus labelled **B-roll placeholders** (`.broll`) where paid or recorded footage will go. No music or SFX yet (or silence): judge the story, not the polish.

### 1.2 The spend gate 💳

Move to Phase 2 only when **all** of these are true, and the creator says so explicitly ("go to fal" / "start spending"):

- [ ] **Script locked:** no more wording changes expected in `vo.json` (each later change re-buys that scene's voice).
- [ ] **Structure locked:** scene order, rules and CTA approved.
- [ ] **Layout approved:** every scene's composition and its placeholder slots agreed (which scenes get hero media).
- [ ] **Facts checked** (or accepted as-is by the creator).
- [ ] **Budget agreed:** the creator states a limit; one full paid pass is a handful of dollars (see the table, and **check current prices on fal.ai** before the gate).
- [ ] A `FAL_KEY` is provided for the session (kept in a session-only env file; never committed, never in memory or docs).

### 1.3 Phase 2 · paid polish (fal.ai)

Every paid script **refuses to run without `--paid`**, and every fal call is appended to `perf/fal_calls.jsonl` (endpoint, request id, characters / duration) for cost reconciliation.

| # | Step | Command | fal calls per full pass | Output |
|---|---|---|---|---|
| 10 | Voice + word timings | `python3 scripts/make_vo.py --engine elevenlabs --paid` (one scene: `--only sNN`) | 1 per scene (~4–5k characters total) | `assets/vo-NN.wav` + `vo-NN.words.json` |
| 11 | Re-compose | `python3 scripts/build_composition.py` (word cues now **exact**) | 0 | timings follow the new voice |
| 12 | Music + SFX | `python3 scripts/make_audio.py --paid` (after VO changes, only `--remix`, which is free) | 4 music cues + 8 SFX, cached | `assets/music.mp3`, `assets/sfx/*.wav` |
| 13 | Hero media | `python3 scripts/make_media.py --paid` (`--only sNN`) | 1 still + 1 image-to-video clip per hero scene | `assets/media/sNN.mp4` |
| 13b | Real B-roll (**free**, can run in Phase 1): ladder in §10b | `record_broll.py` → `record_broll_cf.py` → creator ⌘⇧5 → `kenburns.py` | 0 fal (rung 2 uses Cloudflare Browser Rendering) | `assets/media/sNN.mp4` + `.recording.json` |
| 14 | Thumbnails | `python3 scripts/make_thumbs.py --paid` → `/thumbnails.html` → headless-Chrome export | 3 stills | `renders/thumb-*.png`; each card on `/thumbnails.html` has **⬇️ Download PNG** (`?dl=<name>` → nginx sends `Content-Disposition: attachment`, so it downloads on any browser) and **↗ Open** (new tab) |
| 15 | Captions | `python3 scripts/make_captions.py` (free; uses the word timings) | 0 | `captions/en.srt` |
| 16 | Render, ship, review | as steps 6–9, **one** review round on the polish (levels, music, media) | 0 | `draft-vN.mp4` |
| 17 | Delivery | `npx hyperframes render -q delivery -o renders/final.mp4` | 0 | publishable MP4 |

### 1.3a The outro is a kit, not a build step

Every video ends on the same **Delivery Pilot on Skool** end card over the **cockpit-at-dusk** clip. The kit lives in **`work-and-meaning/kit/outro/`** (clip, scene markup, CSS, voice line, README). Reuse it as is: `"reuse": "../work-and-meaning/kit/outro/cockpit-dusk.mp4"` in `scripts/media.json` costs $0. Only the voice line is re-voiced per video (≈ $0.03 with ElevenLabs). Change the kit itself only on the creator's say-so, and copy any change back into the kit.

### 1.3b Cost controls (creator's rules, transformers v3)

1. **Lock before you spend:** script and pacing are final before the voice; keyframe stills are generated and *looked at* before any video call (`make_media.py --images` → check → `--video`). No full-length video retries.
2. **Animate only what benefits:** Kling clips are **5 s** and only on scenes where motion adds something (an opening, a "picture this" moment, the CTA). Everything else stays a diagram, or a still with a free slow zoom. `make_media.py --extend` (free) stretches a 5 s clip to its scene with a slow push on the last frame.
3. **Reuse before you generate:** a clip or still already paid for in another video is copied (`"reuse": "<path>"` in `scripts/media.json`) instead of regenerated. Deduplicate prompts.
4. **Trim narration** before TTS (35–60 words per scene, numbers as words); one voice pass, then `--only sNN` for changes.
5. **One music track** sized to the final edit: `make_audio.py --paid --single` (CassetteAI caps at 180 s; the track is looped with a 6 s crossfade to the edit length). No trial tracks; SFX only if asked.
6. **Estimate before every paid batch** (`make_media.py --estimate`, live prices from `https://api.fal.ai/v1/models/pricing?endpoint_id=…`), state it to the creator, stay inside the approved cap.
7. **Log and publish the spend:** every call goes to `perf/fal_calls.jsonl` from the very first call; `python3 scripts/make_cost.py` builds **`/cost.html`** + `cost.json` (spend vs cap, by model, vs the previous video, what kept it down, every call), linked from the review tool and player.

Reference prices (fal, 2026-11-29): nano-banana-2 $0.08/image · Kling v2.5 turbo pro i2v $0.07/s · ElevenLabs multilingual-v2 $0.10 per 1k characters · CassetteAI $0.02/min · ElevenLabs SFX v2 $0.002/s. A 5–6 min explainer with 2 new clips came to about $1.40 (transformers v3) vs about $3.45 for the previous video.

**Re-spend rules in Phase 2:** a wording change re-voices only the changed scenes (`--only`), then `make_audio.py --remix` (free). A layout change is free. A new hero clip costs one still plus one clip. Never regenerate cached SFX or music (`--force`) unless the creator asks.

### 1.4 Where the keys are

All API keys live in the creator's **Azure Key Vault `dp-kv-deliverypilot`** (resource group `deliverypilot-rg`). Access needs the creator's Azure sign-in (`az login`), so the name alone exposes nothing. Load keys **into a session-only env file** (scratchpad, `umask 077`) and never into git, docs, memory or chat:

```bash
az keyvault secret show --vault-name dp-kv-deliverypilot --name <SECRET-NAME> --query value -o tsv
```

| Purpose | Secret name(s) | Env var used by scripts |
|---|---|---|
| fal.ai (voice, music, SFX, media, thumbnails) | `fal-key-liquidation` (active, updated 2026-11-18; older `FAL-AI-KEY` / `fal-key` were rotated) | `FAL_KEY` |
| Cloudflare Browser Rendering (B-roll rung 2) | `CLOUDFLARE-BROWSER-TOKEN` + `cloudflare-account-id` | `CF_BROWSER_TOKEN`, `CF_ACCOUNT_ID` |
| YouTube OAuth desktop client (used to mint channel tokens) | `youtube-client-secret` (JSON, `installed` client) | read directly by `scripts/youtube_auth.py` |
| YouTube upload token, **rifaterdemsahin** channel | `youtube-token-rifaterdemsahin` (JSON: client_id, client_secret, refresh_token) | read directly by `scripts/publish_youtube.py` |
| YouTube upload token, *Pexabo LTD Admin* channel (**not** this channel) | `youtube-token` | (other projects) |
| YouTube Data API key (read-only public data, e.g. stats) | `YOUTUBE-API-KEY` | |

Note: the generic `google-oauth-*` set is **Gmail-only** (no YouTube scope). One Google login (info@pexabo.com) manages several brand channels, and **every channel needs its own token**. Name new ones `youtube-token-<channel>`.

Before every commit, scan for leaked keys: `grep -rIl "<key prefix>" . --exclude-dir=.git` must return nothing.

> **Rule: always commit, push and deploy after every change, in both phases.** No local-only states.

### Tooling setup (macOS, once)

- `brew install ffmpeg yt-dlp openai-whisper flyctl` (Homebrew Python blocks `pip install`: never pip into it).
- Kokoro TTS venv: `uv venv ~/.venvs/kokoro --python 3.12 && uv pip install --python ~/.venvs/kokoro/bin/python kokoro-onnx soundfile`; run TTS with `HYPERFRAMES_PYTHON=~/.venvs/kokoro/bin/python`.
- HyperFrames CLI via the skill launcher: `node ~/.claude/skills/hyperframes/scripts/plugin-cli.mjs <cmd>` (≙ `npx hyperframes <cmd>`); pin the version in `package.json`.
- Never pipe a long job into `| tail` without `set -o pipefail`: it hides failures (exit 0 on a crash).

---

## 2. Repository layout

```
/
├── MASTER_SPEC.md          ← this file (style + process, reused across videos)
├── SPEC.md                 ← this video: source, thesis, scene table, translation fixes, sources to verify
├── FINAL_SCRIPT.md         ← generated: read-through + shooting script (timecodes, on-screen, visual, narration)
├── IMPROVEMENTS.md         ← ranked upgrade plan (voice, music/SFX, fal.ai media, packaging)
├── FEEDBACK.md             ← carried-over rules, known gaps, review rounds
├── README.md               ← links: live player, review page, MP4, repo
├── transcripts/<id>.*      ← source-language transcript (mp3 ignored)
├── scripts/
│   ├── vo.json             ← SOURCE OF TRUTH for the words: [{id, label, text}]
│   ├── check_outlier.py    ← stage-0 gate: views ≥ 20× subs → perf/source.json
│   ├── make_prereqs.py     ← /prerequisites.html: tools (live) + logins (/mcp, az, gh, fly) + gates
│   ├── make_broll.py       ← /broll.html from perf/broll.json: shot list, sources, licences, gallery
│   ├── make_sanity.py      ← /sanity.html: ~30 checks + perf/recommendations.json
│   ├── make_studio_feedback.py ← /ai-studio-feedback.html from perf/ai_studio_feedback.json
│   ├── make_vo.py          ← vo.json → assets/vo-NN.wav + vo.durations.json
│   ├── scenes.py           ← scene markup + reveal cues + rule numbers (EDIT THIS for visuals)
│   ├── build_composition.py← scenes.py + durations → index.html, scenes.json, player.html
│   ├── make_final_script.py← vo.json + index.html → FINAL_SCRIPT.md
│   └── composition.css     ← the design system (§3)
├── assets/vo-NN.wav        ← voice lines
├── index.html              ← GENERATED HyperFrames root composition (never hand-edit)
├── player.template.html    ← web player; generator injects SCENES + TOTAL_DURATION
├── player.html             ← GENERATED
├── review.html             ← timecoded feedback UI on the MP4
├── renders/draft-vN.mp4    ← renders (ignore renders/.* temp dirs)
├── assets/broll/           ← B-roll stills (Commons/free stock restyled with local Flux), src/ = originals
├── assets/media/sNN.mp4    ← B-roll footage per scene (own clips, Ken Burns, stock) + .sources.json
├── Dockerfile · nginx.conf · fly.toml · .dockerignore · .gitignore
└── package.json · hyperframes.json · meta.json · CLAUDE.md · AGENTS.md
```

---

## 3. Design system

### 3.1 Tokens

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

### 3.2 Type (all bundled in HyperFrames; no @font-face needed)

| Role | Face | Size |
|---|---|---|
| Headline `.h` | Outfit 800, −2% tracking, 1.04 line-height | 84 px, top 120 px, max-width 1700 px |
| Kicker `.kick` | JetBrains Mono 600, +14% tracking, caps, orange (teal on dark) | **28 px** (clears 28 px reading floor), top 64 px |
| Big numbers `.num` / `.big` | Archivo Black, −3% tracking | 90–300 px |
| Body `.sub`, card `p` | Inter 500 | 32–36 px |
| Labels `.mono` | JetBrains Mono 600 caps | **≥ 28 px** |
| Source line `.src` | JetBrains Mono 500, grey, bottom 40 px | 28 px |
| Accent classes | `.org` / `.or` (orange, `#C2410C` on white cards), `.tl` (teal), `.gr` (grey) | support both `.org` and `.or` so agents never lose accent colour |

Headline emphasis: `<em>` = orange word, `<strong>` = teal word. One emphasised phrase per headline.

### 3.3 Grid and safety

- 96 px outer margins; content inside x 96–1824, y 64–1040.
- Reading text ≥ 28 px (phone floor). Too many words → cut words, never shrink type.
- A hero (number, chart, object) fills ≥ 40% of the frame width or height.

### 3.4 Scene anatomy (every scene)

```
.kick       CONTEXT IN MONO CAPS            (who / where / when)
.h          The claim, with one <em>/<strong> word
[hero]      the one picture: bars | big number | cards | diagram | receipt | list
.sub/.chip  one supporting sentence or the honesty caveat (optional)
.tracker    1 OWN · 2 PILOT · 3 … · 4 …      (rule progress, scenes inside a rule section)
```

### 3.5 Component library (`scripts/composition.css`)

| Component | Markup | Use it for |
|---|---|---|
| **Vertical bars** | `.bars > .col > (.v.num, .b[height], .lbl)` | then vs now; forecasts (2–4 bars) |
| **Horizontal bars** | `.hbars > .row > (span, .hb[width], b)` | comparing 2–3 rates (productivity vs profit vs pay) |
| **Stat card** | `.card` + `.mono` label + `.num` | one figure with its label; border colour = meaning |
| **Card pair / trio** | 2–3 `.card` at fixed lefts | before/after, contrast; a trio only when the three are genuinely parallel |
| **Big number** | `.big` / `.num` + `count` cue | the headline figure counts up |
| **Strike & replace** | `.big.strike` + `.bar` + new `.big` | myth → truth ("OLD GAME" → "NEW RULES") |
| **Line chart (SVG)** | `<path class="ln" pathLength="1">` + `draw` cue | trends, divergence, the "split" |
| **Step line** | SVG path of steps | erosion over time |
| **Metaphor diagram** | SVG (road vs wild path, a well draining, a pie slice) | the abstract idea as an object |
| **Receipt** | `.receipt > .line > (span, b)` | prices, per-unit costs |
| **Stats strip** | `.stats > .st > (.num, p)` | a company story in 4–5 numbers |
| **Rules list** | `.rules > .r > (.n, text)` | the close: the numbered takeaways |
| **Stamp** | `.stamp` | a disruptor arriving ("+ AI") |
| **Chip** | `.chip` | the honesty caveat |
| **Rule banner** | `rule_banner(n, title)` → `.rule-banner > (.rn, .rt)` | replaces the headline at the start of each rule section |
| **Rule tracker** | `rule: n` on the scene → `.tracker > .pill(.done/.on)` | persistent 1-2-3-4 progress, bottom-left |
| **Money bill split** | `.bill > .bill-in > .seg.wk/.seg.ow` + `to` flexGrow + `count` with `from` | "of every $100": a share shrinking |
| **Emoji / icon rider** | `.emo` or `.plane` + `ride` cue on an SVG path id | a character travelling along a line (rich 🤑 vs poor 😟, a plane on a route) |
| **Old vs new price** | `.cmp.old` (struck through) + `.receipt` | pricing-model shift |
| **B-roll slot** | `.broll` (dashed, labelled) | a real screen recording to capture: never fake a real product UI or a real person's post |
| **Hero / B-roll media** | `media={"kind": "bg"}` · `{"kind": "frame", "rect": [x,y,w,h]}` · `{"kind": "frame", "fit": "contain", "rect": …}` on the scene | `bg`: full-bleed behind a dark scene (scene background transparent). `frame`: a window onto full-frame footage. `frame` + `contain`: a whole screen recording shrunk into a 16:9 rect. The generator puts media at the root (never inside a timed scene) and adds a last-frame hold |
| **CTA end card** | `.cta` (centred card: kicker, `.cta-title`, `.cta-sub`, `.cta-pill`s, `.cta-link`) + plane on a route | the final scene: one centred call to action pointing to **Delivery Pilot on Skool** (`https://www.skool.com/delivery-pilot-8938`), never GitHub |
| **Rule 2 Skool banner** | `.card.skool-ban` (full-width bottom banner inside Rule 2: Build Agency, Not Credentials) | highlights hands-on Delivery Pilot Skool courses (`skool.com/delivery-pilot-8938`, free for students) |
| **Centred recap** | `.h.center` + `.rules.center` | the rules recap and the comment question, before the CTA |
| **Creator intro card** | `.intro-card` (`.avatar.photo` using `assets/me.jpg` resized under 2 MB from [`assets/rifat erdem sahin.jpeg`](https://github.com/rifaterdemsahin/work-and-meaning/blob/main/assets/rifat%20erdem%20sahin.jpeg)) + `.hi` + `.fullname` + `.cos` + `.ichip` + `.mission` + `.own-views` | right **after the hook**: who's talking (name, UK base, past employers IBM/Microsoft/Goldman Sachs/Accenture/Capgemini, mission), ~15–20 s, with "views are my own" |
| **Star field** | `stars(seed, n, w, h)` (deterministic) | the unknown / scale / ambition |
| **CTA card** | `.skool` | community invite in the final scene |
| **🎬 Reusable outro kit** | [`kit/outro/`](kit/outro/README.md) in work-and-meaning: `cockpit-dusk.mp4` (10 s, paid once, reuse free) + `outro_scene.py` + `outro.css` + `outro_vo.json` | the last scene of **every** video: copy the kit instead of rebuilding or re-paying (4 steps in its README) |

### 3.5b Emoji

**Use emojis wherever they make sense** (creator's rule, 2026-11-29): about one per headline, rule banner, card label, chip or recap row, chosen for meaning (🧠 know · 🎨 taste · 🛠️ build · 🔧 fix · 📈 growth · ⚖️ rights · ✂️ cut · 🏆 award · 🤝 deal · 🧾 receipt · ⚠️ caveat). Also as characters (riders on a chart, a 🎓 in a CTA). Never inside a number or a count-up, never several in a row, never as bullet decoration. Renders use Apple Color Emoji on macOS: check them in the snapshots.

### 3.6 Light vs dark

- **Light (paper):** data, evidence, case studies (≈ 70% of scenes).
- **Dark (cockpit):** the reframe (scene 2), the principle (e.g. "AI is a workhorse"), a hero case, and the close.
- Alternate so no more than ~4 light scenes run in a row.

---

## 4. Script: translation and adaptation rules

1. **Structure first.** Read the whole transcript; list its arguments in order; map each to one scene (12–20 scenes for 5–8 min).
2. **One scene = one voice line ≈ 35–60 words ≈ 14–25 s.** About 19 spoken words per idea revealed.
3. **Condense, don't transcribe.** Keep every argument and its strongest number; drop repetition and asides. Target ~150 English words per minute; expect ~3:1 compression from a casual talk.
4. **Clean language.** No profanity, no insults.
5. **Localise.** Drop references only the source audience knows (local apps, local statistics); keep vivid images that travel.
6. **Fix ASR errors before translating** and list each fix in the video's `SPEC.md` (names, companies and products are the usual casualties: "EI" → AI, "Golden Sachs" → Goldman Sachs, "VIX" → Wix…).
7. **Numbers:** say them as words in `vo.json` ("fifty three", "four point seven five billion") so TTS reads them right; show them as figures on screen.
8. **Drop what you can't reconstruct.** Garbled claims or unclear sources → leave out and note "left out of vN" in `SPEC.md §Sources`.
9. **Keep the honesty beats** (the source's own caveats) and add one where a number is contested.
10. **Retention structure:**
    - **Hook (scene 1):** the bold line plus the headline number within ~12 s.
    - **Scene 2:** the old deal is dead; **state the core message** (§0: AI raises the bar, so build with it and learn to fix it); promise the N rules.
    - **Core message throughout:** tie at least one rule to *building with AI* and one to *fixing it*, and say it again in the recap and the CTA. If the source's rules don't fit, add the link in a clause ("Rule one: know the machine, so you can build with it").
    - **Creator intro (right after the hook):** "Quick intro before we start. I'm Rifat Erdem Şahin, based in the UK..." Always use the creator's real photo from [`assets/rifat erdem sahin.jpeg`](https://github.com/rifaterdemsahin/work-and-meaning/blob/main/assets/rifat%20erdem%20sahin.jpeg) resized to `assets/me.jpg` (< 2 MB so HyperFrames inlines it cleanly; never fall back to a monogram when the photo is available). In the voice text, write the name as **Şahin** so TTS pronounces it the Turkish way.
    - **Rule 2 / Agency banner:** Whenever a rule discusses building agency or practical skills over static credentials, include a bottom banner highlighting **Delivery Pilot Skool courses** (`skool.com/delivery-pilot-8938`, free for students).
    - **Signpost every rule** as its section starts ("Rule two: …").
    - **A pattern interrupt** every ~60 s or after 3+ data scenes ("Too many numbers? Remember one.").
    - **An open loop** at the end of a section that bridges into the next rule.
    - **Second-last scene:** centred recap of the rules (with their build/fix clauses) + one line of the core message → "Which rule is yours this year? Tell me in the comments."
    - **Last scene:** a dedicated, **centred CTA end card**: Delivery Pilot on Skool (`https://www.skool.com/delivery-pilot-8938`), free for students, "link in the description", "see you in the cockpit". Always point the primary CTA badge to Skool (`https://www.skool.com/delivery-pilot-8938`), not GitHub. The CTA gets its own scene and voice line; never share it with the recap.
11. **Tell it as a story.** Narrate what the speaker said, conceded or did. Leave interviewers, hosts and moderators out of the voice and the frame unless their question is the point (creator note, transformers v2).
12. **Credit the source** in the description (the creator prefers no on-screen credit). If the source is a third party, confirm the rights or frame the piece as commentary before publishing.

### `scripts/vo.json` format

```json
[{"id":"s01","label":"Hook: the $100 split","visual":"Animated $100 bill splits ...","text":"If you're not wealthy today, ..."}]
```

`id` = scene id (`sNN`), `label` = player menu + FINAL_SCRIPT heading, `visual` = the shooting-script visual note, `text` = exactly what the narrator says.

---

## 4b. fal.ai, Phase 2 only (FAL_KEY in a session-only env file, never committed)

| Need | Endpoint | Notes |
|---|---|---|
| Voice | `fal-ai/elevenlabs/tts/multilingual-v2`, voice `George`, `timestamps: true` | character timestamps → word timings → `w:` cues + SRT |
| SFX | `fal-ai/elevenlabs/sound-effects/v2` | ~4 s per effect; `fal-ai/elevenlabs/sound-effects` (v1) failed |
| Music | `cassetteai/music-generator` (`prompt`, `duration` s, **max 180**) | one track for the whole edit (`--single`), looped with a crossfade past 180 s |
| Stills | `fal-ai/nano-banana-2` (`aspect_ratio: 16:9`) | never ask for text inside images |
| Motion | `fal-ai/kling-video/v2.5-turbo/pro/image-to-video` (`duration: "5"`) | animate an approved still only; slow camera moves; `--extend` covers the rest of the scene for free (v2.1 standard was used before transformers v3) |

Client: `scripts/fal_client.py` (stdlib queue client: submit → poll → download).

## 5. Voiceover

| | Phase 1 · free drafts | Phase 2 · paid polish |
|---|---|---|
| Engine | **Kokoro** (local, free): `make_vo.py` default | **ElevenLabs George via fal**: `make_vo.py --engine elevenlabs --paid`, or the creator's voice clone |
| Voice | `bm_george` (British male), speed 1.0 | `George` (British storyteller) or the creator's own voice |
| Word timings | estimated (word position ÷ words × line length) | exact (ElevenLabs character timestamps) |
| Level | Phase 1: `VO_VOL = 0.63` (`data-volume="0.63"`), mean ≈ −22 dB, peak ≈ −5 dB (with no music bed, `0.9` lands too hot at −19 dB) | Phase 2: `data-volume="0.9"` with side-chain ducked music bed, mean ≈ −22 dB |
| Music | none (judge the story, not the polish) | 4 act cues, crossfaded 3 s, side-chain ducked (ratio 6, release 600 ms), bed at about −30 LUFS under a −18 LUFS voice |
| SFX | auto-placed by cue kind: wipe → whoosh .18 · pop → thud .32 · count → tick .22 · bars → swell .2 · plane ride → jet .28 · strike → marker .3 · rule banner → chime .3 | |

One WAV per scene. Durations are measured and written to `assets/vo.durations.json`; **timing is derived from them, never typed by hand.**

---

## 6. Timing and motion

### 6.1 Timeline maths (in `build_composition.py`)

```
VO_LEAD = 0.4 s   voice starts after the cut
GAP     = 1.0 s   breath after each line
OVERLAP = 0.7 s   wipe transition overlap
END_HOLD= 3.0 s   last frame hold

start[i+1] = start[i] + VO_LEAD + vo[i] + GAP
dur[i]     = VO_LEAD + vo[i] + GAP + OVERLAP        (last: + END_HOLD instead of OVERLAP)
total      = start[last] + dur[last]
```

### 6.2 Motion vocabulary (the only moves allowed)

| Cue | Motion | Ease / duration |
|---|---|---|
| scene in | left-to-right `clipPath` wipe | power3.inOut, 0.7 s |
| scene life | whole scene pushes 1.00 → 1.03 | linear, full duration |
| headline | rise 40 px + fade | power3.out, 0.8 s, at +0.5 s |
| `rise` / `riseX` | up 50 px / in from right 80 px + fade | power3.out, 0.8 s |
| `pop` | scale 0 → 1 | back.out(2), 0.6 s |
| `fade` | opacity | power2.out, 1 s |
| `grow` / `growX` | bar from its base | power3.out 1.2 s / power2.out 1 s |
| `draw` | SVG stroke draws on | power2.inOut, 2.5–4 s |
| `count` | number counts to its value (`extra=[to, pre, suf, dec, from?]`, so it can count *down* from a previous value) | power2.out, 1.6 s |
| `to` | any GSAP vars (`extra={...}`), e.g. `flexGrow` to resize a bill segment, `x/y` to pop a pie slice | per vars |
| `ride` | element follows an SVG path (`extra=["#pathId", seconds, rotate?]`, MotionPathPlugin; `rotate=90` for the plane icon) | power2.inOut |
| `drain` | fill sinks to 12% | power2.inOut, 4 s |

### 6.3 Cues

Each reveal is cued `(selector, kind, cue, extra)`, where `cue` is a **fraction** of the voice line or a **word cue** `"w:word"` / `"w:word#2"` (n-th occurrence), resolved from the ElevenLabs word timings in Phase 2, and **estimated from the word's position in the line** in Phase 1 (Kokoro gives no timings). Write word cues from the start, so they become exact automatically when the paid voice arrives. Put them in `WORD_CUES` in `scenes.py`. **Reveal a thing on the word that names it.**

Selector rules: scope everything under the scene id. To pick the *n*-th match use `"selector@n"` (0-based). **Never use `:nth-of-type` on `.card`**, because it counts every `div` in the scene and silently matches nothing.

---

## 7. The generator contract (`scripts/scenes.py` → `scripts/build_composition.py`)

```python
S.append(dict(
  id="s04", dark=False, rule=0, kick="BLOCK (CASH APP)",
  html="""<div class="h">Fewer people. <strong>More profit.</strong></div> ... """,
  anims=[(".card@0","rise",0.10,None), (".c1","count",0.25,[-40,"","%",0]), (".chip","rise",0.62,None)]))
```

- The generator writes `index.html` (root `data-composition-id="main"`, one `<section class="scene clip">` per scene, one `<audio id="voNN" class="clip">` per line), `scenes.json` (ids, starts, labels, total) and `player.html` (from `player.template.html`).
- `index.html` and `player.html` are **build outputs**. Edit the generator, CSS or `vo.json`, then rebuild.
- HyperFrames contract it satisfies: every timed element has `class="clip"`, `data-start` and `data-duration`; one paused root timeline registered on `window.__timelines["main"]`; no `Date.now()`, no random values, no network calls; audio as separate `<audio>` elements with ids.

---

## 8. QA gate (before every ship)

1. `npx hyperframes check`: **0 errors**. Warnings you may accept: `nested_structure_needs_subcomposition`, `composition_file_too_large` and `timeline_track_too_dense` (the single-file pattern). Everything else gets fixed:
   - `GSAP target not found` → a dead selector (see §6.3).
   - `text_below_floor` → raise to 28 px.
   - `contrast` → darken the orange label (`#C2410C`).
   - `text_occluded` exactly at a scene's start time → false positive from the clip-path wipe (the checker ignores `clipPath`); accept it after confirming in the snapshot.
   - `text_box_overflow` / `canvas_overflow` → shrink that number or widen its card.
2. `npx hyperframes snapshot --at <each scene at 90% of its length>` → read the contact sheet: no collisions, no off-frame paths, every number readable, labels not crossing lines.
3. After the render: `ffprobe` (h264 + aac, expected duration), one extracted frame, `ffmpeg -af volumedetect` (mean ≈ −22 dB).
4. Live: `curl` the player, `/review.html`, `/cost.html`, `/claims.html`, `/pipeline.html`, the MP4 (`video/mp4`) and one WAV (`audio/wav`) for 200.
5. **Sanity gate:** `/sanity.html` shows **0 FAIL**; every WARN is fixed or named in the round report.
6. **Telemetry & Suite Gate (`perf/` contract):**
   - `perf/stages.json` **must exist** with `origin.repo` (`owner/repo`), `origin.repo_created` (from `gh api repos/<owner>/<repo> --jq .created_at`), and the active round's `start`, `end`, `what`, and `machine` job seconds. Verify `cost.json` has `agent_minutes > 0` and `pipeline.html` marks *Repo + brief* and *Draft rounds* as `DONE`.
   - `perf/cost_config.json` **must leave `"cap": null` in Phase 1** (setting a numeric cap before Stage 2 falsely marks the Spend Gate as `DONE` on `/pipeline.html`).
   - Run a regex audit for dead or unstyled classes (`org` vs `or`, scene-specific transparent overrides in `composition.css`) and confirm `w:word` cues are used in `scenes.py` rather than raw float fractions wherever possible.

---

## 9. Web delivery (Fly.io)

- **nginx:alpine** on port 8080; **`/` → `review.html`** (the review tool is the home page, so reviewers land on it by default; `index review.html`); the player is `/player.html`; `.md/.txt/.srt/.vtt` served as UTF-8 text; `/assets/` sets `types { audio/wav wav; audio/mpeg mp3; }` and `Accept-Ranges`; `/renders/` is cacheable with ranges.
- `Dockerfile` copies: `player.html review.html index.html *.md scenes.json versions.json`, `scripts/vo.json`, `assets/vo-*.wav`, `transcripts/<id>.{txt,srt}`, `renders/`.
- `fly.toml`: `primary_region = "lhr"`, `auto_stop_machines = "stop"`, `min_machines_running = 0`, 256 MB shared CPU. First deploy: `fly apps create <repo-name>`, then `fly deploy --ha=false`.
- Pages: **`/`** = **`/review.html`** review tool (version picker + 🗺️ Stages) · **`/player.html`** player (iframe of `index.html` + synced `<audio>`, scene menu, scrubber) · **`/renders/draft-vN.mp4`** · `/SPEC.md` · `/SCRIPT.en.md` · `/FEEDBACK.md` · `/transcripts/<id>.txt`.

---

## 9b. Publishing to YouTube (private first)

**Full guide: [`docs/YOUTUBE_UPLOAD.md`](docs/YOUTUBE_UPLOAD.md)** (parts, one-time setup, what an upload does, the go-public checklist, reuse in future projects, troubleshooting). Proven on 2026-11-28: draft-v7 uploaded privately, then **published** by the creator: https://youtu.be/mJn4_SS80xc. **Metadata A/B testing (thumbnail and title Test & Compare) is always a manual step in Studio**: the API can't start it; the pipeline only prepares the variants ([docs/AB_TEST.md](docs/AB_TEST.md)).

Ported from `live-overlay-video/scripts/publish.py`; tokens come from the Key Vault (§1.4) and are never printed or saved to disk.

| Step | Command | Notes |
|---|---|---|
| 0. Claims check (**before every upload**) | re-fetch every source in `SPEC.md §5`; each claim SUPPORTED / PARTLY / NOT FOUND; replace sources that block bots (403) with another primary source (e.g. the administrator's own notice); paraphrase anything the source doesn't say word for word; log the table in `SPEC.md` | transformers: 10 claims re-checked; two 403 sources replaced (Interpath), a misquote-prone line paraphrased in the description |
| Claims page (**always**) | `perf/claims.json` → `python3 scripts/make_claims.py` (the build runs it) → **`/claims.html`** + `/claims.json`, in every menu (review tool, player, cost page) | every content claim with result, scenes and source links; what was left out; the YouTube copyright check |
| YouTube copyright check (**after every upload, must PASS**) | open `https://studio.youtube.com/video/<id>/claims` in the creator's signed-in Chrome (read-only; the Data API doesn't expose Content ID claims) and record what it says in `perf/claims.json` → `youtube_check` | PASS = "No claims were found in this video". Anything else: stop, tell the creator, don't schedule or publish. transformers: PASS on 2026-11-29 |
| Captions (free) | `python3 scripts/make_captions.py` | `captions/en.srt` from the ElevenLabs word timings |
| Thumbnail (free) | `thumbnail.html` (1280×720, headline over a keyframe already paid for) → `"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless=new --hide-scrollbars --window-size=1280,720 --virtual-time-budget=4000 --screenshot=renders/thumb.png file://$PWD/thumbnail.html` | no new fal spend; no faces of real people |
| Release slot (read-only) | `python3 -I scripts/publish_youtube.py recent` | last 10 uploads with privacy, upload and `publishAt` times; schedule ≥ 2 days after the last public video, in the UK evening (the channel's usual 19:00–23:00) |
| Metadata | `python3 scripts/make_youtube_meta.py` | `youtube.json`: title, description with **chapters from `scenes.json`**, intro and "views are my own", CTA link, AI disclosure, tags |
| One-time auth (**creator** clicks consent) | `uv run --with google-auth-oauthlib python3 scripts/youtube_auth.py` | uses the Key Vault client `youtube-client-secret`; consent page → info@pexabo.com → the **rifaterdemsahin** brand channel; stored in the Key Vault as `youtube-token-rifaterdemsahin` **only if the channel title matches**. Done once per channel; future projects reuse it |
| Check (read-only) | `python3 -I scripts/publish_youtube.py check` | prints which channel the token belongs to; mismatch = exit 1 |
| Dry run | `python3 -I scripts/publish_youtube.py upload` | prints exactly what would be sent |
| Upload | `python3 -I scripts/publish_youtube.py upload --go --file renders/final.mp4 [--publish-at 2026-12-01T19:00:00Z]` | **always PRIVATE**; `--publish-at` (creator-approved only) makes YouTube flip it public at that time; plus `containsSyntheticMedia: true`; thumbnail A and `captions/en.srt` best-effort; logged in `perf/youtube_uploads.jsonl` |
| Post-upload metadata | `python3 -I scripts/publish_youtube.py update <id> --go [--thumb renders/ab/thumb-B.jpg]` · `verify <id>` | re-push title, description, tags, status (embeddable, AI disclosure; **keeps `publishAt`**, so a scheduled release survives an update). The API accepts `containsSyntheticMedia` but doesn't echo it back: confirm "Altered or synthetic content" in Studio; `verify` shows processing, thumbnail, captions |
| Replace a version | `upload --go` (new) → `verify <new id>` → `delete <old id>` (dry run) → `delete <old id> --go` | **upload the new version first**, delete the old one only after the new one has processed |
| A/B kit (**every video**, free) | `thumbnail.html?v=A|B|C` (three angles over keyframes already paid for: idea · number/proof · identity) → headless Chrome → `renders/ab/thumb-{A,B,C}.jpg` (1280×720 JPG, under 2 MB) + three titles in `perf/ab.json` + [`docs/AB_TEST.md`](docs/AB_TEST.md); shown with download and copy buttons on `/pipeline.html#ab` | three thumbnail angles (number · identity · emotion) + three titles; Test & Compare is started **in Studio** (no API) |
| A/B check (**after the creator uploads the variants**) | read-only look at `https://studio.youtube.com/video/<id>/edit` in the creator's Chrome → record what Studio shows in `perf/ab_check.json` (titles list, thumbnail count, each status + tooltip reason, AI use, saved) → `python3 -I scripts/check_ab.py` | compares with the plan in `perf/ab.json` plus API facts (live title, privacy, schedule); writes `perf/pipeline_status.json` (`ab_test_started`, `synthetic_content_ticked`, `ab_issues`), so `/pipeline.html` shows ✓ or **! needs fix**. **Ineligible: "Your video is not public"** is normal for a scheduled video: the test starts when it goes public. Exit 1 when something differs from the plan |
| **Pinned comment page (`/comment.html`, in every top menu)** | `python3 scripts/make_comment.py` (auto-run by `build_composition.py`) → **`/comment.html`** + `perf/comment.json` | generates 3 editable pinned comment variants (Variant A: 4 rules + question + Skool link `https://www.skool.com/delivery-pilot-8938`; Variant B: short mobile-first above-the-fold Skool link; Variant C: builder challenge). Because YouTube Data API v3 has no `comments.pin` endpoint and returns `HTTP 403` on `commentThreads.insert` while a video is `private`/scheduled, `/comment.html` provides a 1-click **📋 Copy & Open YouTube ↗** button and automatically opens the page so the creator can paste (`⌘V`) and click **⋮ → 📌 Pin** |
| Go public (**creator**) | YouTube Studio | after the sources and links in the description are final, "Altered or synthetic content: Yes" is set, the A/B test is started, and the pinned comment is posted; the creator flips visibility (or lets the scheduled `publishAt` release it) |

**Studio browser rules (A/B and other checks):** read-only by default. Expanding a section can make Studio mark the form as changed (Save becomes active) even though nothing was edited: never press Save for that; press **Undo changes** and confirm Save is grey again. Editing an A/B test shows "Start a new experiment? This deletes your current experiment": that's destructive, so **Cancel** and ask the creator first. Uploading the variants is the creator's job (or the agent's in their Chrome when asked); the API can't do it. **When the agent sets up or fixes the test (creator's go-ahead):** Studio → Details → *A/B testing* → "Start a new experiment? This deletes your current experiment" → Continue → choose **Title and thumbnail** (Title-only would drop the thumbnail test) → slot 1 is the current title + thumbnail → type titles 2 and 3 → attach `renders/ab/thumb-B.jpg` and `thumb-C.jpg` straight to the slots' hidden file inputs (never click them: that opens a native picker) → check the typed titles → **Set test** → **Save** ("The test is ready and will start once you save your changes") → reload and verify → record in `perf/ab_check.json` → `check_ab.py` must report no issues.

**Deletion rule:** we only ever delete a video **we created in this session**:
- it's in `perf/youtube_uploads.jsonl` (uploaded by our tooling),
- it's still **private** (no audience),
- it's on the expected channel,
- it was uploaded **within the last 24 h**; in practice it's the video uploaded that same day.

`publish_youtube.py delete <id>` enforces all four and refuses anything else (public or unlisted videos, videos not in our log, older uploads unless the creator confirms with `--allow-older`). Deletion is permanent, so the creator names the video, the dry run shows exactly which one, and the new version is uploaded and processed first. Every deletion is logged in `perf/youtube_uploads.jsonl`.

Channel guard: the uploader **refuses** any channel whose title doesn't contain `YT_EXPECT_CHANNEL` (default `rifaterdemsahin`). For another channel in a future project, set `YT_EXPECT_CHANNEL` and `YT_TOKEN_SECRET=youtube-token-<channel>`, and run `youtube_auth.py` once for it. All YouTube credentials live in the Key Vault (§1.4); nothing goes in `~/.config` or the repo.

## 10. Review loop

0. **Versions and stages.** `versions.json` lists every draft (`id`, date, runtime, MP4, a per-version scene map and script in `renders/<id>.scenes.json` / `renders/<id>.vo.json`, and what changed), plus `current` and the `stage` the video is at. The review tool reads it: a **version picker** (`?v=draft-v1` opens an older one; notes are stored per version, and old notes stay aligned because each version keeps its own scene map) and a **🗺️ Stages** button that opens a modal of the expected stages of updates: 1 Draft rounds (free) → 2 Spend gate 💳 → 3 Paid build → 4 Polish review → 5 Delivery render → 6 YouTube (private), with "you are here". It also opens once on a reviewer's first visit. Each stage has a **📋 Copy prompt** button: `stages[].prompt` in `versions.json`, with `{current}`, `{next}`, `{site}` and `{notes}` filled in (notes = the reviewer's notes on the latest version), so the creator can paste a ready prompt to drive the next iteration. Prompts never contain keys; they point at the Key Vault. Under the video, a **🕘 Previous changes** section lists every version (newest first) with what it changed and an *open* link, so the reviewer remembers what was already asked for and done before writing new notes. Reference implementation: [transformers `review.html`](https://github.com/rifaterdemsahin/transformers/blob/main/review.html) + [`versions.json`](https://github.com/rifaterdemsahin/transformers/blob/main/versions.json); copy both for a new video.
1. Reviewer opens the site (`/` = the review tool) or `/script.html` (the interactive script review page, linked in every top menu).
   - **Playback shortcuts (mandatory in both `/review.html` and `/player.html`):** **`Space`** and **`K`** toggle play/pause (even when the `<video>` element or a toolbar button has focus; blur active buttons so `Space` never double-triggers); **`J`** seeks −5 s; **`L`** seeks +5 s; **`←`/`→`** seek ±2 s (±5 s in player); **`,`/`.`** step ±1 frame.
   - **Timecoded & Timecode-Independent Notes:** Press **`N`** at a moment for a timecoded note, or press **`G`** (or tick **`🌐 No timecode`**) for a general, timecode-independent note that applies to the whole video, script, or tooling (`[GENERAL] ALL` in markdown export). Pick a type (visual / voice / script / timing / fact / other) and a priority (must / should / nice), write the note, then **⌘+Enter**.
   - **Interactive Script Page (`/script.html` in every top menu):** Generated on every build by `scripts/make_script.py` (called automatically by `build_composition.py`). Always displays the latest version and its `versions.json` changelog, highlights which scenes changed vs the previous draft with inline `<del>`/`<ins>` word diffs, offers both **🎬 Shooting Script (Scene by Scene)** and **📖 Clean Read-Through (Narration Only)** tabs, and shares the same `localStorage` feedback list with `review.html` so the creator can read the script and submit scene-level or general feedback directly from `/script.html`.
     - **🎞️ Screenplay (Script Only) tab** (`/script.html?view=play`, the tab is kept in the URL): classic screenplay format in Courier Prime on a white page. Title page (title, "Written by Rifat Erdem Şahin", source credit, version + date, Skool contact) → `FADE IN:` → per scene a numbered slugline (`INT. CHART-PAPER STUDIO — DAY` for paper scenes, `INT. DARK COCKPIT — NIGHT` for dark ones, label in brackets) → the `visual` note as action → `SUPER: “headline”` for the on-screen text → `NARRATOR (V.O.)` cue centred → timecode as a parenthetical → narration indented as dialogue → `WIPE TO:` (last: `FADE OUT.`, `THE END`). Scenes revised since the previous version carry a `*` revision mark in the right margin. Buttons: **🖨️ Print / PDF** (print CSS hides the app chrome, title page on its own page), **⬇ .fountain** and **📋 Copy text** (Fountain plain-text screenplay). Click a scene to leave feedback on it.
     - **Scene navigation (every tab):** floating **▲ / ▼** buttons with an `SNN / total` counter (disabled at the ends), **↑/↓ or K/J** for previous/next scene, **Home/End** for first/last, **Enter** to open feedback on the selected scene. Keys are ignored while typing in a field. The selected scene is outlined in teal and scrolled to the centre.
     - **Script-only proposal rounds:** when the creator asks for script changes to be approved first, keep the previous script as `scripts/vo.vN.json`, copy the new one to `renders/draft-vN+1.vo.json`, add `draft-vN+1` to `versions.json` with `runtime: "script only (not voiced)"` and the previous MP4/scenes, run only `make_script.py`, and open `/script.html` for approval. Re-voice, render and ship only after the approval.
2. **📋 Copy for Claude** produces `N. **[mm:ss.s] SNN · type · PRIORITY**: note`, followed by that scene's voice line → paste in chat.
3. Log the notes in `FEEDBACK.md` under "Draft vN: your notes" and act on them by type:
   - voice / script → `vo.json` → `make_vo.py`
   - visual / timing → `build_composition.py` / `composition.css`
   - fact → `SPEC.md §Sources` + the scene's `.src`
4. **Phase 1:** rebuild with Kokoro (free). **Phase 2:** re-voice only the changed scenes (`make_vo.py --engine elevenlabs --paid --only sNN`), then `make_audio.py --remix`. Then `make_final_script.py` → check → render `draft-v(N+1).mp4` → copy `scenes.json` + `scripts/vo.json` to `renders/draft-v(N+1).{scenes,vo}.json` → add the version at the top of `versions.json` (set `current`; bump `stage` when a stage is passed) and to `SPEC.md §0 Versions` → bump the title + MP4 link in `player.template.html` → commit, push, deploy. Keep older MP4s so the picker can compare.
5. A larger rewrite (a retention brief) → keep the previous `vo.json` as `scripts/vo.vN.json` and log the brief and each note → change in `FEEDBACK.md`.

---

## 10a. B-roll sourcing: hybrid and cost-first (creator's rule, 2026-11-30)

**Hybrid is the rule (creator-approved after the Canva trial, draft-v6):** Canva Pro is part of the pipeline, but never the only source. Each scene gets the cheapest source that's honest about what it shows:
- **real things** (the creator's rig, dashboards, tools): own footage, or licensed photos restyled with local Flux;
- **ideas and concepts** (three gaps, hybrid routing, a buyer's guide): **Canva** AI images/designs, exported 1920×1080;
- **everyday real-world clips:** free stock (the Canva connector can't search Canva's stock library);
- **AI video:** last resort, only with the creator's approval.

Why Canva is worth paying for here: on-brand concept frames in minutes (5/5 usable first time), editable designs that double as thumbnails and posts, one set of licence terms instead of per-photo CC credits, and hours saved per video. `/broll.html` carries a **🤝 Why buy Canva + why hybrid** card (`why_hybrid` in `perf/broll.json`) and the 💳 trial verdict.

**Placement patterns that worked (draft-v6):**
- **Full-frame opener that dims:** the Canva image fills the scene, then a `to` cue drops it to ~0.14 opacity on the first content word (`(".cbg", "to", "w:coding", {"opacity": 0.14, "duration": 0.8})`), so the cards read on top (s02).
- **Texture under data:** a static full-bleed image at ~0.2 opacity under bars or charts (s04).
- **Motif reveal:** start at opacity 0 and fade to ~0.24 on the concept's word (`w:hybrid`, s08). Cards over imagery get an **opaque** fill (`rgba(10,16,32,.9)`).
- **Split layout:** the illustration on the left (700×394, rounded), the content on the right (s10).
- **Wide strip + label:** a cropped 16:9 strip next to a big number, with an **“illustrative”** chip whenever an AI image looks like the creator's real thing (s11b).
- Full-frame `<img>` sits inside the scene with `data-layout-ignore`. Kickers stay on top (`.scene .kick{z-index:3}`).


Collect the initial B-roll **in Phase 1**, scene by scene, cheapest and most trusted first. Avoid leaning on expensive AI video:

| Order | Source | Use it for | Licensing / workflow |
|---|---|---|---|
| 1 | **📷 Own footage**: the creator's photos, phone clips, screen recordings (`record_screen`, ⌘⇧5) | the creator's real setup (rig, dashboards, their own tools running) | free, most trusted. Crop out hostnames, keys, client data |
| 2 | **🎨 Canva Pro** (account **info@pexabo.com**, via the Canva connector: `/mcp` → *claude.ai Canva*; OAuth app creds `canva-mcp-CANVA-CLIENT-ID/SECRET` in Key Vault `dp-kv-deliverypilot`) | design-led overlays, icon cutaways, motion-graphic backgrounds, stock assembled into a finished design | export the **composed design** (MP4/PNG). Never extract a raw Canva stock element as a standalone file. Flag anything marked personal-use only, and check audio licences |
| 3 | **🆓 Free no-watermark stock**: Pexels, Pixabay, Mixkit, Coverr | clean standalone MP4s of everyday scenes (coding at night, server fans, light streaks) | free for commercial video, no attribution required. Don't resell unaltered clips. Avoid recognisable faces and brand UIs |
| 4 | **🖼️ Real product photos → local Flux restyle**: find a photo (Wikimedia Commons API, no key needed, or **Google Images with *Tools → Usage rights → Creative Commons***), then restyle it with **local FLUX.2-klein** (`mflux-generate-flux2-edit --image-paths src.jpg --prompt "…same object on deep navy #0A1020, soft teal rim light, no text, no logos" --steps 4 --width 1024 --height 768`, ≈ 1 min each on a 64 GB Mac, free) | real hardware/products that must look *original* and on-brand (a GPU, a Mac Studio, a mini PC) | **restyling does not create a licence**: start from a CC/free-licensed image, log author + licence in `perf/broll.json`, and credit it in the description (CC BY / BY-SA: “Author, licence, via Wikimedia Commons (modified)”; BY-SA edits stay BY-SA). An image search result without a usage-rights filter is **not** cleared. Flux usually removes small logos, which helps keep frames brand-neutral |
| 5 | **♻️ Reuse** a clip already paid for in another video | the CTA cockpit, recurring motifs | free (§1.3b rule 3) |
| 6 | **🤖 AI video** (fal, after the spend gate) | only bespoke concepts nothing else covers | paid: estimate first, 5 s max per clip |

**Canva via the connector (proven 2026-11-30, 5/5 usable):** `generate-image` (16:9, prompt with the house palette, "no text, no logos") returns a media id, but the downloadable files are only 200×112 thumbnails. For full resolution, wrap each image in a design: `create-design` (format *Presentation (16:9)*, references `[media id]`, brief "only the referenced image, full bleed, no text") → `export-design` PNG 1920×1080 → download to `assets/broll/canva/`. Log the media id and the editable design link in `perf/broll.json` (`canva_media`, `canva_design`, `placement`). The connector **can't search or export Canva's Pro stock library**: real stock clips come from free sites or the Canva web app by hand. Canva AI video (`create-video`) uses the creator's monthly AI limit and needs their explicit OK (give the connector's heads-up first). Canva AI images aren't real footage: never use them where the creator's real setup is the point. `/broll.html` shows a 💳 *Canva trial* verdict card (`canva_trial` in `perf/broll.json`).

Process: write `perf/broll.json` (`principles[]`, `shots[] {scene, shot, keywords, orient, dur, source, site, why, watch, status, file}`), fetch and make what's free, place it in `scenes.py` (stills as `<img src="assets/broll/…">` inside the scene, footage as `media={…}`), and build `/broll.html`. Shots that need a sign-in (Canva) or the creator (own recordings) stay listed with status 🔐 / 🙋 until done.

## 10b. Real footage: the B-roll strategy ladder

Every `.broll` slot gets **real** footage of the real product. Work down the ladder and stop at the first rung that works; record the method in `assets/media/<scene>.recording.json`.

| Rung | Method | When | Tool |
|---|---|---|---|
| 1 | **Local headless Chrome** recording (DevTools screencast → ffmpeg 30 fps) | public site that lets automated browsers in (e.g. base44.com) | `scripts/record_broll.py <shot>` |
| 2 | **Cloudflare Browser Rendering**: a self-identified Cloudflare service; progressive screenshots for typing + one full-page shot, composed into eased scrolls | the site challenges local headless browsers but serves Cloudflare's service (e.g. lovable.dev) | `scripts/record_broll_cf.py <shot>` (needs the Cloudflare keys, §1.4) |
| 3 | **Creator recording**: ⌘⇧5 in the creator's own Chrome, optionally logged in | logged-in views (your own project, social posts) or rungs 1–2 both blocked | `docs/SCREEN_RECORDING.md` Option B → I convert it |
| 4 | **Stills + Ken Burns**: images found via Google / Bing Images, official press kits, Wikimedia, Unsplash / Pexels, animated with slow zoom/pan and crossfades | nothing above works, or a still tells it better | `scripts/kenburns.py <scene> img1 img2 … --seconds N` |
| 5 | Keep the **labelled placeholder** | last resort; never fake a UI | `.broll` |

Rules on every rung:
- **Public pages only** for automated rungs: never sign up, log in or enter credentials. A prompt may be typed but is **never submitted**.
- **Cookie banners:** the privacy-preserving choice (reject / necessary only).
- **Bot checks:** never click, solve or evade a challenge. If a site challenges a rung, move down the ladder. Rung 2 is acceptable because Cloudflare's service identifies itself and the site chooses whether to serve it.
- **Cosmetic hiding** (a time-limited promo bar) only for small non-content elements, recorded in provenance (`hide_text`).
- **Rung 4 images need clearance:** image search finds pictures, it doesn't license them. Prefer the company's press kit, your own screenshots, Creative Commons (Bing: *License* filter; Google: *Tools → Usage rights*), Unsplash or Pexels; otherwise use only under UK fair dealing for criticism/review with on-screen or description credit. Log each image's URL and licence in `assets/media/<scene>.sources.json`.
- The generator drops a scene's `.broll` placeholder automatically once `assets/media/<scene>.mp4` exists.

## 11. Banned in this style

neon, glow, lens flares, particles · purple/blue gradients, glass cards · everything appearing at once · text that moves while it's read · KPI grids of decorative numbers · logos docked in corners · profanity · `VERIFY`/source lower-thirds on screen (keep sources in SPEC + description) · a finished diagram dropped on screen in one go (build it as the voice names each part).

---

## 12. New video checklist

**Phase 1 · free**
- [ ] **🚦 Outlier gate passed: views ≥ 20× subscribers** (`python3 -I scripts/check_outlier.py <url>` → exit 0, `perf/source.json`). Below 20×: stop and pick another video. This comes before the repo, the download and everything else.
- [ ] New repo; copy `MASTER_SPEC.md`, `scripts/`, `player.template.html`, `review.html` + `versions.json` (from transformers, §10 step 0), `performance.html`, `thumbnails.html`, `nginx.conf`, `Dockerfile`, `.dockerignore`, `.gitignore`, `package.json`, `hyperframes.json`, `CLAUDE.md`; set the `fly.toml` app name
- [ ] **Clean carried-over state immediately:** remove any scene-specific CSS at the bottom of `scripts/composition.css` (e.g. `#s02.scene,#s15.scene{background-color:transparent}`); reset `perf/cost_config.json` with `"cap": null` and `previous` set to the last video's breakdown; initialize `perf/stages.json` with `origin.repo` and `origin.repo_created` (`gh api repos/<owner>/<repo> --jq .created_at`)
- [ ] **Open `/prerequisites.html` first**: every tool ✅, and every 🙋 login done (Canva: `/mcp` → *claude.ai Canva* → sign in → Allow; `az login`; `gh auth login`). A connector that needs `/mcp` blocks only its own branch: keep working on everything else and tell the creator
- [ ] Download and transcribe the source (§1.1 steps 1–2)
- [ ] Write `SPEC.md` (source, thesis, scene table, ASR fixes, sources to verify) and `perf/claims.json` (every claim mapped to scenes and primary source URLs)
- [ ] Write `scripts/vo.json` (§4: numbers as words, `Şahin` with cedilla for Turkish pronunciation, core message in scene 2 + recap + CTA) → `make_vo.py` (Kokoro)
- [ ] Write the scenes in `scripts/scenes.py` (§3.5 components: vary visual grammar across bars, count-ups, SVG paths, strike & replace, cards, and `.broll` placeholders; use `"w:word"` cues from the start so Phase 2 ElevenLabs word timings snap in automatically) → build
- [ ] **Collect the initial B-roll in Phase 1** (§10a): write `perf/broll.json` (one row per shot: keywords, orientation, duration, source, why, licence watch-out, status), make the free ones (own footage, Commons/free stock + local Flux restyle, reuse), design the Canva ones once signed in, place them in `scenes.py`, and check `/broll.html` (gallery + 🔐/🙋 rows)
- [ ] Log Stage 1 round start/end and machine job durations in `perf/stages.json` → re-run `build_composition.py` so `cost.html`, `claims.html`, and `pipeline.html` reflect exact telemetry
- [ ] QA gate (§8, including telemetry gate §8.5) → render `draft-v1.mp4` → commit, push, `fly apps create`, `fly deploy`
- [ ] Review loop (§10) until the script, structure and layout are approved

**💳 Gate (§1.2):** explicit go-ahead, a budget, a `FAL_KEY`

**Reusable across projects (once per machine / account):** Azure CLI signed in (`az login`) for the Key Vault (§1.4); Playwright pipx venv and Kokoro venv (§1 tooling); YouTube channel tokens in the Key Vault (§9b).

**Phase 2 · paid**
- [ ] `make_vo.py --engine elevenlabs --paid` → build (exact word cues)
- [ ] `make_audio.py --paid` → `make_media.py --paid` → `make_thumbs.py --paid` → `make_captions.py`
- [ ] Wire hero media (`media={...}` in `scenes.py`) → QA gate → render → ship
- [ ] One polish review → fix → `render -q delivery`
- [ ] Reconcile spend from `perf/fal_calls.jsonl`
- [ ] `make_youtube_meta.py` → `publish_youtube.py check` → dry run → `upload --go` (**private**); creator fills sources and links, then makes it public in Studio

---

## 13. Lessons log

Lessons from later videos built on this kit. Each entry says whether this repo's generator already has the fix; if not, apply it in the new video's copy (and here, when convenient).

**transformers, "The Remix Engine" (2026-11-29, draft-v1)** · [repo](https://github.com/rifaterdemsahin/transformers) · fixes live in its `scripts/`:
- **`pop` vs the scene push:** the push tweens `scale` on every direct child of a scene, which overrides `pop`'s scale-from-0, so a popped element is visible before its cue. Fix: `pop` also fades from `opacity: 0` (`build_composition.py`, the `const pop=` line). Check an early frame of any scene with pops, not only the 90% snapshot. *Not yet patched here.*
- **Phase 1 loudness:** Kokoro lines normalised to −18 LUFS with no music measure ≈ −19 dB mean at `data-volume="0.9"`. Use **0.63** (a `VO_VOL` constant in `build_composition.py`) to land at ≈ −22 dB. Phase 2 (music + SFX) keeps 0.9 until measured. *Not yet patched here.*
- **Copying the kit:** delete scene-specific CSS from the previous video, e.g. `#s09.scene,#s15.scene{background-color:transparent}` (this video's background footage). Left in, it made the next video's dark CTA render on paper. Add "remove scene-specific CSS" to the §12 copy step.
- **Kicker at 28 px**, not 26 (`.kick` in `composition.css`), to clear the 28 px reading floor in `hyperframes check`. *Not yet patched here.*
- **Short sources:** a 2-minute clip can't fill a 4–18 min explainer on its own. Keep its thesis and quotes, and add only verified facts that explain or test each claim, each listed in SPEC §5 with a primary source.
- **Fly org limit:** `fly deploy` warned the org is at 153 of 160 machines. Destroy or scale down old review apps before starting new ones.

**transformers (2026-11-29, draft-v2)**, creator notes and QA:
- **Core message, emojis, story-telling** are now style rules (§0, §3.5b, §4 rules 10–11).
- **Review tool is the home page** with versions and a stages modal (§9, §10 step 0).
- **Centred flex rows wrap:** `.rules.center` uses `left:50%; translateX(-50%)`, so its width shrinks to half the frame and long rows wrap into two columns. Wrap each row's text in one `<span>` and add `white-space:nowrap`.
- **Big numbers in cards:** a 120 px quote ("Not yet.") wrapped and pushed its caption out of the card, and `check` didn't flag it. Use `white-space:nowrap` and size to the card, and look at every changed card in the 90% snapshot *and* one frame pulled from the MP4.
- **Class names in `review.html`:** `.now` is the now-playing bar; a new `.stage.now` picked up its `flex-wrap`. Prefix new UI classes.
- **Fact-check creator notes too:** a note's claim ("Stone said the script was cut in half") had no source; the director's own making-of gave a verifiable version ("the last ten pages"). Use that and ask.

**transformers (2026-11-29, draft-v3, first paid build)**:
- **Total ≈ $1.40 of a $4 cap** (see the cost page): one voice pass, 2 stills, 2 × 5 s Kling, one music track; the CTA reused the previous video's cockpit clip.
- **Log from the first call:** the previous video's `perf/fal_calls.jsonl` started late, so its cost could only be read off the fal dashboard.
- **CassetteAI max is 180 s**: a single track must be looped (crossfade) for longer edits.
- **A key pasted in chat** goes into a session-only env file (`umask 077`, scratchpad) and nowhere else; ask the creator to rotate it after (or use short-lived keys).

**transformers (2026-11-29, delivery + scheduled release)**:
- Polish round with no notes → no spend, no duplicate draft: went straight to the delivery render (`renders/final.mp4`, 68 MB).
- Auto private upload after the paid build is now the rule (§0b item 7); this one was scheduled for 2026-12-01 19:00 UTC on the creator's request, two days after the previous release.
- `publish_youtube.py update` used to rewrite the status without `publishAt`, which would have cancelled a scheduled release; it now keeps it.
- The YouTube API doesn't echo `containsSyntheticMedia`: tick "Altered or synthetic content" in Studio.

**transformers (2026-11-29, stage costs)**: measured time and money per stage (§0b). The cost page is now built on every build from the first draft, with time next to money per stage; the review tool remembers previous changes.
- **Claims page** (`/claims.html`, in every menu): 10/10 content claims supported; YouTube Studio claims check PASS ("No claims were found in this video"), linked to https://studio.youtube.com/video/ClPn5a1IfP8/claims.
- **Pipeline page** (`/pipeline.html`): 17/21 steps done; remaining = tick AI content, upload the A/B variants (3 free thumbnails + 3 titles), go public (scheduled), apply the winner.
- **A/B check** (`check_ab.py`): the creator uploaded 3 thumbnails + 3 titles; Studio says Ineligible until public (normal); AI use = Yes; **title 3 holds thumbnail C's description instead of the planned title** → flagged "needs fix" on the pipeline. Fixing it deletes and recreates the experiment, so it waits for the creator.
- **A/B fixed** on the creator's go-ahead: recreated as Title and thumbnail (A+1, B+2, C+3) with the planned title 3; Set test → Save → reload verified; `check_ab.py`: no issues; still scheduled.

**work-and-meaning, "Why 2027 Will Break Traditional Careers | Tony Robbins" (2026-11-29, draft-v1 execution audit)** · [repo](https://github.com/rifaterdemsahin/work-and-meaning):
- **Fast end-to-end Phase 1 (~25 min repo → draft-v1):** YouTube `wc6-X5Z4hpk` (11:31) downloaded and Whisper-transcribed, 8 claims verified against primary sources (BLS, WEF, UK Parliament 1812 records, Stanford AI Index, Goldman Sachs, Kurzweil/Hinton), 16-scene Kokoro `bm_george` voiceover generated, 0 errors on `hyperframes check` (54/54 WCAG AA contrast), and `renders/draft-v1.mp4` rendered at 6:07 (367.7 s, −21.9 dB mean volume with `VO_VOL = 0.63`).
- **`perf/stages.json` must be initialized in Phase 1:** `make_cost.py` and `make_pipeline.py` read `perf/stages.json` for `origin.repo`, `origin.repo_created`, and stage round timings. Leaving `perf/stages.json` missing caused `/cost.html` to report `0 min` agent time and `/pipeline.html` to mark "1. Repo + brief" as `REMAINING`. Added §8.5 telemetry gate and §12 initialization step.
- **Do not set `"cap": 4.0` in `perf/cost_config.json` before Stage 2:** `make_pipeline.py` checks `if CFG.get("cap")` to decide whether Stage 2 (Spend Gate) is `DONE`. Setting `"cap": 4.0` during Phase 1 falsely marked the Spend Gate as `DONE` before the creator approved a budget. Always keep `"cap": null` in Phase 1.
- **Support both `.org` and `.or` for orange accents in `composition.css`:** `scenes.py` used `.mono.or` while `composition.css` only defined `.org` and `.card .mono.org`, causing orange card kickers to fall back to default ink/text colour without throwing a `hyperframes check` error. Both `.org` and `.or` are now aliased in `composition.css` (§3.2).
- **Strip leftover `#sNN.scene{background-color:transparent}` rules when copying the kit:** `composition.css` still carried `#s02.scene,#s15.scene{background-color:transparent}` at the bottom from `transformers` v3 hero background video. Removed and added as an explicit step in §12.
- **Visual component diversity & `"w:word"` cues:** 14 of 16 scenes in `draft-v1` relied on 2-card or 3-card layouts and float-fraction cues (`0.15`, `0.45`). Future drafts should mix the full §3.5 visual vocabulary (`.bars`, `.hbars`, `.receipt`, `.bill`, SVG line charts with `.emo` riders, `.broll` slots) and use `"w:word"` cues in Phase 1 so Phase 2 ElevenLabs character timestamps snap in with zero scene edits.

**work-and-meaning (2026-11-29, draft-v2 creator feedback & script review page)**:
- **J/K/L & Space bar playback in `/review.html` and `/player.html`:** Added `J` (−5 s), `K` (play/pause), `L` (+5 s), and fixed `Space` play/pause so it works reliably even when the `<video>` element or a control button has focus (§10.1).
- **Timecode-independent (`🌐 No timecode`) notes:** Added a `🌐 No timecode` checkbox (and `G` keyboard shortcut) in `review.html` and `script.html` so general feedback (tooling, overall pacing, global rules) exports cleanly as `[GENERAL] ALL`.
- **Creator photo reference (`assets/rifat erdem sahin.jpeg` → `assets/me.jpg`):** Reference photo lives at `https://github.com/rifaterdemsahin/work-and-meaning/blob/main/assets/rifat%20erdem%20sahin.jpeg` (2.3 MB). Resize to `assets/me.jpg` (800×800, ~78 KB) so it stays under HyperFrames' 2 MB inline bundle limit (§3.5, §4 rule 10).
- **Skool banner in Rule 2 (`s08`) & Skool CTA in `s16`:** Added the Delivery Pilot Skool courses banner (`skool.com/delivery-pilot-8938`) to `s08` and updated the final CTA card and voiceover in `s16` from GitHub to `https://www.skool.com/delivery-pilot-8938`.
- **Interactive Script page (`/script.html`) in every top menu:** Added `scripts/make_script.py` (run automatically by `build_composition.py`) and placed `🎙️ Script` in the top navigation bar across all pages. It shows the active version, the version changelog, inline word diffs vs the previous version, clean read-through mode, and a synced feedback panel.
- **Why `npx hyperframes` hung & Key Vault secret rotation (`fal-key-liquidation`):**
  1. Running `npx hyperframes check` without `-y` prompted interactively (`Need to install hyperframes@0.9.106? Ok to proceed? (y)`) and hung in the background for 34 minutes until canceled. **Always invoke the local skill launcher directly** (`node ~/.claude/skills/hyperframes/scripts/plugin-cli.mjs <cmd>`) instead of `npx hyperframes`.
  2. In Azure Key Vault `dp-kv-deliverypilot`, `FAL-AI-KEY` and `fal-key` were rotated out; the active key is **`fal-key-liquidation`** (§1.4).
- **Cards over hero background video (`media={"kind":"bg"}`) & Recap rule graphics (`draft-v4` polish):**
  1. In dark scenes with full-frame background video (`media={"kind":"bg"}`), the default `.dark .card{background:rgba(255,255,255,.05)}` lets moving background monitors/lines bleed through the card text. **Always give cards (and middle connector boxes) over background video an opaque dark fill**: `background:rgba(10,16,32,.92); box-shadow:0 24px 60px rgba(0,0,0,.55)`.
  2. In the 4-rule recap grid (`s15`), always pair each rule card with a distinct custom SVG graphic (`116×116` badge: exponential curve, terminal icon, ascending bar chart, repair wrench/gear) rather than plain text-only cards.
- **Pinned comment kit (`/comment.html` in every top menu):** Added `scripts/make_comment.py` (auto-run by `build_composition.py`) and placed `📌 Comment` in every top menu. The YouTube Data API v3 does not expose a pin-comment endpoint and returns `403 insufficient permissions` on `commentThreads.insert` while a video is `private`/scheduled, so `/comment.html` prepares 3 editable variants (with `https://www.skool.com/delivery-pilot-8938` and the 4 rules engagement prompt) and a 1-click **📋 Copy & Open YouTube ↗** button, and opens both `/comment.html` and the YouTube watch page in Google Chrome for the creator to paste and pin.

**local-ai-vs-claude, "How Close Is Local AI to Claude? + My Local AI Plan" (2026-11-29/30, draft-v1 → draft-v2 script proposal)** · local repo `~/projects/local-ai-vs-claude`:
- **Condensing to a hard cap (≤ 5 min):** a 13:34 source → 15 scenes, ~680 words → 4:34 with Kokoro. Budget ≈ 18 s of runtime per 45-word scene, including `VO_LEAD` + `GAP`.
- **Source description vs narration can disagree:** the description said Kimi K3.1 Pro needs "over 1.5TB"; the narration said "about 1.4TB at 4-bit". Use the spoken, worked figure, re-voice only that scene (`--only s09`), and log the conflict in `SPEC.md §6` and `claims.json → left_out`.
- **Cues on a line's last word reveal too late:** a count-up cued on the final word (`w:third`, `w:clients`) hadn't fired at the 85% snapshot. Cue on an earlier word that names the thing.
- **`[hidden]` vs `display:flex`:** in `/script.html`, `.scenes-box`/`.read-box` (`display:flex`) and `.btn` (`inline-flex`) overrode the `hidden` attribute, so every tab rendered at once and "Cancel edit" never hid. The fix is `[hidden]{display:none!important}` at the top of the page CSS; apply it to every generated page that toggles `hidden`.
- **Body `overflow:hidden` + inner scroll pane = dead arrow keys:** the page didn't respond to ↑/↓ until the pane was clicked. Scene navigation is now explicit (▲/▼ buttons + key handler on `document`), see §10 step 1.
- **Make generators tolerate `null` in `perf/`:** `make_cost.py` (`origin.public_release`) and `make_claims.py` (`video.id`, `content_checked_at`) crashed on `null`. Use `""` for not-yet-known values in Phase 1.
- **No GitHub repo yet:** the creator's brief was the clock's zero (`origin.repo_created`). Creating a *public* repo was held for the creator's explicit choice (public vs private), since it publishes the photo, plan figures and transcript.
- **Sanity page (`/sanity.html`, draft-v3):** added after the creator asked for a claims-style page. On its first run it caught three real issues: two reveals cued in the last 10 % of a line, a scene one word over the limit, and root-absolute links on six pages that would break on GitHub Pages. Recommendations are a standing agent deliverable per round (`perf/recommendations.json`).
- **Hosting inside another repo:** the creator asked to push the video into the plan repo (`rifaterdemsahin/local-ai-setup-plan`). It goes in with `git subtree` under `video/`, which keeps the history, and is served by that repo's GitHub Pages at `/local-ai-setup-plan/video/`. Hence the relative-links rule.
- **Outlier gate made a hard first step (creator's rule, 2026-11-30):** views ≥ 20× subscribers before any reverse-engineering. This source passed narrowly (20.4× at download, 20.8× a day later), which shows why the factor is re-checked and logged with a date: a borderline video can cross the line in either direction.
- **draft-v4 → v5 notes:**
  - **Count-ups showed “0” before their cue** (s04, s07). `count()` now fades the number in at its cue (`build_composition.py`). Static numbers next to animated bars get their own `fade` on the bar's cue. **Rule: no number on screen before the animation that reveals it.**
  - **Initial B-roll collected in Phase 1** (§10a): a GPU, a mini PC and a Mac Studio from Wikimedia Commons (CC BY / BY-SA), restyled with local FLUX.2-klein edit (≈ 1 min each, $0), plus the creator's own rig photo. Canva shots are listed and waiting for the Canva sign-in (`/mcp`): the connector refused the stored sign-in.
  - **Secrets:** all keys are in Key Vault `dp-kv-deliverypilot`. List **names only** (`az keyvault secret list --query "[].name"`) to see what exists; never print values.


- **draft-v7 → v8 polish (paid stage, $0.03):** only s14 was re-voiced (`--only s14`), and the music bed was refit for free (`make_audio.py --remix --single`). **Paid-mix loudness:** ElevenLabs voice at `VO_VOL 0.9` + the CassetteAI bed at volume 1 measured **−19.6 dB** mean (hot). `VO_VOL 0.68` + music `data-volume 0.76` lands ≈ −22 dB. Measure every paid render with `volumedetect` and record it on `/sanity.html`.
- **Ask the source for model names:** “DeepSeek 1017” in a creator note was the source's **DeepSeek V4.1 Flash 1017**, a Flash-class model, which explained $34.79 for 3.34B tokens. Search the source's workings page before calling a figure inconsistent.
