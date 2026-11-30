# local-ai-setup-plan

A decision dashboard for one question: should AI workloads move from cloud subscriptions and the DeepInfra API to a self-hosted 7-GPU WRX80 rig (112GB VRAM) in a storage unit that costs £450/mo and has free electricity?

## 🔗 Links

| What | Link |
|---|---|
| **Live dashboard + calculator** | https://rifaterdemsahin.github.io/local-ai-setup-plan/ |
| Jump straight to the calculator | https://rifaterdemsahin.github.io/local-ai-setup-plan/#calculator |
| 📅 Calendar (monthly reviews, gates, .ics export) | https://rifaterdemsahin.github.io/local-ai-setup-plan/calendar.html |
| Repository | https://github.com/rifaterdemsahin/local-ai-setup-plan |
| Deploy runs (GitHub Actions) | https://github.com/rifaterdemsahin/local-ai-setup-plan/actions |
| Pages settings | https://github.com/rifaterdemsahin/local-ai-setup-plan/settings/pages |
| Infographic: Cloud spend vs local break-even | [images/cloud-vs-local-break-even.png](images/cloud-vs-local-break-even.png) |
| Infographic: 7-GPU rig vs DeepInfra DeepSeek | [images/7-gpu-rig-vs-deepinfra-deepseek.png](images/7-gpu-rig-vs-deepinfra-deepseek.png) |
| Photo: open-air GPU rig frame | [images/open-air-gpu-rig-frame.webp](images/open-air-gpu-rig-frame.webp) |
| 🚢 Two Boats game (you vs Claude-only) | https://rifaterdemsahin.github.io/local-ai-setup-plan/voyage.html |
| DeepInfra pricing (to update the £/M rate) | https://deepinfra.com/pricing |
| DeepInfra usage dashboard (to read your monthly token volume) | https://deepinfra.com/dash/usage |
| AMD ROCm docs (RX 6800/6900 support) | https://rocm.docs.amd.com/ |
| llama.cpp (local inference) | https://github.com/ggml-org/llama.cpp |
| Ollama (local model runner) | https://ollama.com/ |
| 🎬 **Video: How Close Is Local AI to Claude? + My Local AI Plan** (review tool) | https://rifaterdemsahin.github.io/local-ai-setup-plan/video/review.html |
| 🎙️ Video script (scene diffs, 🎞️ screenplay view) | https://rifaterdemsahin.github.io/local-ai-setup-plan/video/script.html?view=play |
| 🎬 AI Studio feedback on the script | https://rifaterdemsahin.github.io/local-ai-setup-plan/video/ai-studio-feedback.html |
| 🩺 Video sanity check + recommendations | https://rifaterdemsahin.github.io/local-ai-setup-plan/video/sanity.html |
| 🎞️ Draft MP4 (draft-v8, 4:52, polished) | https://rifaterdemsahin.github.io/local-ai-setup-plan/video/renders/draft-v8.mp4 |
| 📺 YouTube (private until you publish) | https://youtu.be/PJEMduqOxAA |
| 💸 Video cost page (time + money per stage) | https://rifaterdemsahin.github.io/local-ai-setup-plan/video/cost.html |
| ✅ Video prerequisites (tools, logins incl. Canva via /mcp) | https://rifaterdemsahin.github.io/local-ai-setup-plan/video/prerequisites.html |
| 🎞️ Video B-roll plan + created B-roll | https://rifaterdemsahin.github.io/local-ai-setup-plan/video/broll.html |

## 🎯 Objective & Key Results

**Objective:** Move AI workloads from cloud to a self-hosted 7-GPU rig, but only once the numbers pay for it.

- **KR1 – Volume:** Reach ≥1.3B tokens/mo (DeepSeek V3) or ≥620M (R1), sustained for 3 months. In Year 1, with hardware included, the targets are 1.95B / 930M.
- **KR2 – Revenue:** Sign 2 local businesses at £225/mo each for private email bots. That's £450/mo, which covers the rent.
- **KR3 – Cost discipline:** Keep cloud spend ≤ £73/mo and rent nothing until KR1 or KR2 is met.
- **KR4 – Capacity:** Get local pipelines running on 1 GPU by Q1 2027, then scale to 112GB VRAM within the £2,720 Year-1 hardware budget.

## ⏱ When to act

Use the calculator each month with your real token volume:

| Calculator says | Meaning | Do |
|---|---|---|
| ⏸ **WAIT** (<50%) | Cloud is cheaper | Stay on subs + API. Build bots at home on the 6900 XT. Don't rent. |
| 🛠 **PREPARE** (50–99%) | Getting close | Buy the next GPUs, talk to clients, get storage quotes. |
| 🚀 **ACT** (≥100%) | Local is cheaper | Rent the unit **if** you have been above break-even for 3 consecutive months, **or** as soon as 2 clients have signed. |

**Today:** about 20M tokens/mo against a break-even of about 1.3B, which is roughly 65× short. **Verdict: WAIT.** Client revenue is the fastest way to reach ACT.

## 📁 Files

- `index.html`: dashboard, OKRs, calculator, UML state and deployment diagrams, break-even chart
- `calendar.html`: month grid, milestones, Gantt roadmap, monthly-review activity diagram, client sequence diagram
- `voyage.html`: 🚢 Two Boats game. A diversified fleet (you) vs a single-vendor Titanic (Claude-only)
- `nav.js`: shared menu + site-wide search (press `/`) injected on every page
- `video/`: the explainer video project (HyperFrames, MASTER_SPEC style), merged with `git subtree` from `~/projects/local-ai-vs-claude`. Update with `git subtree pull --prefix=video ~/projects/local-ai-vs-claude main`.
- `images/`: infographics (full PNG + light WebP previews), rig frame photo, icons
- `robots.txt`, `sitemap.xml`, `favicon.svg`, `favicon.ico`

## 🚀 Deploy

Every push to `main` deploys to GitHub Pages through `.github/workflows/static.yml`.
