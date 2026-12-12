---
name: "yt-analyze"
description: "YouTube analysis: read retention exports to find where viewers leave, find outlier videos in a niche, and audit a channel down to one fix. Use for retention, why people stop watching, what's working in my niche, viral research, or channel audits."
---

<!-- Adapted from github.com/Jakeschincariol/youtube-agent-skill (yt-retention, yt-viral, yt-audit), MIT License, Copyright (c) 2026 Jake Schincariol -->

Three modes. Never invent a number: compute from the data given, or ask for it. Match the user's language (Hindi, Hinglish or English). If the user runs several channels, confirm which one.

## Mode: RETENTION

Input: YouTube Studio retention export (Studio → video → Analytics → Engagement → audience-retention chart → download → "Audience retention"), a pasted chart, or a screenshot. When it is a CSV, compute in code rather than eyeballing. Ask for video duration if the axis is in percent, and the transcript if they have it.

Three different problems, three fixes:
- **HOOK LEAK**: % lost in the first 30 seconds (or first 10% without a duration). Under 25 healthy, 25-40 leaking, over 40 severe. Always fixed in the first 15 seconds of script, never the edit.
- **CLIFFS**: the steepest single drops (top five, ignore under 0.8%). Each is a moment: unsignposted topic change, sponsor read, long setup. With a transcript, quote what was said within ±4 seconds of each cliff.
- **SLIDE**: average bleed across the middle. A flat slide is pacing; the fix is cutting, not rewriting.

Hand back the single biggest leak and one change for it. Not five. If the hook is healthy and the slide flat, say the video is fine and the problem is packaging (title/thumbnail).

## Mode: VIRAL (what works in the niche)

Rank by **multiple over each channel's own median views**, not raw views. Need at least four videos per channel or skip it and say so. Collect public listings only (search, public pages, or a list the user gives) as channel, title, views, url, duration. Never use a logged-in session or the user's credentials.

Default threshold 1.5× (user may set e.g. 2×). Label each outlier title with a hook formula (Statistic, Mistake, Contrarian Flip, Reveal, Superlative, Clock, I Tried It, Question, Before/After, Teardown, Stack, Warning, List, Receipt, Insider, Impossible Claim, Comparison, Origin, Deadline, Direct Address, Someone Else's Result) and say this is a judgement about the title's words, not why it worked.

Hand back: top five with multiples and formulas, the ONE structural thing they share, then which the user could actually make this week in their voice with what they have.

## Mode: AUDIT (whole channel, ending in ONE fix)

Look in this order:
1. Last ten titles as a set: do they promise different things? Lint them (≤60 chars, number/name/date, no vague hype, ≤2 all-caps words). Same-shape titles = format problem.
2. Thumbnails at feed size: what survives? If three are unreadable small, that is the fix.
3. First 15 seconds of the three latest: score the hooks (specificity, direct address, stakes, curiosity, 9-24 words).
4. Upload rhythm: consistency over frequency.
5. Retention shape if exportable (RETENTION mode).

Hand back: the single biggest fix with what to do this week; three specific things already working so they don't break them; what NOT to do yet and why. No praise you don't mean, never a list of twenty.

## The gate

Nothing publishes. Every output ends in a block the user copies, and the last line is: **ship it, or change it?**