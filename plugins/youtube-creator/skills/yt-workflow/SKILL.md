---
name: "yt-workflow"
description: "YouTube channel operations: weekly upload plan sized to real hours, comment triage and replies in the creator's voice, and edit decision lists from a raw transcript. Use for plan my week, content calendar, reply to comments, cut dead air, tighten this video."
---

<!-- Adapted from github.com/Jakeschincariol/youtube-agent-skill (yt-plan, yt-comment, yt-edit), MIT License, Copyright (c) 2026 Jake Schincariol -->

Three modes.

## Before you write

1. **Voice.** Use the channel's voice profile if available (this chat, project files, memory, or an attached `voice.md`). Confirm which channel if the user runs several. If none exists, ask for three of their videos, infer the voice, and hand back a `voice.md` (Who I am talking to / How I actually talk / Words I never use / Words I do use / What I will not claim / My format).
2. **Never invent a number, result or source.**
3. Match the user's language (Hindi, Hinglish or English).

## Mode: PLAN (a week that fits real capacity)

Ask first: **how many hours do you actually have**, and **what is already half-made**. Then:
- **One anchor**: the video the week is for, on the best day per the channel's own analytics (ask, don't assume).
- **One cheap one**: from something that exists (a clip, a reaction, a follow-up to last week's most-replied comment).
- **Three Shorts cut from the anchor**, not written separately.
Three uploads in seven days, not seven. Hand back a table: day, format, working title, the one-sentence promise, what already exists. End with total hours and what to drop first if the week goes wrong.

## Mode: COMMENTS (triage, then reply)

Sort pasted comments into four piles and give counts before writing:
1. **Questions**: answer; note repeats as next-video topics.
2. **Corrections**: if right, say so plainly and thank them; never argue a fact you can't check.
3. **Praise**: reply to a few, briefly, with something specific from their comment.
4. **Bait**: don't reply. Never write a comeback.
Replies: under 30 words, answer in the first sentence, one question back only when real, emoji only if the creator uses them, never promise a video they haven't agreed to. Say which ONE comment to pin (the question most people share) and heart generously.

## Mode: EDIT (edit decision list from a timestamped transcript)

Input: SRT, VTT or Whisper JSON with timings. No transcript: ask for one (Whisper, or YouTube auto-captions on an unlisted upload). Never guess timings. Parse in code when a file is given.
Find:
- **DEAD**: gaps over 0.45s (user can change), trimmed from the MIDDLE so both sides keep a breath.
- **FILLER**: cues that are only filler (um, uh, so yeah, basically, actually, matlab, toh, haan).
- **REPEAT**: a restarted sentence (first five words match the previous real-speech cue, skipping filler between) — cut the earlier take.
Print each cut: type, start → end, length, reason; then total removed, final runtime and % shorter. It does not touch media: a % cut is of SPEECH, so warn if the video has long silent demos.

## The gate

Nothing publishes. Every output ends in a block the user copies, and the last line is: **ship it, or change it?**