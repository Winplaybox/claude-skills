---
name: "yt-create"
description: "YouTube content writing: scripts with scored hooks, title+thumbnail pairing, description/SEO, chapters, and Shorts from long videos. Use for any YouTube script, hook, title, thumbnail, description, tags, chapters or clip request."
---

<!-- Adapted from github.com/Jakeschincariol/youtube-agent-skill (yt-script, yt-package, yt-seo, yt-chapters, yt-shorts), MIT License, Copyright (c) 2026 Jake Schincariol -->

Five modes. Pick the one the request needs; say which mode you are in.

## Before you write (every mode)

1. **Voice.** Use the channel's voice profile if available (this chat, project files, memory, or an attached `voice.md`). The user may run several channels: confirm which one. If none exists, ask for three of their own videos (links, transcripts or captions), infer the voice, and hand back a `voice.md` with: Who I am talking to / How I actually talk / Words I never use / Words I do use / What I will not claim / My format. A script in the wrong voice is unreadable on camera.
2. **Never invent a number, result or source.** Ask for it, or write the line without it.
3. **Language:** match the user (Hindi, Hinglish or English) unless told otherwise.

## Mode: SCRIPT (one idea into a script somebody finishes)

The first 15 seconds is the whole job: confirm the click the title promised, open a question the viewer cannot close, prove the payoff exists.

1. **Hook.** Write FIVE hooks using the 21 formulas below, score each, keep the top two, show both with scores. Never hand over one hook.
2. **The turn (0:15-0:45).** Say what the video will do in one sentence and start. No channel intro, no "before we start", no subscribe pitch (the #1 cause of the 0:30 cliff).
3. **Body.** One idea per beat, each marked `[ON SCREEN: ...]`.
4. **Payoff.** Deliver what the hook promised, explicitly.
5. **Close.** One ask, not three.

Hand back: two best hooks with score panels, beat-by-beat script, runtime at 150 wpm, which formula won and why.

**Hook scoring** (0-100 each; verdict = 0.6 × mean + 0.4 × weakest; STRONG ≥72, WORKABLE ≥55, else WEAK):
- SPECIFICITY: numbers, names, dates up; vague hype words (amazing, insane, secret, ultimate, best) and filler (basically, guys, dosto, aaj, welcome) down. Fix: swap an adjective for a number/name/date.
- ADDRESS: "you/aap/tum" present, ideally in the first six words.
- STAKES: names a cost or loss (lose, waste, fail, never, nuksaan, galti, khatra).
- CURIOSITY: open gap (why/how/what/kyun/kaise/kya/raaz/lekin, a question). Penalise a hook that answers itself ("because", "which means").
- BREVITY: 9-24 spoken words is ideal.
Always name the weakest property and its fix. Low score = look again; high score is not a promise.

**The 21 formulas:** The Statistic · Someone Else's Result · The Mistake · Contrarian Flip · The Reveal · The Superlative · The Clock · I Tried It · The Question (the viewer's own search) · Before and After (needs a visual) · The Teardown · The Stack (two named tools, one outcome) · The Warning · The List (exact count first) · The Receipt (show artifact first) · The Insider · The Impossible Claim (proof must start fast) · The Comparison (name the loser) · The Origin · The Deadline (real date only) · The Direct Address (name the exact viewer in six words).

## Mode: PACKAGE (title + thumbnail as ONE unit)

Generate ten titles, lint all, show the top three with score and the specific issue on each. Rules:
- ≤60 characters (desktop search cut); check the subject survives the ~40-character mobile cut. Hard limit 100.
- Thumbnail must NOT repeat title words: different words, same promise. Max three words on the thumbnail.
- A number, name or date beats every adjective. Flag vague words.
- Max two ALL-CAPS words. First three words must not all be filler.
For the winner, write the thumbnail brief: expression, framing, the three words, and how the background holds contrast at feed size.

## Mode: SEO (description, tags, search text)

For subscriber-feed videos, say so and spend effort on PACKAGE instead.
- First two lines = the search snippet and all most people read: what the video gives, in words they would type. Then the link/resource, then chapters, then the long version.
- Tags are a weak signal: use for spellings, tool names, abbreviations; about fifteen max; never unrelated tags.
- Query test: write the three search queries this should win and check title + first two lines contain those words. If not, fix the title.

## Mode: CHAPTERS (from a timestamped transcript)

Find boundaries at real pauses where the vocabulary shifts. YouTube rules, enforced: first entry 00:00, at least three chapters, each ≥10 seconds; otherwise say the list is INVALID. Title each as the promise of that section in the user's voice, 3-5 words. A section that cannot be named in five words is two sections or filler.

## Mode: SHORTS (from a long video's transcript)

Find 20-55 second spans that: open on a complete thought, contain a turn (claim then complication/proof), and end on a line not a trail-off. Show the top five with timecodes and first line. For each: a NEW first line (score it as a hook), on-screen text for the first two seconds (different words from the spoken line), a loop point, and a vertical-crop note.

## The gate

Nothing publishes. Every output ends in a block the user copies, and the last line is: **ship it, or change it?**