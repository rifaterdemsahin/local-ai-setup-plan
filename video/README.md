# How Close Is Local AI to Claude? + My Local AI Plan

A chart-paper explainer of at most 5 minutes, reverse-engineered from [*How Close Is Local AI To Claude?* by Locally](https://www.youtube.com/watch?v=MXze8s-7C7M) with [MASTER_SPEC.md](MASTER_SPEC.md). It ends with my own local AI plan: what I'm considering, what I don't know yet, and what needs to happen before I spend.

- **Brief:** see [SPEC.md §2](SPEC.md)
- **Draft:** `renders/draft-v1.mp4` (Phase 1, free Kokoro voice)
- **Script:** [FINAL_SCRIPT.md](FINAL_SCRIPT.md) · words in [`scripts/vo.json`](scripts/vo.json)
- **Plan it refers to:** https://rifaterdemsahin.github.io/local-ai-setup-plan/

## Build

```bash
python3 scripts/make_vo.py              # Kokoro voice (free)
python3 scripts/build_composition.py    # index.html, player, cost/claims/pipeline/script pages
node ~/.claude/skills/hyperframes/scripts/plugin-cli.mjs check
node ~/.claude/skills/hyperframes/scripts/plugin-cli.mjs render -q draft -o renders/draft-v1.mp4
```
