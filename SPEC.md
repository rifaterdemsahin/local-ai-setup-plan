# SPEC: How Close Is Local AI to Claude? + My Local AI Plan

Style and process: [MASTER_SPEC.md](MASTER_SPEC.md) (copied from [work-and-meaning](https://github.com/rifaterdemsahin/work-and-meaning/blob/main/MASTER_SPEC.md)). This file holds only what is specific to this video.

## 0. Versions

| Version | Date | Runtime | Notes |
|---|---|---|---|
| draft-v1 | 2026-11-29 | 4:34 | Phase 1 (Kokoro `bm_george`, free). 15 scenes |
| draft-v2, v3 | 2026-11-30 | script only | Plan updates (rig running, hybrid + Jev), 4 review notes |
| draft-v4 | 2026-11-30 | 4:57 | 16 scenes (new s11b), AI Studio + sanity recommendations, rig photo B-roll |
| draft-v5 | 2026-11-30 | 4:54 | 10 review notes on draft-v4 + initial B-roll round |
| draft-v6 | 2026-11-30 | 4:54 | Canva B-roll placed (no script change): s02 icon trio opens full-frame then dims under the gap cards; s04 scoreboard texture; s08 hybrid-rou |
| draft-v7 | 2026-11-30 | 4:52 | Stage 3 paid build ($1.24 of the $3 cap): ElevenLabs George voice on all 16 scenes with exact word timings (cues now land on the spoken word |
| draft-v8 | 2026-11-30 | 4:52 | Polish round on draft-v7 (9 notes), $0.03: only s14 re-voiced; music refit free |
| draft-v9 | 2026-11-30 | 4:56 | draft-v8 notes (3): s11 says and shows you need a motherboard first: WRX80 board installs on the left, 7 GPU slots on the right (1 lit = 690 |
| draft-v10 | 2026-11-30 | 4:58 | 3 notes: badges into the s03 intro, new s08b 'What is Jev?', s13 what Jev needs; 600+ repos; trims + GAP 0.75 s to stay under 5:00 ($0.19) |

## 1. Source

- **Video:** "How Close Is Local AI To Claude?" by *Locally*. https://www.youtube.com/watch?v=MXze8s-7C7M
- 13:34 long, uploaded 2026-11-23. **Outlier gate ✅ 20.8×**: 115,353 views ÷ 5,540 subscribers (`check_outlier.py`, 2026-11-30; 112,537 ÷ 5,520 = 20.4× at download). Evidence: `perf/source.json`.
- The narration is synthesised. Sources and workings: https://locallyexplains.site/how-far-behind-claude-is-local-ai/
- Transcript: `transcripts/MXze8s-7C7M.{txt,srt,vtt,json,tsv}` (Whisper small, English).

## 2. Brief (creator, 2026-11-29)

> Reverse-engineer this video using MASTER_SPEC. After getting the transcript, simplify it: a video of at most 5 minutes with the main points. Mention I am considering setting up a local AI, and give my plan based on the unknowns and what needs to happen to make it work. Goal: reach the initial draft video.

## 3. Thesis

Local AI is not one number behind Claude. It is **three gaps**: about **18 months on coding**, well behind on **reasoning**, and **already ahead on speed**. Smarts cost memory, and memory costs money. My own 7-GPU plan is therefore **wait → test → measure → act**, gated by real numbers.

Core message (§0): AI raises the bar, so build with it and learn to fix it. It appears in s02, s14 and s15.

## 4. Scene table (source chapter → scene)

| Scene | Part | Source chapter | Idea |
|---|---|---|---|
| s01 | Hook | 0:00 | 18 months behind on coding vs a $22,299 Mac below Haiku |
| s02 | Reframe | 0:00 | Three gaps + core message + 4 parts |
| s03 | Intro | (creator) | Who's talking |
| s04 | – | 0:34 scoreboard | AA index: Opus 59, Haiku 36; SWE-bench month matching |
| s05 | 1 Gap | 3:02, 4:07 | 3060 12GB $460; 5060 Ti 16GB $800, 21 months behind |
| s06 | 1 Gap | 5:11, 6:12 | Used 3090: 73.4 vs Sonnet 4 72.7; but 34% of Opus |
| s07 | 2 Speed | 7:24, 8:14 | 3090 102 tok/s ≈ Opus 110; 5090 271 > Haiku 254 |
| s08 | 2 Speed | – | Pattern interrupt: fast, not yet smart |
| s09 | 3 Budget | 9:02, 10:01, 11:28 | EVO-X2 49%; Mac Studio 33 < Haiku; Kimi needs 1.5TB |
| s10 | 3 Budget | 12:18 | Buyer's guide |
| s11 | 4 My plan | (creator) | 7× AMD GPUs, 112GB, £450/mo, free power |
| s11b | 4 My plan | (creator) | Runs 24/7, built for the long run; monitor heat, internet, workload |
| s12 | 4 My plan | (creator) | Four unknowns: volume (3.34B tokens / $34.79, mostly Flash → break-even ≈ 56B/mo), AMD speed, model fit, clients |
| s13 | 4 My plan | (creator) | Hybrid: cloud reasoning + local everyday work, Jev (routing layer) routes 300 bots; card ladder 1 → 3 → 5 → 7, each step after 2 clients or bots doing meaningful work |
| s14 | Recap | – | 4 takeaways + comment question |
| s15 | CTA | – | Delivery Pilot on Skool |

## 5. Sources to verify

See `perf/claims.json` → `/claims.html`. Claims 1–7 are reported by the source and are **pending** re-check against its workings page and Artificial Analysis. Claim 8 is the creator's own plan ([local-ai-setup-plan](https://github.com/rifaterdemsahin/local-ai-setup-plan)).

**Resolved in draft-v4:** s12 uses the DeepInfra bill ($34.79 for 3.34B tokens, mostly Flash; break-even ≈ 56B/mo at that price), per the creator. The bill's period isn't stated on the dashboard, so the line says "my last DeepInfra bill".

### Image credits (B-roll, for the YouTube description)

- GPU (s05): “Gigabyte GeForce RTX 3090 Eagle OC 24G” by PantheraLeo1359531, CC BY 4.0, via Wikimedia Commons (modified: restyled with FLUX.2-klein).
- Mac Studio (s09): “Mac Studio - 1” by KKPCW, CC BY-SA 4.0, via Wikimedia Commons (modified; the edit is CC BY-SA 4.0).
- Mini PC (s09): “Antec ISK110 mini-PC” by Nemo bis, CC BY-SA 3.0, via Wikimedia Commons (modified; the edit is CC BY-SA 3.0). Illustrative of the 128GB mini-PC class, not the EVO-X2.
- Rig (s11): the creator's own photo.

## 6. ASR fixes

| Whisper heard | Fixed to |
|---|---|
| Quen 3 | Qwen3.6 / Qwen 3.8 |
| Lama CPP | llama.cpp |
| GMK TechEvo X2 / EvoX2 | GMKtec EVO-X2 |

Checked against the transcript: 21 months (16GB tier), 34% ≈ a third (24GB tier), Haiku 36, EVO-X2 29 on the index = 49% of Opus, Mac Studio 33. Kimi K3.1 Pro memory: the narration says ~1.4 TB at 4-bit, the description says over 1.5 TB, so the video uses 1.4 TB.
