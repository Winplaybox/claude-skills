---
name: "free-ai-animation-stack"
description: "Zero-budget pipeline for YouTube Shorts and Reels that look like real moving 2D/3D animation - consistent characters, moving backgrounds, living nature, voice cloning, lip-sync, edit. Use when planning or producing an AI animated video, picking a free video/image/voice tool, or checking whether a free tool is safe for a monetized channel."
---

# Free AI Animation Stack

Goal: a 60-second video that feels like real 2D/3D animation, not a slideshow, made with free tools whose terms allow a monetized channel. Budget is zero: never recommend a paid plan unless asked, and say when a "free" tier forbids commercial use.

Free limits change monthly. Treat the numbers below as last-checked (Oct 2026) and tell the user to re-check on signup.

## Tool rules (monetized channel)

| Job | USE (free + commercial OK) | AVOID in final video |
| --- | --- | --- |
| Hero motion shots (image/text → video) | Google Flow / Veo (≈50 free credits/day, Lite clips; re-check commercial terms) · Wan 2.2 open-source on Colab/Kaggle (Apache 2.0; free T4 → TI2V-5B at 480p) | Kling, Hailuo/MiniMax free tiers (watermark + non-commercial). OK only for look tests |
| Parallax, overlays, captions, templating | Remotion (React; free for individuals and companies ≤3 people, commercial OK) · Blender | — |
| 3D characters | Blender (GPL) · Mixamo auto-rig + mocap (humanoids only; animals need manual rig or image→video) | — |
| Consistent characters | Character Bible + same reference image every scene · LoRA (SDXL/Flux) trained on Colab/Kaggle from 15-30 images | Random one-off prompts |
| Talking / lip-sync | Wan 2.2 S2V (Apache 2.0, heavy) · LivePortrait (swap InsightFace detector for commercial use) | — |
| Voice | IndicF5 (AI4Bharat) voice clone · Azure TTS Hindi neural · AI4Bharat Indic Parler-TTS (Apache 2.0) | ElevenLabs free (non-commercial, needs attribution) |
| Music / SFX | YouTube Audio Library | Unlicensed tracks |
| Edit | Remotion render · DaVinci Resolve free | CapCut (banned in India; APK/VPN risky) |

Use only official sites (fake "Kling" sites have spread malware). Never upload a face/selfie to unknown "free avatar" offers. Read every `pip install` / download cell before running a third-party Colab notebook.

## Pipeline: one 60-second Short

1. **Script + shot list.** 8-10 shots × 6-8 s. Output JSON per shot: `{id, vo_line, character, background, motion_prompt, camera, engine: "flow"|"wan"|"remotion"}`.
2. **Character Bible.** Per character: fixed description string (face, outfit, colours, props), front/side/back reference sheet, negative traits. Reuse the exact string + reference image in every prompt.
3. **Scene stills.** Generate character + background stills from the Bible. Keep character and background as separate layers when parallax is planned.
4. **Hero motion (3-5 shots).** Flow Lite for the best 2-5 shots/day; Wan 2.2 for the rest. Motion prompts name what moves: "wind through banyan leaves, river flowing, clouds drifting, diya flame flicker, slow push-in".
5. **Filler motion (4-5 shots).** Remotion 2.5D parallax: foreground/character/background layers at different speeds + overlays (fog, embers, rain, petals, light rays). Unlimited and free; this is what removes the static feel.
6. **Voice.** IndicF5 clone or Azure TTS, one file per shot so timing drives the edit.
7. **Lip-sync (optional, 1-2 shots).** Narrator + B-roll usually beats lip-syncing every shot.
8. **Edit.** Remotion: shots + VO + word-level captions + Audio Library music. Hook in the first 2 seconds.
9. **Upload.** YouTube Data API; set the altered/synthetic disclosure correctly.

Realistic output on free limits: about one Short a day per channel. Advise focusing on 1-2 channels rather than spreading free credits across all.

## Voice cloning (IndicF5 / F5-style)

- Reference clip: **5-12 seconds**, one speaker, no music or echo, normalized, mono WAV. Longer refs get truncated; several short clean refs beat one long one.
- Needs the **exact transcript** of the reference clip (same words, same Hinglish spelling). A wrong transcript is the most common cause of bad clones.
- Keep refs per channel/mood (e.g. a calm narrator ref, a horror whisper ref).
- Before monetizing, confirm the model's licence allows commercial use of outputs; if unclear, use Azure TTS for monetized uploads.
- Clone only the user's own voice or a voice with written consent.

## Monetization guardrails

- AI content can be monetized; **mass-produced / templated** content cannot (YouTube "inauthentic content" policy, renamed July 2025). Every episode needs its own angle, varied shots, and human input (script choices, commentary, edit).
- Disclosure label is required for **realistic** synthetic content (real people, real events, photoreal scenes). Clearly animated content is usually exempt; photoreal deities/people are borderline, so label when in doubt.
- Keep proof of licences for every asset.

## Output

When asked to plan a video: return the shot-list JSON, the Character Bible entries used, which engine each shot uses and why, and the day's free-credit budget. End with the next concrete step.