# 🧪 A/B test kit: thumbnails and titles

Part of the master spec ([MASTER_SPEC.md §9b](../MASTER_SPEC.md)). Status on the [pipeline page](/pipeline.html#ab).
Video: **Why 2027 Will Break Traditional Careers: Tony Robbins' 4 Survival Rules**: private, **scheduled public 2026-12-03 19:00 UTC**
- Watch: https://youtu.be/RJZX44-IFBs · Studio Details: https://studio.youtube.com/video/RJZX44-IFBs/edit · Studio Claims: https://studio.youtube.com/video/RJZX44-IFBs/claims

## Channel Release Schedule (Checked 2026-11-29 11:43 UTC · `publish_youtube.py recent`)

| Video ID | Status | Uploaded (UTC) | Scheduled Public (`publishAt`) | Title |
|---|---|---|---|---|
| **`RJZX44-IFBs`** | ◷ **Private (Scheduled)** | `2026-11-29 11:42:52Z` | **`2026-12-03 19:00:00Z`** (+2 days after `ClPn5a1IfP8`) | **Why 2027 Will Break Traditional Careers: Tony Robbins' 4 Survival Rules** |
| **`ClPn5a1IfP8`** | ◷ **Private (Scheduled)** | `2026-11-29 07:50:09Z` | **`2026-12-01 19:00:00Z`** (+2 days after `mJn4_SS80xc`) | **The Remix Engine: What Ben Affleck Got Right About AI** |
| `mJn4_SS80xc` | ✅ Public | `2026-11-28 22:30:45Z` | Live | The 4 New Rules of the AI Economy |
| `6aq1oz-cKhQ` | ✅ Public | `2026-11-23 21:15:20Z` | Live | Reverse Engineer Any Video Into an AI-Ready Template \| Delivery Pilot |
| `6alMTPb2Xtk` | ✅ Public | `2026-11-21 11:51:39Z` | Live | Rider, Driver or Pilot? How Junior Devs Ship 10× Faster |
| `_tYzckEn6O8` | ✅ Public | `2026-11-21 09:36:53Z` | Live | The UK Junior Dev Crash Is a J-Curve (And Here's the Upswing) |
| `LGbDImaufGI` | ✅ Public | `2026-11-20 22:38:16Z` | Live | Stuck in Red Tape? How I Use AI When a Process Gets Confusing |

---

## Thumbnails (1280×720 JPG, under 2 MB, free: built on keyframes already paid for)

| | File | Angle | Hypothesis |
|---|---|---|---|
| **A** (default) | `renders/ab/thumb-A.jpg` | Idea / warning: “The 2027 Career CLIFF.” over the dark night office floor | High-contrast 2027 deadline + Tony Robbins hook; strongest curiosity and urgency click |
| **B** | `renders/ab/thumb-B.jpg` | Number / proof: “36 Months to RETOOL or BREAK.” over the dark studio workstation | Concrete 36-month countdown + 8.7M 2008 crash comparison; appeals to analytical viewers |
| **C** | `renders/ab/thumb-C.jpg` | Identity / benefit: “Build AI. Fix AI. Lead It.” over the cockpit above clouds | Direct builder call-to-action and Delivery Pilot identity; highest intent for engineers and operators |

Rebuild: `thumbnail.html?v=A|B|C` → headless Chrome (`MASTER_SPEC.md §9b`).

## Alternative titles

1. ⭐ **Why 2027 Will Break Traditional Careers: Tony Robbins' 4 Survival Rules** (current default)
2. **36 Months Before the AI Career Cliff: 4 Rules to Build and Fix It**
3. **Jobs Are Meaning, Not Just Paychecks: How to Survive the 2027 AI Shift**

Pairings: Title 1 + Thumbnail A (the 2027 career cliff + 4 survival rules) · Title 2 + Thumbnail B (both anchor the 36-month compression window) · Title 3 + Thumbnail C (meaning/agency paired with the builder cockpit).

## Run the test in YouTube Studio

1. Open [https://studio.youtube.com/video/RJZX44-IFBs/edit](https://studio.youtube.com/video/RJZX44-IFBs/edit).
2. Scroll to **A/B testing** (Test & Compare) → choose **Title and thumbnail**:
   - **Slot 1:** Title 1 + `renders/ab/thumb-A.jpg` (already set as default)
   - **Slot 2:** Title 2 (`36 Months Before the AI Career Cliff: 4 Rules to Build and Fix It`) + `renders/ab/thumb-B.jpg`
   - **Slot 3:** Title 3 (`Jobs Are Meaning, Not Just Paychecks: How to Survive the 2027 AI Shift`) + `renders/ab/thumb-C.jpg`
   - Click **Set test** → **Save**. (Studio will show *Ineligible: "Your video is not public"* until `2026-12-03 19:00 UTC`, when the test starts automatically.)
3. Confirm **Altered or synthetic content → Yes** under *Show more*.
4. Check copyright claims at [https://studio.youtube.com/video/RJZX44-IFBs/claims](https://studio.youtube.com/video/RJZX44-IFBs/claims).
